# Corvane Hotels — self-installing WordPress image (Railway, Render, Fly…).
# On first boot it installs WordPress, Polylang and the theme, then seeds all content.
FROM wordpress:6-php8.3-apache

ARG POLYLANG_VERSION=3.9.2

# WP-CLI
ADD --chmod=755 https://github.com/wp-cli/wp-cli/releases/download/v2.12.0/wp-cli-2.12.0.phar /usr/local/bin/wp

# Polylang, theme and seed go into the WordPress source tree that the official
# entrypoint copies to /var/www/html on start.
ADD https://downloads.wordpress.org/plugin/polylang.${POLYLANG_VERSION}.zip /tmp/polylang.zip
RUN php -r '$z = new ZipArchive; $z->open("/tmp/polylang.zip") === true or exit(1); $z->extractTo("/usr/src/wordpress/wp-content/plugins/"); $z->close();' \
 && rm /tmp/polylang.zip \
 && rm -rf /usr/src/wordpress/wp-content/plugins/akismet /usr/src/wordpress/wp-content/plugins/hello.php \
           /usr/src/wordpress/wp-content/themes/twentytwenty*

COPY wp-content/themes/corvane /usr/src/wordpress/wp-content/themes/corvane
COPY seed /usr/src/corvane-seed
COPY deploy/corvane-entrypoint.sh /usr/local/bin/corvane-entrypoint.sh
RUN chown -R www-data:www-data /usr/src/wordpress/wp-content /usr/src/corvane-seed \
 && chmod +x /usr/local/bin/corvane-entrypoint.sh

ENTRYPOINT ["corvane-entrypoint.sh"]
CMD ["apache2-foreground"]
