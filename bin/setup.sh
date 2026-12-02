#!/usr/bin/env bash
# Corvane Hotels — one-command WordPress setup.
#   ./bin/setup.sh            install and seed (first run)
#   ./bin/setup.sh --reset    wipe the Corvane content and seed again
set -euo pipefail
cd "$(dirname "$0")/.."

PORT="${WP_PORT:-8080}"
URL="${WP_URL:-http://localhost:$PORT}"
wp() { docker compose run --rm -T cli "$@"; }

echo "→ Starting containers"
docker compose up -d --wait db wordpress

echo "→ Waiting for WordPress files"
for i in $(seq 1 60); do
  docker compose exec -T wordpress test -f /var/www/html/wp-config.php && break
  sleep 2
done

if ! wp core is-installed >/dev/null 2>&1; then
  echo "→ Installing WordPress"
  wp core install --url="$URL" --title="Corvane Hotels" \
    --admin_user=admin --admin_password=corvane --admin_email=admin@corvane-hotels.example --skip-email
fi

echo "→ Permalinks, plugins and theme"
wp rewrite structure '/%postname%/' >/dev/null
wp plugin is-installed polylang || wp plugin install polylang
wp plugin activate polylang
wp plugin delete akismet hello >/dev/null 2>&1 || true
wp theme activate corvane
wp theme delete twentytwentythree twentytwentyfour >/dev/null 2>&1 || true

echo "→ Seeding content"
if [[ "${1:-}" == "--reset" ]]; then
  CORVANE_RESET=1 docker compose run --rm -T -e CORVANE_RESET=1 cli eval-file /seed/seed.php --user=admin
else
  wp eval-file /seed/seed.php --user=admin
fi
echo "→ Seeding the journal"
wp eval-file /seed/seed-blog.php --user=admin
wp rewrite flush --hard >/dev/null 2>&1 || wp rewrite flush

cat <<MSG

  Corvane Hotels is running.

  Site      $URL
  Admin     $URL/wp-admin   (admin / corvane)
  REST API  $URL/wp-json/wp/v2/hotel?lang=fr

MSG
