import json
import re
import html
import urllib.request
import xml.etree.ElementTree as ET

FEEDS = [
    ("BBC", "https://feeds.bbci.co.uk/news/world/africa/rss.xml"),
    ("Al Jazeera", "https://www.aljazeera.com/xml/rss/all.xml"),
    ("Google News", "https://news.google.com/rss/search?q=Ethiopia&hl=en-US&gl=US&ceid=US:en"),
]

def clean(text):
    text = re.sub(r"<[^>]+>", "", text or "")
    return re.sub(r"\s+", " ", html.unescape(text)).strip()

items = []
for name, url in FEEDS:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        root = ET.fromstring(urllib.request.urlopen(req, timeout=20).read())
    except Exception as e:
        print("failed", name, e)
        continue
    for it in root.iter("item"):
        title = clean(it.findtext("title"))
        body = clean(it.findtext("description"))
        link = it.findtext("link") or ""
        if "ethiopia" not in (title + " " + body).lower():
            continue
        items.append({"title": title, "source": name, "body": body, "link": link})

seen = set()
out = []
for i in items:
    k = i["title"].lower()
    if k in seen:
        continue
    seen.add(k)
    out.append(i)

with open("news.json", "w", encoding="utf-8") as f:
    json.dump(out[:10], f, ensure_ascii=False, indent=2)
