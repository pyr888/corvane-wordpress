#!/usr/bin/env bash
# Wraps the official WordPress entrypoint:
# - reads the database from MYSQL_URL (Railway) if WORDPRESS_DB_* aren't set
# - listens on $PORT
# - installs and seeds the site in the background on first boot
set -euo pipefail

# --- Database: mysql://user:pass@host:port/db -------------------------------
if [[ -n "${MYSQL_URL:-}" && -z "${WORDPRESS_DB_HOST:-}" ]]; then
  eval "$(php -r '
    $u = parse_url(getenv("MYSQL_URL"));
    $v = [
      "WORDPRESS_DB_HOST"     => $u["host"] . (isset($u["port"]) ? ":" . $u["port"] : ""),
      "WORDPRESS_DB_USER"     => urldecode($u["user"] ?? ""),
      "WORDPRESS_DB_PASSWORD" => urldecode($u["pass"] ?? ""),
      "WORDPRESS_DB_NAME"     => ltrim($u["path"] ?? "/wordpress", "/"),
    ];
    foreach ($v as $k => $x) echo "export $k=" . escapeshellarg($x) . "\n";
  ')"
fi

# --- Public URL ----------------------------------------------------------------
if [[ -z "${WP_URL:-}" && -n "${RAILWAY_PUBLIC_DOMAIN:-}" ]]; then
  export WP_URL="https://${RAILWAY_PUBLIC_DOMAIN}"
fi
export WP_URL="${WP_URL:-http://localhost:${PORT:-80}}"

# --- Apache: exactly one MPM (prefork, for mod_php) ------------------------------
# Some platforms end up with mpm_event enabled too: "AH00534: More than one MPM loaded".
rm -f /etc/apache2/mods-enabled/mpm_event.* /etc/apache2/mods-enabled/mpm_worker.*
[[ -e /etc/apache2/mods-enabled/mpm_prefork.load ]] || a2enmod -q mpm_prefork

# --- Port --------------------------------------------------------------------------
if [[ -n "${PORT:-}" && "${PORT}" != "80" ]]; then
  sed -ri "s/^Listen 80$/Listen ${PORT}/" /etc/apache2/ports.conf
  sed -ri "s/<VirtualHost \*:80>/<VirtualHost *:${PORT}>/" /etc/apache2/sites-available/000-default.conf
fi

# --- Uploads volume (mounted as root on most platforms) ---------------------------
mkdir -p /var/www/html/wp-content/uploads
chown www-data:www-data /var/www/html/wp-content /var/www/html/wp-content/uploads

# --- Install + seed, once WordPress files and the database are ready ---------------
db_ready() {
  php -r '
    [$host, $port] = array_pad(explode(":", getenv("WORDPRESS_DB_HOST")), 2, 3306);
    mysqli_report(MYSQLI_REPORT_OFF);
    $db = @mysqli_connect($host, getenv("WORDPRESS_DB_USER"), getenv("WORDPRESS_DB_PASSWORD"), getenv("WORDPRESS_DB_NAME"), (int) $port);
    exit($db ? 0 : 1);
  '
}

corvane_setup() {
  local wp="runuser -u www-data -- wp --path=/var/www/html"
  for i in $(seq 1 90); do
    [[ -f /var/www/html/wp-config.php ]] && db_ready && break
    sleep 2
  done

  if ! $wp core is-installed >/dev/null 2>&1; then
    local pass="${WP_ADMIN_PASSWORD:-}"
    if [[ -z "$pass" ]]; then
      pass="$(php -r 'echo bin2hex(random_bytes(9));')"
      echo "[corvane] No WP_ADMIN_PASSWORD set. Generated admin password: $pass"
    fi
    echo "[corvane] Installing WordPress at $WP_URL"
    $wp core install --url="$WP_URL" --title="Corvane Hotels" \
      --admin_user="${WP_ADMIN_USER:-admin}" --admin_password="$pass" \
      --admin_email="${WP_ADMIN_EMAIL:-admin@corvane-hotels.example}" --skip-email
    $wp rewrite structure '/%postname%/'
    $wp plugin activate polylang
    $wp theme activate corvane
    echo "[corvane] Seeding content"
    $wp eval-file /usr/src/corvane-seed/seed.php --user="${WP_ADMIN_USER:-admin}"
    $wp rewrite flush
    echo "[corvane] Ready: $WP_URL"
  else
    # The public URL changed (new domain): rewrite stored URLs.
    local current
    current="$($wp option get home)"
    if [[ "$current" != "$WP_URL" ]]; then
      echo "[corvane] URL changed: $current → $WP_URL"
      $wp search-replace "$current" "$WP_URL" --all-tables --skip-columns=guid --quiet
      $wp transient delete pll_languages_list >/dev/null 2>&1 || true
    fi
    $wp plugin activate polylang >/dev/null 2>&1 || true
    $wp theme activate corvane >/dev/null 2>&1 || true
    $wp rewrite flush >/dev/null 2>&1 || true
  fi

  # Legacy journal (30 articles), added once.
  $wp eval-file /usr/src/corvane-seed/seed-blog.php --user="${WP_ADMIN_USER:-admin}" || true
}

if [[ "${1:-}" == apache2* ]]; then
  corvane_setup &
fi

exec docker-entrypoint.sh "$@"
