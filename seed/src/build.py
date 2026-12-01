"""Build seed/content.json from the Python sources. Run: python3 seed/src/build.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from hotels import LANGS, hotels, HOTELS
from pages import pages
from posts import posts, AUTHORS, CATEGORIES

LANGUAGES = [
    {"slug": "en", "locale": "en_GB", "name": "English", "flag": "gb"},
    {"slug": "de", "locale": "de_DE", "name": "Deutsch", "flag": "de"},
    {"slug": "fr", "locale": "fr_FR", "name": "Français", "flag": "fr"},
    {"slug": "it", "locale": "it_IT", "name": "Italiano", "flag": "it"},
    {"slug": "es", "locale": "es_ES", "name": "Español", "flag": "es"},
    {"slug": "nl", "locale": "nl_NL", "name": "Nederlands", "flag": "nl"},
]

IMAGES = {f"hero-{h[0]}.jpg": {"title": f"{h[2]} at dusk", "alt": f"{h[2]} in winter at dusk"} for h in HOTELS}
IMAGES.update({
    "interior-room-2.jpg": {"title": "Bedroom", "alt": "Bedroom with a large window and warm lamps"},
    "interior-lounge.jpg": {"title": "Lounge", "alt": "Fireplace and lamp in a wood-panelled room"},
    "interior-breakfast.jpg": {"title": "Breakfast", "alt": "Breakfast table in soft daylight"},
    "interior-spa.jpg": {"title": "Spa", "alt": "Indoor pool with wood walls and warm light"},
})

MENUS = {
    "primary": [{"type": "hotels", "label": {"en": "Hotels", "de": "Hotels", "fr": "Hôtels", "it": "Hotel", "es": "Hoteles", "nl": "Hotels"}},
                {"type": "page", "key": "journal"},
                {"type": "page", "key": "contact"}],
    "footer": [{"type": "page", "key": "contact"}, {"type": "page", "key": "legal"}, {"type": "page", "key": "privacy"}],
}

SITE = {
    "title": "Corvane Hotels",
    "tagline": "Twelve ski hotels across the Alps",
    "admin": {"user": "admin", "password": "corvane", "email": "admin@corvane-hotels.example"},
}

data = {"site": SITE, "languages": LANGUAGES, "authors": AUTHORS, "categories": CATEGORIES, "images": IMAGES,
        "hotels": hotels(), "pages": pages(), "posts": posts(), "menus": MENUS}

for p in data["posts"]:
    assert set(p["translations"]) == set(LANGS), p["key"]

out = os.path.join(os.path.dirname(__file__), "..", "content.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
n = sum(len(x["translations"]) for k in ("hotels", "pages", "posts") for x in data[k])
print(f"wrote {os.path.normpath(out)}: {n} documents")
