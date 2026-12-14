# Fog-Alom – élesítési lépések (csak Roland külön jóváhagyása után)

1. Domain kiválasztása és megvásárlása (jóváhagyás nélkül NEM).
2. `index.html`, `impresszum.html`, `adatvedelem.html`:
   - `<meta name="robots" content="noindex, nofollow, noarchive">` → `index, follow`
   - `googlebot` sor törlése
   - `og:image` → `https://DOMAIN.hu/img/og.jpg`; `<link rel="canonical" href="https://DOMAIN.hu/">` hozzáadása
3. Bemutató sáv (`.demo`) és a `.jel` címkék eltávolítása (vagy `html.jel-ki` alapértelmezettként), `logo.html` kivétele.
4. `robots.txt` és `sitemap.xml` (ebből a mappából) a gyökérbe, DOMAIN cserével.
5. Strukturált adat (JSON-LD az `index.html`-ben): csak az ügyfél által visszaigazolt adatok maradjanak. Organization típus marad (nincs ügyfélfogadás).
6. Impresszum: tárhelyszolgáltató, nyilvántartó bíróság; adatvédelmi tájékoztató: jogalap, megőrzési idő, tárhely-naplózás.
7. Google Search Console + Cégprofil: csak ha az ügyfél kéri; a Cégprofil szolgáltatási területtel, cím elrejtésével (nincs ügyfélfogadás).
8. Követőkód nincs, süti nincs – ha később lesz, sütitájékoztató is kell.
