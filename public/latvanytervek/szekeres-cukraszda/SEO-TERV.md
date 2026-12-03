# Szekeres Cukrászda – helyi SEO és migrációs terv

## Most (látványterv)
- `noindex, nofollow, noarchive` meta. A canonical a jelenlegi éles domainre mutat, így a látványterv semmilyen helyezést nem vehet el.
- Előkészítve: egyedi title és description, egyetlen H1, logikus H2/H3 szerkezet, alt szövegek, OG-címkék, `Bakery` JSON-LD.

## Kulcsszavak és helyük az oldalon
| Kifejezés | Hol |
|---|---|
| Cukrászda Mohács, Mohácsi cukrászda | title, description, H1 környezete, JSON-LD, lábléc |
| Szekeres Cukrászda | title, logó alt, JSON-LD, Történet |
| Tortarendelés Mohács, Születésnapi torta Mohács | Tortarendelés szekció (H2, alkalomválasztó), később saját aloldal |
| Esküvői torta Mohács | csak az ügyfél megerősítése után (saját aloldal) |
| Fagylaltozó Mohács | Kínálat / Fagylalt, később saját aloldal |

## Élesítés (migráció)
1. **URL-leképezés, 301-es átirányításokkal:**
   - `/tortenelem` → `/tortenetunk`
   - `/cukraszat` → `/kinalatunk`
   - `/kapcsolat` → `/kapcsolat` (marad)
   - `/pályázat` → `/palyazat` (az ékezetes URL is maradjon működőképes)
2. Legyen saját, indexelhető aloldala a **Tortarendelésnek**, a **Fagylaltnak** és az **Esküvői tortáknak** (ez utóbbi csak megerősítés után), egyedi title és description elemekkel.
3. Mehet ki a `sitemap.xml` és a `robots.txt`, a Search Console-ban pedig a domain-tulajdon ellenőrzése és a sitemap beküldése.
4. **Google Cégprofil:** a nyitvatartás, a kategóriák (Cukrászda, Fagylaltozó), a fotók és a weboldal-link egyezzen az oldallal. A NAP-adatok (név, cím, telefon) mindenhol azonosak legyenek.
5. JSON-LD bővítése: `openingHoursSpecification` (ha megvan a nyitvatartás), `image`, `priceRange` (csak ha az ügyfél megadja).
6. Élesítés után 4–6 hétig követni kell a Search Console-ban a 404-es hibákat és a helyezéseket.
7. Teljesítmény: a képek WebP/AVIF-ben és `srcset`-tel menjenek, a betűk helyben legyenek (ez már így van), a beágyazások maradjanak késleltetettek.
