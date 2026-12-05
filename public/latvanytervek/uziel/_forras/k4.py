# Uziel V4.5 – 4K képforrások: keresés (>=3840 px) és eredeti fájlok letöltése a Commonsból.
import json, os, re, time, urllib.parse, urllib.request, hashlib
from PIL import Image, ImageDraw
Image.MAX_IMAGE_PIXELS = None
UA = {"User-Agent": "DAEKON-latvanyterv/1.1 (https://daekon.hu; hello@daekon.hu)"}
OUT = "public/latvanytervek/uziel/_forras/k4"; os.makedirs(OUT, exist_ok=True)
LOG = []
def log(*a): print(*a); LOG.append(" ".join(map(str, a)))
def get(url, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180) as r: return r.read()
        except Exception as e: log("retry", url[:100], e); time.sleep(3 * (i + 1))
def strip(s): return re.sub("<[^>]+>", "", s or "").strip()
OK = re.compile(r"^(CC0( 1\.0)?|Public domain|PD.*|CC BY(-SA)? [0-9.]+( [A-Za-z]+)?)$", re.I)
BAN = re.compile(r"(petrobras|shell plc|royal dutch shell|equinor|statoil|chevron|exxon|totalenergies|aker|saipem|technip|subsea ?7|schlumberger|halliburton|baker hughes|transocean|modec|sbm offshore|personality rights|trademark)", re.I)
def meta(titles, extra=None):
    q = {"action": "query", "format": "json", "titles": "|".join(titles), "prop": "imageinfo|templates", "iiprop": "url|size|extmetadata|sha1|mime", "iiurlwidth": 480, "tllimit": "max", "tlnamespace": 10}
    return json.loads(get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(q)))["query"]["pages"].values()
def info(p):
    ii = p["imageinfo"][0]; m = ii.get("extmetadata", {}); v = lambda k: strip(m.get(k, {}).get("value"))
    tpl = [t["title"] for t in p.get("templates", [])]
    return {"title": p["title"], "w": ii["width"], "h": ii["height"], "mime": ii.get("mime"), "page": ii.get("descriptionurl"), "url": ii.get("url"), "thumb": ii.get("thumburl"),
            "license": v("LicenseShortName"), "license_url": v("LicenseUrl"), "author": v("Artist")[:160], "credit": v("Credit")[:200],
            "desc": v("ImageDescription")[:300], "restrictions": v("Restrictions"), "date": v("DateTimeOriginal")[:40], "sha1": ii.get("sha1"),
            "problems": [t for t in tpl if re.search(r"delet|copyvio|no (license|source|permission)|flickrreview/(failed|bad)|disputed|personality|trademark", t, re.I)]}
cfg = json.load(open("public/latvanytervek/uziel/_forras/k4_keres.json"))
if cfg["mode"] == "search":
    allr, seen = [], set()
    for topic, qs in cfg["topics"].items():
        for q in qs:
            api = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "format": "json", "list": "search", "srsearch": "filetype:bitmap filew:>3800 " + q, "srnamespace": 6, "srlimit": cfg.get("limit", 30)})
            d = get(api)
            titles = [x["title"] for x in json.loads(d)["query"]["search"]] if d else []
            for i in range(0, len(titles), 20):
                for p in meta(titles[i:i + 20]):
                    if "imageinfo" not in p or p["title"] in seen: continue
                    r = info(p)
                    if r["w"] < 3840 or not OK.match(r["license"] or "") or BAN.search(r["author"] + r["credit"] + r["desc"] + r["title"]) or r["problems"]: continue
                    seen.add(p["title"]); r["topic"] = topic; r["q"] = q; allr.append(r)
        log(topic, sum(1 for r in allr if r["topic"] == topic))
    ims = {}
    for i, r in enumerate(allr):
        r["n"] = i; b = get(r["thumb"]) if r["thumb"] else None
        if not b: continue
        open(f"{OUT}/_t", "wb").write(b)
        try: im = Image.open(f"{OUT}/_t").convert("RGB"); im.thumbnail((480, 320)); ims[i] = im
        except Exception as e: log("thumb", i, e)
    for topic in cfg["topics"]:
        items = [r for r in allr if r["topic"] == topic and r["n"] in ims]
        for pg in range(0, len(items), 20):
            ch = items[pg:pg + 20]; cols = 4; rows = (len(ch) + cols - 1) // cols
            sh = Image.new("RGB", (cols * 490, rows * 350), "white"); d = ImageDraw.Draw(sh)
            for k, r in enumerate(ch):
                x, y = (k % cols) * 490, (k // cols) * 350; sh.paste(ims[r["n"]], (x + 5, y + 5))
                d.rectangle([x + 5, y + 5, x + 60, y + 24], fill="black"); d.text((x + 9, y + 9), f"#{r['n']}", fill="white")
                d.text((x + 5, y + 330), f"{r['w']}x{r['h']} {r['license'][:20]}", fill="black")
            sh.save(f"{OUT}/sheet-{topic}-{pg // 20}.jpg", quality=85)
    if os.path.exists(f"{OUT}/_t"): os.remove(f"{OUT}/_t")
    json.dump(allr, open(f"{OUT}/jeloltek.json", "w"), ensure_ascii=False, indent=1)
else:
    res = {}
    for slug, title in cfg["files"].items():
        r = info(list(meta([title]))[0]); b = get(r["url"])
        if not b: log("FAIL", slug); continue
        ext = ".png" if r["mime"] == "image/png" else ".jpg"
        open(f"{OUT}/orig-{slug}{ext}", "wb").write(b)
        r["sha1_ok"] = hashlib.sha1(b).hexdigest() == r["sha1"]; r["bytes"] = len(b); res[slug] = r
        log("ok", slug, r["w"], r["h"], len(b), r["sha1_ok"])
    json.dump(res, open(f"{OUT}/" + cfg.get("out","eredeti.json"), "w"), ensure_ascii=False, indent=1)
open(f"{OUT}/log.txt", "w").write("\n".join(LOG))
