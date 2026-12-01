# Corvane Hotels - self-installing WordPress image (Railway, Render, Fly...).
# On first boot it installs WordPress, Polylang and the theme, then seeds all content.
FROM wordpress:6-php8.3-apache

ARG POLYLANG_VERSION=3.9.2

# WP-CLI, from the official image (no download at build time)
COPY --from=wordpress:cli-php8.3 /usr/local/bin/wp /usr/local/bin/wp

# Polylang, theme and seed go into the WordPress source tree that the official
# entrypoint copies to /var/www/html on start.
RUN curl -fsSL --retry 5 --retry-delay 3 --retry-all-errors -o /tmp/polylang.zip "https://downloads.wordpress.org/plugin/polylang.${POLYLANG_VERSION}.zip"
RUN php -r '$z = new ZipArchive; $z->open("/tmp/polylang.zip") === true or exit(1); $z->extractTo("/usr/src/wordpress/wp-content/plugins/"); $z->close();'
RUN rm -rf /tmp/polylang.zip /usr/src/wordpress/wp-content/plugins/akismet /usr/src/wordpress/wp-content/plugins/hello.php /usr/src/wordpress/wp-content/themes/twentytwenty*

COPY wp-content/themes/corvane /usr/src/wordpress/wp-content/themes/corvane
COPY seed /usr/src/corvane-seed
COPY deploy/corvane-entrypoint.sh /usr/local/bin/corvane-entrypoint.sh
RUN chown -R www-data:www-data /usr/src/wordpress/wp-content /usr/src/corvane-seed && chmod +x /usr/local/bin/corvane-entrypoint.sh

ENTRYPOINT ["corvane-entrypoint.sh"]
CMD ["apache2-foreground"]
