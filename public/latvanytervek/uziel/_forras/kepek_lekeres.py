# Uziel látványterv – Wikimedia Commons képjelöltek lekérése (GitHub Actions runneren fut).
# search mód: keresés + 520px előnézetek + licenc-metaadat. files mód: kiválasztott fájlok nagy felbontásban.
import json, os, re, time, urllib.parse, urllib.request
UA = {"User-Agent": "DAEKON-latvanyterv/1.0 (https://daekon.hu; hello@daekon.hu)"}
API = "https://commons.wikimedia.org/w/api.php"
OUT = "public/latvanytervek/uziel/_forras/jeloltek"
def get(url, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r: return r.read()
        except Exception as e:
            print("retry", url, e); time.sleep(3 * (i + 1))
    return None
def strip(s): return re.sub("<[^>]+>", "", s or "").strip()
def info(params):
    q = {"action": "query", "format": "json", "prop": "imageinfo", "iiprop": "url|size|extmetadata|mime"}
    q.update(params)
    d = get(API + "?" + urllib.parse.urlencode(q))
    return json.loads(d)["query"].get("pages", {}) if d else {}
def meta(p):
    ii = p["imageinfo"][0]; m = ii.get("extmetadata", {})
    v = lambda k: strip(m.get(k, {}).get("value"))
    return {"title": p["title"], "w": ii["width"], "h": ii["height"], "page": ii.get("descriptionurl"),
            "license": v("LicenseShortName"), "license_url": v("LicenseUrl"), "artist": v("Artist"),
            "credit": v("Credit")[:200], "desc": v("ImageDescription")[:300], "thumb": ii.get("thumburl")}
OK = re.compile(r"(CC BY|CC-BY|CC0|Public domain|PD)", re.I)
cfg = json.load(open("public/latvanytervek/uziel/_forras/kepek_keres.json"))
os.makedirs(OUT, exist_ok=True)
if cfg.get("mode") == "search":
    seen, res = set(), []
    for q in cfg["queries"]:
        pages = info({"generator": "search", "gsrsearch": q + " filetype:bitmap", "gsrnamespace": 6,
                      "gsrlimit": cfg.get("limit", 14), "iiurlwidth": 520})
        for p in sorted(pages.values(), key=lambda x: x.get("index", 0)):
            if "imageinfo" not in p or p["title"] in seen: continue
            m = meta(p); lic = m["license"] or ""
            if m["w"] < 1600 or not OK.search(lic) or "NC" in lic or "ND" in lic: continue
            seen.add(p["title"]); m["q"] = q; res.append(m)
    for i, m in enumerate(res):
        m["id"] = i; b = get(m["thumb"])
        if b: open(f"{OUT}/t{i:03d}.jpg", "wb").write(b)
    json.dump(res, open(f"{OUT}/jeloltek.json", "w"), ensure_ascii=False, indent=1)
else:
    res = []
    for t in cfg["files"]:
        for p in info({"titles": t["title"], "iiurlwidth": t.get("width", 2400)}).values():
            if "imageinfo" not in p: print("missing", t); continue
            m = meta(p); m["slug"] = t["slug"]; b = get(m["thumb"])
            if b: open(f"{OUT}/full-{t['slug']}.jpg", "wb").write(b); res.append(m)
    json.dump(res, open(f"{OUT}/kivalasztott.json", "w"), ensure_ascii=False, indent=1)
