# Dobi Tyre Dealer Kft. – látványterv, 1. kör (2026.12.02.)

**Bemutató:** https://daekon-ship.github.io/daekon/latvanytervek/dobi-tyre-dealer/
Aloldalak: `termekek.html`, `impresszum.html`, `adatkezeles.html`. Nem indexelhető (`noindex, nofollow`), nem éles, az űrlap nem küld és nem tárol adatot.

## Forrásanyag
- Ügyfél e-mailje (2026.12.02.): alap, 1–2 oldalas bemutatkozó oldal, **webshop nélkül**, 7–10 kép; targoncagumi, -ülés, -villa értékesítés; biztonságtechnikai, szerkezeti és fővizsgálatok **intézése**; „a design a névjegyem alapján”.
- Névjegykártya + 3 termékfotó (eredetik: `_forras/`; a beszerelt ülés eredetije a látható rendszám miatt nincs a repóban).

## Három irány (és a választás)
1. **„Futófelület” – választott.** Fehér alap, a névjegy kék–fekete–ezüst sávjai ferde vágásként; döntött, kondenzált címek a logó dőlésére; a hős alatt futófelület-szalag, ami görgetésre gördül. Legközelebb áll a névjegyhez, iparias, de rendezett.
2. „Raktárcsarnok” – sötét, grafit alap, kék fénycsíkok. Elvetve: a névjegy fehér alapú, a logó fehér körvonalai sötéten elvesznek.
3. „Műszaki adatlap” – rácsos, táblázatos, mérethálós. Elvetve fő irányként (túl hideg, ügynökségi), de a villa-rajzban és az ajánlatkérési „mit írjon meg” listákban visszaköszön.

## Arculat (a névjegyről mérve)
| Szerep | Szín | Honnan |
|---|---|---|
| Fő kék | `#0B5EAC` | névjegy alsó sáv / logó (medián `#0B5EAC`, `#0F5DA6`) |
| Mély kék (hover, árnyék) | `#08467F` | származtatott |
| Fekete | `#111110` | logó festékfolt (`#10100E`) |
| Ezüst | `#BCBDC1` | névjegy szürke sáv |
| Grafit | `#6D6E71` | „KFT” felirat, ikonkockák |
| Háttér | `#FFFFFF`, `#F7F7F8`, `#EEEFF1` | – |

Kontraszt (mérve): kék/fehér 6,5:1 · grafit/fehér 5,1:1 · leírások a fekete szekción 9,7:1 · lábléc szöveg ≥ 4,5:1.

**Logó:** a névjegyről vágva, a fehér háttér átlátszóvá alakítva (`img/logo-dobi-tyre-dealer.png`, 785 px széles; fejléc: `-480.webp`). Csak világos háttéren használható (a betűk fehér körvonala sötéten eltűnik). **Az eredeti, jobb minőségű logófájl (vektor / nagy felbontás) kell az élesítéshez.** A bal szélen a festékfolt a névjegy széle miatt egyenesen végződik.

**Tipó:** Roboto (OFL), saját tárhelyen, változó font (wdth 75–100, wght 400–900), latin + latin-ext részhalmaz, ~110 KB a kettő. Címek: wdth 75, dőlt, 800 – a névjegy logójának karaktere. Kenyérszöveg: 17 px, 400. Méretek mérsékeltek: H1 max 50 px, H2 max 39 px.

**Térközök:** szekció 76–132 px (`--sec`), tartalom max 1200 px, oldalmargó 20–44 px. Gombok: −12°-os ferde paralelogramma (a logó dőlése).

## Szerkezet
- **Főoldal:** fejléc + hívásgomb · hős (H1, 2 CTA, telefon/e-mail) · futófelület-szalag · termékek (gumi / ülés / villa, mindhez ajánlatkérő gomb) · vizsgálatok (sötét) · bemutatkozás + cégadat-tábla · galéria · ajánlatkérés (demó űrlap + tel + mailto) · lábléc.
- **Termékek és szolgáltatások:** fejléc fotómozaikkal, ragadós ugrósáv, kategóriánként „mit érdemes megírni az ajánlatkéréshez” lista, előre kitöltött tárgyú **és törzsű** e-mail gombok, vizsgálatok, szűrhető galéria, közvetlen kapcsolat.
- Mobilon alsó hívássáv (Hívás / Ajánlatkérés), ami az ajánlatkérő szekcióban, a láblécben és nyitott menünél eltűnik, és a body alsó paddingja miatt semmit nem takar.

## Mozgás (Motion 11.18.2, helyben – `js/vendor/`)
1. **Betöltés:** a hős elemei lépcsőzetesen úsznak be (0,6 s, 80 ms lépcső); a fotó a névjegy ferde vágása mentén nyílik ki (clip-path, 1 s). Aloldalon a fejléc sávjai csúsznak be.
2. **Görgetés:** a futófelület-szalag mintája a görgetéssel együtt halad – „gördül a gumi”.
3. **Belépés:** minden `[data-rv]` elem egyszer, finoman felúszik (inView, 15%).
4. **Termékfotók:** visszafogott parallaxis a kereten belül, csak asztali nézetben.
5. **Interakció:** mobilmenü, galéria-szűrés, nagyító képváltás, űrlap-visszajelzés.
`prefers-reduced-motion` vagy Motion nélkül minden azonnal látszik (az `anim` osztályt csak a betöltött Motion tartja meg). Nincs töltőképernyő, nincs görgetés-eltérítés.

## Fotók
| Fájl | Tartalom | Felhasználás |
|---|---|---|
| `targoncagumi-feher-*.webp` | fehér tömörgumik ikerkeréken, piros targonca | hős, Termékek 01, galéria, OG-kép |
| `targoncaules-beszerelve-*.webp` | új fekete ülés zöld targoncában | Termékek 02, galéria (a háttérben látszó rendszám elmosva) |
| `targoncaules-uj-csomagolt-*.webp` | új ülés gyári fóliában (a telefonos képernyőkép fekete sávjai levágva) | galéria, aloldal |
WebP, 800/1600 (ill. 600/1080) px, `srcset`, lusta betöltés, valós ALT-szövegek. **Villáról nincs fotó:** helyén vonalas műszaki rajz „Illusztráció” címkével, a galériában szaggatott keretes fotóhelyek (főoldal 1, aloldal 4). Kép bővítése: egy `<figure class="g" data-kat="gumi|ules|villa">` blokk a galériába.

## Egyszerű admin – előkészítve, nem építve
A galéria egységes `<figure>` blokkokból áll `data-kat` kategóriával, így egy későbbi admin (feltöltés, törlés, csere, sorrend, cím, kategória) ezeket egy JSON-ból generálhatja. Ha kell: PHP + JSON tár, munkamenetes jelszavas belépés, CSRF-token, csak JPEG/PNG/WebP, ≤ 8 MB, szerveroldali átméretezés WebP-re. Jóváhagyásig nincs háttérrendszer.

## Tesztek (ténylegesen mérve, Playwright/Chromium)
- 4 oldal × 7 szélesség (320, 360, 390, 768, 1024, 1440, 1920) = 28 nézet: **vízszintes túlcsordulás 0, konzolhiba 0**, minden animált elem láthatóvá válik.
- Működés (390 px): mobilmenü nyit/zár (Esc is), termék-CTA előválasztja a kategóriát, űrlap-validáció hibaüzenetekkel, sikeres demó-visszajelzés, nagyító (nyilak, Esc, lapozás, érintéses húzás), galériaszűrő, mobil hívássáv megjelenése, 15 `tel:` és 5 `mailto:` link, hibás belső horgony 0, relatív linkek mind elérhetők.
- Fejléc-hierarchia: oldalanként 1 H1, H2–H3 sorrendben. Minden képnek van ALT-ja.
- **Lighthouse nem futott** (a munkakörnyezetben nincs telepítve, és nem telepíthető) – pontszámot nem jelentünk. A publikált URL-en Chrome DevToolsból mérhető.

## SEO
Title és meta description oldalanként egyedi (főoldal: a briefben javasolt), szemantikus HTML, Organization JSON-LD a valós cégadatokkal, Open Graph + saját OG-kép. Kulcstémák természetes szövegben (targoncagumi, -ülés, -villa, targoncavizsgálat, szerkezeti/fő/biztonságtechnikai vizsgálat, Debrecen) – halmozás nélkül. Országos kiszolgálás nincs feltüntetve. Éleshez: `_eles/robots.txt`, `_eles/sitemap.xml` (domain cserélendő), a canonical tagek a `<head>`-ben kikommentezve várnak.

## Szándékosan kimaradt / ügyféllel egyeztetendő
- **A névjegyen „Targonca gumik forgalmazása, szerelése, vágása” áll**, az e-mailben csak értékesítés. A szerelés és a gumivágás **nincs** az oldalon – ha az ügyfél megerősíti, beírjuk.
- Személyes ügyfélfogadás a székhelyen? (Most: csak „bejegyzett székhely”.)
- Kiszolgált terület (Debrecen és környéke? országos?) – nincs feltüntetve.
- Targoncavilla-fotók és további gumi/ülés fotók (cél 7–10 kép).
- Jobb minőségű logófájl.
- Domain, tárhelyszolgáltató adatai (impresszum), a nyilvántartó cégbíróság megerősítése, az adatkezelés megőrzési ideje.
- Kér-e űrlapot az élő oldalra, vagy elég a telefon + e-mail?
- Márkák, árak, készlet, szállítási idő, garancia: **szándékosan nincs** – csak igazolt adat kerülhet fel.

## Élesítés előtti teendők
1. `noindex` törlése, canonical + `_eles/robots.txt`, `sitemap.xml` a végleges domainnel; a „Látványterv” szalag törlése.
2. Űrlap: vagy kivétel, vagy szerveroldali küldés (validáció, CSRF, rate limit, spamvédelem) – és az adatkezelési tájékoztató véglegesítése hozzá.
3. Tárhely, HTTPS, impresszum kitöltése; logó csere jobb minőségűre.
4. Lighthouse-mérés a végleges tárhelyen.

## Fájlok
`index.html` (főoldal, a fejléc/lábléc forrása) · `_forras/build.py` + `_forras/test-*.html` → aloldalak (`python3 _forras/build.py`) · `css/dobi.css` · `js/dobi.js` · `fonts/` (Roboto, OFL) · `img/` · `_forras/` (eredeti képek) · `_eles/` (élesítési sablonok) · `v-*.png` (előnézetek).
