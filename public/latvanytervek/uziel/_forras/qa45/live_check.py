# Compare the published GitHub Pages files with the repository files and check critical content.
import hashlib, json, sys, urllib.request, re
BASE = "https://daekon-ship.github.io/daekon/latvanytervek/uziel/"
FILES = ["index.html", "js/uziel.js", "js/i18n-hu.js", "css/uziel.css", "IMAGE-LICENSES.md"]
out = {"files": {}}
for f in FILES:
    live = urllib.request.urlopen(urllib.request.Request(BASE + f, headers={"Cache-Control": "no-cache"}), timeout=60).read()
    repo = open("public/latvanytervek/uziel/" + f, "rb").read()
    out["files"][f] = {"live_sha256": hashlib.sha256(live).hexdigest(), "repo_sha256": hashlib.sha256(repo).hexdigest(), "equal": live == repo, "bytes": len(live)}
html = urllib.request.urlopen(BASE, timeout=60).read().decode()
hu = urllib.request.urlopen(BASE + "?lang=hu", timeout=60).read().decode()
allpub = html + urllib.request.urlopen(BASE + "js/i18n-hu.js", timeout=60).read().decode()
out["robots"] = re.search(r'<meta name="robots" content="([^"]+)"', html).group(1)
out["count_1756"] = allpub.count("1756"); out["count_1765"] = allpub.count("1765")
out["hu_url_status"] = 200 if hu else None
imgs = sorted(set(re.findall(r'img/photo/[a-z0-9.-]+', html)))
bad = []
for i in imgs:
    try:
        r = urllib.request.urlopen(urllib.request.Request(BASE + i, method="HEAD"), timeout=60)
        if r.status != 200: bad.append((i, r.status))
    except Exception as e: bad.append((i, str(e)))
out["images_checked"] = len(imgs); out["images_bad"] = bad
for p in ["belso/latvanytervek/uziel/FACT-CHECK.md", "latvanytervek/uziel/ATADAS.md", "latvanytervek/uziel/_qa/", "latvanytervek/uziel/v1/"]:
    try: s = urllib.request.urlopen("https://daekon-ship.github.io/daekon/" + p, timeout=30).status
    except Exception as e: s = str(e)
    out.setdefault("internal_paths", {})[p] = s
json.dump(out, open(sys.argv[1], "w"), indent=1); print(json.dumps(out, indent=1))
