# Színezd Újra – Szobafestés Szeged: átadás (1. kör, 2026.12.24.)

Élő: https://daekon-ship.github.io/daekon/latvanytervek/szinezd-ujra/ (noindex)

## A három irány
1. **A képek helye (választott).** Leveszed a képeket, és ott marad a helyük a megfakult falon. A látogató átfesti a falat, a munkák ugyanarra a friss falra kerülnek vissza. Napfénysárga, mészfehér, tinta; Sansita + Familjen Grotesk. Egyetlen fal fut a mennyezettől a parkettáig. AI-szag: alacsony, mert egy hétköznapi megfigyelésből indul. Emlékezetes: a szlogent szó szerint megmutatja. Mobil: ujjal festhető, a függőleges görgetés szabad marad. Kockázat: fotók nélkül a galéria csak minta.
2. **Színlegyező.** Az egész oldal egy kihajtható festékskála, minden szakasz egy színkártya. Tiszakék, rózsa, homok; Hepta Slab + Rethink Sans. Aláírás: a kiválasztott kártya átszínezi az oldalt. AI-szag: közepes, a színkártya gyakori fogás festős oldalakon. Mobilon a legyező szűk. Egy eleme megmaradt: a színválasztó és a „Miben segítünk” skála.
3. **Ragasztószalag.** Fehér oldal, a tartalmat kék festőszalag takarja, letépésre éles szélű színmezők maradnak. Kék, fehér, narancs; Gabarito + Reddit Sans. Aláírás: a szalag lehúzása. AI-szag: alacsony, de öncélú: a szalag eltakarja a munkákat, és elviszi a figyelmet a hívásról. Egy eleme megmaradt a 3. lépésnél.

## Mozgások
| Mi | Mikor | Átmenet | Csökkentett mozgásnál |
|---|---|---|---|
| Henger átfesti a falat (WebGL, 2D tartalékkal) | betöltéskor kb. felig; húzásra, egérrel; görgetésre végig | a kész fal színe megegyezik a Munkáink hátterével | álló, félig festett fal, húzásra fest |
| Színváltás | színkártya | az új szín a teljes oldalon megjelenik | azonnali |
| Képek a falra kerülnek (Motion) | belépéskor, asztalon | | nincs |
| Négy lépés egy falon | görgetés | az utolsó állapot a kapcsolat színébe fut | azonnali állapotváltás |

## Rendszer
- Színek: `--szin` (egy kiemelőszín, választható), `--tinta #1E2623`, `--mesz #FAFAF7`, `--fako #D8D1BD`.
- Betűméret: H1 33–54 px, H2 30–42 px, H3 24–27 px, szöveg 17–19 px. Mind helyben tárolt woff2, ő/ű ellenőrizve.
- Töréspontok: 820 px (mobil elrendezés, képsín, hívósáv), 1080 px (menü).
- Fájlok: `js/config.js` (adatok, fotók, logó), `js/wall.js` (fal), `js/app.js` (működés). Motion 11.18.2 helyben. GSAP, Three.js, HorizonX nincs benne.

## Fotó és logó beillesztése
Kép az `img/` mappába, majd a `js/config.js` `munkak` listájában `src`, `alt`, `felirat`. Kitöltött helynél a kattintásra nagyítás magától működik. Logó: a `logo` mező. A logó megérkezése után a négy falszínt ahhoz kell hangolni.

## Helykitöltő
- A hat keretben festésminta van, nem munkafotó.
- A fejlécben a név betűvel szedve, nem a logójuk.
- A falszínek és a nevük a mi javaslatunk.

## Ügyféllel egyeztetendő
1. Logó eredeti fájlban (lehetőleg SVG vagy PDF), és 6–10 munkafotó nagy méretben, köztük egy előtte–utána pár.
2. Pontos szolgáltatáslista. Biztos: szobafestés. Kérdés: lépcsőház, mázolás, tapétázás, gipszkarton, hőszigetelés, homlokzat.
3. Stimmel-e a négy lépés (felmérés, ajánlat, festés, takarítással átadás)?
4. Szegeden kívül hova mennek ki?
5. Kiírható-e a szegedszinezdujra@gmail.com, és kérnek-e SMS-t?
6. Fogadnak-e ügyfelet a Hajós utcai címen, vagy csak levelezési cím?
7. Domain: szegediszobafestes.hu megfelel-e?

## Élesítés előtt
noindex levétele, canonical és og:image a végleges domainnel, adatkezelési tájékoztató, Google Cégprofil összekötése.
