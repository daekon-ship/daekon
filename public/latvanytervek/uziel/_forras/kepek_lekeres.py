# Uziel látványterv – képjelöltek gyűjtése GitHub Actions runneren (a fejlesztői környezet nem éri el a képforrásokat).
# search: Wikimedia Commons + Unsplash keresés, licenc-metaadat, előnézetek és kontaktlapok.
# files: kiválasztott képek letöltése nagy felbontásban (helyi optimalizáláshoz).
import json, os, re, time, urllib.parse, urllib.request
from PIL import Image, ImageDraw

UA = {"User-Agent": "DAEKON-latvanyterv/1.0 (https://daekon.hu; hello@daekon.hu)", "Accept": "application/json"}
OUT = "public/latvanytervek/uziel/_forras/jeloltek"
os.makedirs(OUT, exist_ok=True)
LOG = []


def log(*a):
    print(*a)
    LOG.append(" ".join(str(x) for x in a))


def get(url, tries=3):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return r.read()
        except Exception as e:
            log("retry", url[:120], e)
            time.sleep(2 * (i + 1))
    return None


def strip(s):
    return re.sub("<[^>]+>", "", s or "").strip()


OK = re.compile(r"^(CC0( 1\.0)?|Public domain|PD.*|CC BY(-SA)? [0-9.]+( [A-Za-z]+)?)$", re.I)
BAN = re.compile(r"(petrobras|shell plc|royal dutch shell|equinor|statoil|chevron|exxon|totalenergies|aker|saipem|technip|subsea ?7|schlumberger|halliburton|baker hughes|transocean|modec|sbm offshore)", re.I)


def commons(q, limit):
    api = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
        "action": "query", "format": "json", "generator": "search", "gsrsearch": "filetype:bitmap " + q,
        "gsrnamespace": 6, "gsrlimit": limit, "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": 400})
    d = get(api)
    if not d:
        return []
    pages = json.loads(d).get("query", {}).get("pages", {})
    res = []
    for p in sorted(pages.values(), key=lambda x: x.get("index", 0)):
        if "imageinfo" not in p:
            continue
        ii = p["imageinfo"][0]
        m = ii.get("extmetadata", {})
        v = lambda k: strip(m.get(k, {}).get("value"))
        lic = v("LicenseShortName")
        txt = " ".join([v("Artist"), v("Credit"), v("ImageDescription"), p["title"]])
        if ii["width"] < 2000 or not OK.match(lic or "") or BAN.search(txt):
            continue
        res.append({"src": "commons", "title": p["title"], "w": ii["width"], "h": ii["height"],
                    "page": ii.get("descriptionurl"), "license": lic, "license_url": v("LicenseUrl"),
                    "author": v("Artist")[:160], "credit": v("Credit")[:200], "desc": v("ImageDescription")[:240],
                    "thumb": ii.get("thumburl"), "q": q})
    return res


def unsplash(q, n):
    d = get("https://unsplash.com/napi/search/photos?" + urllib.parse.urlencode({"query": q, "per_page": n}))
    if not d:
        return []
    try:
        rs = json.loads(d).get("results", [])
    except Exception as e:
        log("unsplash parse", e, d[:200])
        return []
    res = []
    for r in rs:
        if r.get("premium") or r.get("plus") or r.get("sponsorship"):
            continue
        if r["width"] < 2400:
            continue
        txt = " ".join([r.get("description") or "", r.get("alt_description") or "", r["user"].get("name") or ""])
        if BAN.search(txt):
            continue
        res.append({"src": "unsplash", "id": r["id"], "w": r["width"], "h": r["height"], "page": r["links"]["html"],
                    "license": "Unsplash License", "license_url": "https://unsplash.com/license",
                    "author": r["user"]["name"], "author_url": r["user"]["links"]["html"],
                    "desc": (r.get("alt_description") or r.get("description") or "")[:240],
                    "thumb": r["urls"]["small"], "raw": r["urls"]["raw"], "q": q})
    return res


cfg = json.load(open("public/latvanytervek/uziel/_forras/kepek_keres.json"))
if cfg["mode"] == "search":
    seen, allr = set(), []
    for topic, qs in cfg["topics"].items():
        for q in qs:
            for r in commons(q, cfg.get("commons", 12)) + unsplash(q, cfg.get("unsplash", 20)):
                key = r.get("title") or r.get("id")
                if key in seen:
                    continue
                seen.add(key)
                r["topic"] = topic
                allr.append(r)
        log(topic, sum(1 for r in allr if r["topic"] == topic))
    ims = {}
    for i, r in enumerate(allr):
        r["n"] = i
        b = get(r["thumb"])
        if not b:
            continue
        open(f"{OUT}/_t.jpg", "wb").write(b)
        try:
            im = Image.open(f"{OUT}/_t.jpg").convert("RGB")
            im.thumbnail((400, 300))
            ims[i] = im
        except Exception as e:
            log("thumb fail", i, e)
    for topic in cfg["topics"]:
        items = [r for r in allr if r["topic"] == topic and r["n"] in ims]
        for page in range(0, len(items), 24):
            chunk = items[page:page + 24]
            cols = 4
            rows = (len(chunk) + cols - 1) // cols
            sheet = Image.new("RGB", (cols * 410, rows * 330), "white")
            d = ImageDraw.Draw(sheet)
            for k, r in enumerate(chunk):
                x, y = (k % cols) * 410, (k // cols) * 330
                sheet.paste(ims[r["n"]], (x + 5, y + 5))
                d.rectangle([x + 5, y + 5, x + 80, y + 25], fill="black")
                d.text((x + 9, y + 9), f"#{r['n']} {r['src'][0].upper()}", fill="white")
                d.text((x + 5, y + 310), f"{r['w']}x{r['h']} {r['license'][:24]}", fill="black")
            sheet.save(f"{OUT}/sheet-{topic}-{page // 24}.jpg", quality=82)
    json.dump(allr, open(f"{OUT}/jeloltek.json", "w"), ensure_ascii=False, indent=1)
    if os.path.exists(f"{OUT}/_t.jpg"):
        os.remove(f"{OUT}/_t.jpg")
else:
    cand = {r["n"]: r for r in json.load(open(f"{OUT}/jeloltek.json"))}
    for sel in cfg["files"]:
        r = cand[sel["n"]]
        if r["src"] == "unsplash":
            url = r["raw"] + "&w=2560&q=85&fm=jpg"
        else:
            pages = json.loads(get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
                "action": "query", "format": "json", "titles": r["title"], "prop": "imageinfo",
                "iiprop": "url", "iiurlwidth": 2560})))["query"]["pages"]
            url = list(pages.values())[0]["imageinfo"][0]["thumburl"]
        b = get(url)
        if b:
            open(f"{OUT}/full-{sel['slug']}.jpg", "wb").write(b)
            log("ok", sel["slug"], len(b))
        else:
            log("FAIL", sel["slug"])
open(f"{OUT}/log.txt", "w").write("\n".join(LOG))
