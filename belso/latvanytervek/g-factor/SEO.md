# G-Factor – helyi SEO előkészítés

> Keresési **célok**, nem igazolt keresési volumenadatok. Kulcsszóhalmozás és települési duplikált aloldalak nincsenek.

## Célkifejezések és lefedésük
| Cél | Hol jelenik meg természetesen |
|---|---|
| könyvelő Gödöllő | `<title>` („Könyvelő Gödöllőn…”), meta description |
| könyvelés Gödöllő | H1 része („Könyvelés Gödöllőn”), nyitó bekezdés, OG |
| könyvelőiroda Gödöllő | **szándékosan nincs** – nem igazolt, hogy van ügyfélfogadó iroda. Ha az ügyfél megerősíti, a Kapcsolat szekció és a title bővíthető. |
| vállalkozások könyvelése Gödöllő | H2 „Könyvelés gödöllői vállalkozásoknak”; „Vállalkozások könyvelése” kategória (jóváhagyásra vár) |
| könyvelő Pest vármegye | **szándékosan nincs** – a szolgáltatási terület nem igazolt. Megerősítés után: `areaServed` + egy mondat a Kapcsolat szekcióban. |
| online könyvelés | **kizárólag ügyfél-megerősítés után** (`config.online.approved`). |

## Élesítéskor
1. `index.html`: `<meta name="robots" content="noindex, nofollow">` és a `googlebot` sor törlése, `og:url` + `<link rel="canonical">` az éles domainre.
2. A látványterv **nem kerülhet** az éles sitemapbe (a DAEKON repóban nincs sitemap; az éles oldalhoz külön, csak az éles URL-ekkel).
3. `js/config.js`: `demoMode: false`, jóváhagyott tételek `approved: true`.
4. Strukturált adat bővítése (csak megerősített adatokkal):

```json
{
  "@context": "https://schema.org",
  "@type": "AccountingService",
  "name": "G-Factor",
  "legalName": "G-Factor Kereskedelmi és Szolgáltató Kft.",
  "url": "https://<éles-domain>/",
  "logo": "https://<éles-domain>/arculat/1-monogram-vilagos.svg",
  "image": "https://<éles-domain>/img/og.jpg",
  "email": "<megerősített e-mail>",
  "telephone": "<megerősített telefon>",
  "foundingDate": "2020-02-20",
  "taxID": "27341410-2-13",
  "address": {"@type": "PostalAddress", "streetAddress": "Ligeti Juliska utca 19.", "postalCode": "2100", "addressLocality": "Gödöllő", "addressRegion": "Pest", "addressCountry": "HU"},
  "areaServed": ["<megerősített terület>"],
  "founder": {"@type": "Person", "name": "Gaál Éva Nikoletta"}
}
```
Nem kerülhet bele: értékelés (`aggregateRating`), árak, nyitvatartás – amíg nincs valós, igazolt adat.

## Hozzáférés-korlátozás
A GitHub Pages nyilvános tárhely: tényleges jelszavas védelem itt **nem lehetséges** (a `noindex` csak kérés a keresőknek). Ha valódi korlátozás kell, a látványtervet a DAEKON VPS-en, külön, elszigetelt, jelszóval védett (HTTP Basic Auth) helyen lehet bemutatni – az élő szolgáltatások érintése nélkül.
