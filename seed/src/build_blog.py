"""Build seed/blog.json. Run: python3 seed/src/build_blog.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from blog import blog
data = blog()
out = os.path.join(os.path.dirname(__file__), "..", "blog.json")
json.dump(data, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
docs = sum(len(p["tr"]) for p in data["posts"])
langs = {}
for p in data["posts"]:
    for l in p["tr"]:
        langs[l] = langs.get(l, 0) + 1
print(f"{len(data['posts'])} articles, {docs} documents, by language: {langs}")
