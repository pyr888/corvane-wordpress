#!/usr/bin/env bash
# Export the site the way a migration would start: WXR (all languages) + REST snapshots.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p export
docker compose run --rm -T cli export --dir=/tmp --filename_format=corvane.wxr --stdout > export/corvane.wxr
URL="${WP_URL:-http://localhost:${WP_PORT:-8080}}"
for type in hotel pages posts; do
  for lang in en de fr it es nl; do
    curl -s "$URL/wp-json/wp/v2/$type?lang=$lang&per_page=100&context=view" > "export/$type-$lang.json"
  done
done
echo "Wrote export/corvane.wxr and export/*.json"
