# Corvane Hotels — WordPress (before the migration)

The "before" website for the **WordPress → Prismic / Next.js migration** demo.
Corvane Hotels is a fictional group of 12 ski hotels across the Alps, in six languages, built on
the Corvane design system.

It is a realistic WordPress build, with the habits a real migration has to deal with:

| What | How it's built in WordPress |
| --- | --- |
| 12 hotels × 6 languages | Custom post type `hotel` + post meta (`town`, `altitude`, `lift_distance`, `rooms`, `season`, `booking_code`…) |
| Page sections | Dynamic Gutenberg blocks `corvane/*`, stored as JSON attributes in `post_content` |
| Home page | A page built from section blocks, incl. two blocks that query content (`hotel-grid`, `latest-posts`) |
| Journal | Standard posts with core blocks, categories (translated), authors, featured images |
| Contact, legal notice, privacy | Pages with raw HTML (classic editor content) |
| Languages | Polylang: `en` (default, no prefix), `/de/`, `/fr/`, `/it/`, `/es/`, `/nl/` — translations linked per document |
| Navigation | One WordPress menu per language and location (main + footer) |
| Images | Media library attachments referenced by ID (`imageId`) inside block attributes |
| Links | Absolute URLs stored in block attributes (e.g. `http://localhost:8080/de/kontakt/`) |
| REST API | Polylang (free) has no REST support: the theme adds `lang`, `translations` and `?lang=` (`inc/rest.php`) |
| UI strings | Hard-coded dictionary in the theme (`inc/i18n.php`): booking bar labels, footer… |

126 documents in total: 72 hotels, 30 pages, 24 journal posts.

## Run it

Requires Docker Desktop.

```bash
./bin/setup.sh            # first run: installs WordPress + Polylang, seeds everything
./bin/setup.sh --reset    # wipe Corvane content and seed again
```

- Site: http://localhost:8080 (German: http://localhost:8080/de/)
- Admin: http://localhost:8080/wp-admin — `admin` / `corvane`
- Port: `WP_PORT=8081 ./bin/setup.sh`

Stop with `docker compose down` (add `-v` to delete the database).

## Where the content is

```bash
# REST API (the theme adds `lang`, a `translations` map and a ?lang= filter: see inc/rest.php)
curl "http://localhost:8080/wp-json/wp/v2/hotel?lang=fr&context=edit" -u admin:<application-password>
curl "http://localhost:8080/wp-json/wp/v2/pages?lang=de"

# Raw block markup of a hotel
docker compose run --rm cli post get <ID> --field=post_content

# WXR export + REST snapshots for every language → ./export
./bin/export.sh
```

A hotel's `post_content` looks like this:

```html
<!-- wp:corvane/hero {"imageId":7,"eyebrow":"Zermatt · Switzerland","title":"Corvane Zermatt","lead":"Ski-in, ski-out…","imageAlt":"…","showBookingBar":true,"destination":"Corvane Zermatt"} /-->
<!-- wp:corvane/hotel-facts {"items":[{"label":"Altitude","value":"1,620 m"},…]} /-->
<!-- wp:corvane/text-image {"imageId":14,"eyebrow":"Rooms",…,"flipped":false} /-->
<!-- wp:corvane/text-image {…,"flipped":true} /-->
<!-- wp:corvane/cta {"heading":"Ready for the first lift?",…} /-->
```

### Mapping to Prismic (suggested)

| WordPress | Prismic |
| --- | --- |
| `hotel` post type | `hotel` page type (repeatable), UID from the slug (drop the `-de`/`-fr` suffix) |
| `page` | `page` page type; front page → `home` (single) |
| `post` + category + author | `article` + `category` and `author` custom types, linked by content relationship |
| `corvane/hero`, `hotel-facts`, `offer`, `text-image` (flipped → variation), `cta` | Slices of the same name |
| `corvane/hotel-grid`, `latest-posts` | Slices with no fields; the query moves to Next.js |
| Polylang languages | Locales `en-gb` (master), `de-de`, `fr-fr`, `it-it`, `es-es`, `nl-nl`; translations via the Polylang `translations` map |
| Menus | `navigation` custom type per locale |
| `inc/i18n.php` strings | A `settings` single type per locale, or stay in code |
| Media library | Prismic media library, mapped by attachment ID |

## Repository

```
docker-compose.yml          WordPress 6 (PHP 8.3) + MariaDB 11 + WP-CLI
bin/setup.sh                install + seed
bin/export.sh               WXR + REST export
seed/content.json           all content, generated from seed/src/*.py
seed/src/                   copy for hotels, pages and posts (python3 seed/src/build.py)
seed/seed.php               WP-CLI script: languages, users, media, documents, menus
seed/images/                16 Unsplash photos (Unsplash License)
wp-content/themes/corvane/  the theme
  blocks/<name>/            block.json + render.php for each section
  assets/js/editor.js       block editor UI (no build step, server-side previews)
  assets/css/               tokens + styles from the Corvane design system
  inc/                      post type, blocks, i18n strings, helpers
```

All companies, people, addresses and phone numbers are fictional.
