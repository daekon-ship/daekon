# Osman Kebab – élesítési lépések

## Kapcsoló (1 fájl)
`js/data/business.js` → `OSMAN_SITE`:
- `live: true` – eltűnik a lábléc „látványterv” sora
- **A cél nem az SMS:** élesítés előtt kell a webes rendelésfogadás + rendeléskezelő admin (külön fejlesztés, szerveroldal + adatbázis). Az alábbi `orderMode: 'sms'` csak átmeneti tartalék.
- `orderMode: 'sms'` – valódi rendelés: név, telefon, (házhoznál) cím; a vevő saját telefonja SMS-ben küldi az Osman számára (+36 30 095 3880). Szerver, adatbázis, fizetés nem kell.
- `domain: 'https://…'`

## index.html
- `<meta name="robots" content="noindex, nofollow">` → `index, follow`
- `canonical` és `og:image` URL → saját domain
- `_eles/robots.txt`, `_eles/sitemap.xml` → a webroot gyökerébe, `DOMAIN` csere
- `adatkezeles.html`, `impresszum.html`, `404.html`: robots meta → index (404 maradhat noindex)

## Feltöltés (FTP / tárhely)
Kell: `index.html, adatkezeles.html, impresszum.html, 404.html, manifest.webmanifest, css/, js/, fonts/, img/` (+ robots.txt, sitemap.xml).
Nem kell: `_forras/, _kutatas/, _tesztek/, _eles/, logo/, *.md`.

## Nyitvatartás megerősítése után
- `business.js` → `hours.confirmed: true` (és a `weekly` a megerősített rend szerint) – ekkor jelenik meg a „Ma:” sor és a zárva-figyelmeztetés.
- `index.html` JSON-LD: `openingHoursSpecification` visszatétele a megerősített rend szerint.
- `impresszum.html`: Üzemeltető és Tárhelyszolgáltató szakasz kitöltése.

## Ügyféltől még kell
- Cégnév, adószám (impresszumba), a nyitvatartás végső megerősítése
- Aktuális árak (étlaptábla dátuma), baklava ára
- Ha kell: saját domain, Google Cégprofil összekötés
- Később opcionális: online fizetés (SimplePay/Barion) és szerveroldali rendelésfogadás
