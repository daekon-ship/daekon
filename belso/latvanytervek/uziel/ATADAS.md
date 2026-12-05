# UZIEL Kft. / Uziel Ltd. – látványterv átadás (BELSŐ)

> **V4.3 – 2026-12-05, szakmai audit utáni korrekció.** Ez a fájl már nem a publikált mappában van. Az alábbi V1-es leírás történeti; az aktuális szakmai állapotot a `FACT-CHECK.md`, a nyitott kérdéseket a `CLIENT-QUESTIONS.md` tartalmazza. Az EN 1756 megnevezés **minden publikus szövegből törölve**, EN 1765-re csak az ügyfél megerősítése után cserélhető. Visszaállítási pont: `50b1fa1` (`git checkout 50b1fa1 -- public/latvanytervek/uziel`). A V1 mentés helye: `belso/latvanytervek/uziel/v1/`, QA-képek: `belso/latvanytervek/uziel/_qa/`.

**Állapot:** V1 látványterv, 2026.12.02. – nem végleges, ügyféljóváhagyás nincs. `noindex`.
**Élő bemutató:** https://daekon-ship.github.io/daekon/latvanytervek/uziel/ (magyar: `?lang=hu`)
**Forrás:** az ügyfél 16 oldalas prezentációja (*Uziel Ltd – Flexible hose engineering.pdf*, 2026.08.07.) és a DAEKON-brief. Más ügyféladatot nem használtam.

## Kreatív irányok (3 → 1)
1. **„Qualification Gap” – kiválasztva.** Az oldal az UZIEL valódi értékajánlatára épül: a minősítővizsgálat és a valós üzem közötti különbségre. Sötét, filmes, fotós blokkok váltakoznak világos, mérnöki „adatlap” blokkokkal. Műszaki rajzvonalak, kódolt tételek (C-01, T-01, A-01), annotált keresztmetszet.
2. „Offshore Logbook” – dokumentarista naplóforma, monó tipó, időrend. Elvetve, mert túl kevés valós projekt-/időrendi adat van hozzá, és könnyen kitaláltnak hatna.
3. „Cross-section” – minden a tömlő-keresztmetszet köré szervezve. Elvetve teljes koncepcióként (túl szűk a 8 szolgáltatáshoz), de aláírás-elemként beépült a 02-es szekcióba.

## Tipográfia
- **Archivo** változtatható betűtípus (wght 400–900, wdth 75–125), helyben: `fonts/archivo-var.woff`. Címek: 640–660 vastagság, 86–88% szélesség, svájci, mondatkezdő írásmód.
- **IBM Plex Mono Medium** (`fonts/plex-mono-medium.woff`): címkék, kódok, annotációk. Legkisebb méret 0,7rem (11,2 px).
- Skála (mérsékelt, nincs óriás betű): H1 `clamp(2.1rem … 3.5rem)`, H2 `clamp(1.65rem … 2.55rem)`, H3 `clamp(1.12rem … 1.3rem)`, törzsszöveg 17 px (mobilon 16 px).
- Fraunces nincs használva.

## Színek
| Token | Érték | Szerep |
|---|---|---|
| `--navy` | #071421 | sötét, filmes szakaszok, fejléc |
| `--midnight` | #102538 | számítási szakasz |
| `--steel` | #64748B | másodlagos szöveg, címkék |
| `--silver` | #CBD5E1 | rajzvonalak |
| `--off` | #F7F9FC | világos szakaszok |
| `--red` | #D2131B | **a logóból** – elsődleges kiemelőszín, CTA |
| `--blue` | #0A5EA8 | **a logóból** – másodlagos kiemelés, ikonok |

## Térközök, rács
8 px alap (8/16/24/32/48/72), szekciók `clamp(80px, 9vw, 136px)`, konténer 1320 px, oldalsó margó `clamp(20px, 4vw, 56px)`. Aszimmetrikus 7/5, 5/7, 4/8 oszloparányok; háromoszlopos kártyarács nincs.

## Szekciók
Fejléc (logó, 6 menüpont, EN/HU, Kapcsolat) · Hero (3 jelenet áttűnéssel) · 01 Bemutatkozás + „minősítés vs. üzem” diagram + 6 pillér · 02 Terepi teljesítmény + interaktív keresztmetszet (sima / érdes belső felület) · 03 Nyolc szolgáltatás, ragadós tartalomjegyzékkel · 04 Haladó számítások (C-01…S-04) + MBR-vázlat · 05 Végszerelvények (epoxigyantás / préselt rajz) · 06 Alkalmazási területek: fotómozaik + 10 terület · 07 Vizsgálat és minősítés: folyamatábra + vizsgálati mátrix · 08 Minőségirányítás · 09 Kapcsolat + demó űrlap · Lábléc (képforrások, „Website by DAEKON” → daekon.hu).

## Mozgás (Motion 11.18.2, `js/vendor/`)
| Elem | Hatás | Indító | Csökkentett mozgásnál |
|---|---|---|---|
| Hero háttér | 1,8 s áttűnés + 9 s lassú „Ken Burns”, 7,5 s-onként; rejtett lapon szünetel | betöltés után, tétlen időben | nincs automatikus váltás |
| Hero szöveg | 14 px emelkedés + áttűnés, 0,09 s lépcsőzés | betöltés | statikus |
| `.reveal` blokkok | 18 px emelkedés, 0,75 s | görgetés (inView) | statikus |
| Hézag-diagram nyilai | scaleX 0→1, lépcsőzve | inView | statikus |
| Keresztmetszet A/B/C jelölői | felbukkanás | inView | statikus |
| Folyamatábra | balról, lépcsőzve | inView | statikus |
Görgetés-eltérítés és blokkoló betöltőképernyő nincs. A Motion nélkül is minden tartalom látszik (3 s-os biztonsági időzítő).

## Kétnyelvűség
Az angol szöveg az `index.html`-ben van (elsődleges nyelv), a magyar a `js/i18n-hu.js` fájlban. A nyelvváltás kezeli a szövegeket, a HTML-részleteket, az `alt`/`aria-label` attribútumokat, a title/description/OG metaadatokat és a `lang` attribútumot. A választást a `?lang=hu` paraméter és a localStorage őrzi meg.
**Élesítéshez:** külön `/en/` és `/hu/` URL, előre renderelt HTML, `hreflang` (a kommentben előkészítve).

## Képek – FONTOS
A prezentációban **nincs fotó**, csak a logó, ezért az ügyfél kérésére iparági illusztrációs fotók kerültek az oldalra. Ezek a **Wikimedia Commonsról, szabad licenccel** jönnek, a Commons szervereiről töltődnek be közvetlenül (hotlink), mert a fejlesztői környezetből nem lehetett őket letölteni. Hiba esetén a kép eltűnik, és a sötét háttér marad.

| Kép | Szerző | Licenc | Helye |
|---|---|---|---|
| [Oil platform P-51 (Brazil)](https://commons.wikimedia.org/wiki/File:Oil_platform_P-51_(Brazil).jpg) | Divulgação Petrobras / Agência Brasil | CC BY 3.0 BR | hero 1, mozaik |
| [Pumpjacks.JPG](https://commons.wikimedia.org/wiki/File:Pumpjacks.JPG) | Arne Hückelheim | CC BY-SA 3.0 | hero 2, mozaik |
| [FPSO OSX-1](https://commons.wikimedia.org/wiki/File:FPSO_OSX-1.jpg) | a Commons-oldal szerint – **ellenőrizendő** | CC BY-SA (pontos verzió **ellenőrizendő**) | hero 3, mozaik |
| [Rig wind river](https://commons.wikimedia.org/wiki/File:Rig_wind_river.jpg) | U.S. Bureau of Land Management | Közkincs | mozaik |
| [FPSO Sevan Voyageur](https://commons.wikimedia.org/wiki/File:FPSO_Sevan_Voyageur.jpg) | Prillen | CC BY-SA 3.0 (vagy GFDL) | mozaik |

**Élesítés előtt:** a képeket le kell tölteni, AVIF/WebP formátumba konvertálni (960/1280/1920 px), helyben tárolni, és ellenőrizni rajtuk a licencet. Jobb megoldás az ügyfél saját fotója vagy megvásárolt licencű kép. A képek nem UZIEL-projekteket mutatnak, ezt az oldal jelzi is.
A műszaki rajzok (keresztmetszet, végszerelvények, MBR) saját, szemléltető SVG-k, és nem konkrét terméket ábrázolnak.

## Komponensek
`.btn` (red/ghost/line) · `.sec-label` · `.sec-head-split` · `.dash-list` / `.tick-list` · `.gap-diagram` · `.pillars` · `.xsec` (fülek + SVG + mobil jelmagyarázat) · `.svc` + `.svc-index` (ragadós menü, aktív szakasz kiemelése) · `.spec` (kódolt adatlap) · `.term-fig` · `.mosaic` / `.tile` · `.app-table` · `.flow` · `.test-matrix` · `.quality` · `.rfq` (demó űrlap).
Mindegyik sima HTML, CSS és JS. GSAP, Three.js/WebGL, React Bits vagy HorizonX **nincs** benne, és nem is szükséges. Opcionális továbbfejlesztés: WebGL-es, forgatható 3D tömlőmetszet (Three.js) – ez nincs megvalósítva.

## Teszt (2026.12.02., Playwright + Chrome, helyi szerver)
320 / 360 / 390 / 430 / 768 / 1024 / 1440 / 1920 px: nincs vízszintes görgetés, nincs konzolhiba, nincs 10,5 px alatti szöveg. A mobil menü nyílik, zárul, és navigál. A nyelvváltó minden kulcsot lefed. Az űrlap validál, és csak demó üzenetet ad.
A tesztkörnyezet nem érte el a Wikimedia szervereit, ezért a fotókat helyettesítő képekkel teszteltem. **Lighthouse-mérés nem készült**, mert a Lighthouse nem futtatható ebben a környezetben.

## Ügyféllel egyeztetendő
1. **„EN 1756”** szerepel a prezentációban a bunkerolótömlőknél. A bunkerolótömlőkre jellemzően az **EN 1765** vonatkozik, az EN 1756 egy másik szabvány. Elírás lehet. **V4.3-tól az oldalon nincs szabványszám** (lásd CLIENT-QUESTIONS.md 1. kérdés).
2. Dávid József magyar beosztása: „mérnök tanácsadó (Engineering Consultant)” – megfelelő-e?
3. Saját vagy engedélyezett fotók (projektek, labor, tömlőbontás) – ezek sokkal erősebbek lennének az illusztrációs képeknél.
4. Logó vektoros (SVG/AI) változata – most a prezentációba ágyazott JPG-ből kivágott PNG/WebP szerepel.
5. Végleges domain, impresszum- és adatkezelési adatok (cégjegyzékszám, adószám) – ezek nincsenek meg.
6. Kell-e mindkét nyelv az élesített oldalon? (A kétnyelvűség egyelőre csak javaslat.)
7. Tanúsítványok: az oldal kifejezetten jelzi, hogy az API/ISO hivatkozások nem az UZIEL saját tanúsítványai. Ha van saját tanúsítvány, azt igazolással lehet feltüntetni.

## V1.1 – kompaktabb oldal (2026.12.02.)
Kérésre rövidítve: asztali nézetben kb. 15 400 → 8 500 px, mobilon kb. 22 200 → 14 500 px. Kikerült a 6 pilléres blokk, a „Kiemelt vizsgálati területek” lista, a végszerelvény-rajzok szekció (a tartalma a 08-as szolgáltatásban szerepel) és az MBR-vázlat. A 8 szolgáltatás kétoszlopos rácsba került, a részletek lenyithatók („Scope / Részletek”). A fotómozaik 3 képre szűkült (P-51, OSX-1, himbás kutak), a vizsgálati programok összevonásra kerültek a mátrixszal, a szekcióközök csökkentek.

## V2 – teljes újratervezés: „Editorial Engineering” (2026.12.03.)
Visszajelzés: „túl AI, nem elég prémium, a képek sem jók”. A V1 mentése: `v1/`.
- **Kikerült minden „AI-jel”:** mono betűs nagybetűs címkék, rácsos háttér, kódszámozás (C-01, T-01, A-01), kötőjeles listák, gradiens sávok, kártyák.
- **Új arculati alap:** fehér fejléc, ahol a logó az eredeti fehér hátterén áll; sok fehér tér; navy, és csak pontszerűen a logó pirosa.
- **Tipográfia:** Hanken Grotesk (helyben, `fonts/hanken-var.woff`), 450–600-as vastagság, mérsékelt méretek (H1 legfeljebb 48 px, H2 legfeljebb 32 px). Az Archivo és a Plex Mono kimaradt.
- **Hero:** a fotó sokkal kevésbé van letakarva (csak alul és balra sötétedik), alul üveges sávval: szabványsor és jelenetválasztó haladásjelző csíkkal. A fotó forrása a jobb felső sarokban.
- **Szekciók:**
  - bevezető állítás és 3 tény (fókusz, terület, székhely)
  - osztott blokk: fotó + „minősítés kontra üzem” táblázat
  - 8 szolgáltatás lenyitható listában (Motion-animációval)
  - sötét „szerkezet” blokk: keresztmetszet, A/B/C jelölés és a számítási kör
  - alkalmazások: 2 nagy fotó + 8 terület négyoszlopos rácsban
  - vizsgálat: folyamatvonal, programok, anyagvizsgálatok, minőségirányítás
  - kapcsolat: kétpaneles kártya
- **Képek:** ugyanazok a szabad licencű Commons-fotók (P-51, himbás kutak, OSX-1, BLM fúrótorony). A Sevan Voyageur kikerült. A fotók minőségét a fejlesztői környezetből nem lehetett közvetlenül megnézni (a Wikimedia nem érhető el innen), ezért a végső képválasztást böngészőben kell jóváhagyni. Ügyfélfotó vagy licencelt kép javasolt.

## V2.2 – fotók helyett saját műszaki illusztrációk (2026.12.03.)
Visszajelzés: a Commons-fotók véletlenszerűek és amatőrök, egy prémium ipari céghez nem illenek. **Mind a 4 fotó kikerült**, a Wikimediára mutató hivatkozások is.
- Saját, erre az oldalra rajzolt SVG vonalas illusztrációk (`index.html` elején, `<symbol>`): `sc-offshore` (félig merülő platform flexibilis riserrel), `sc-fpso` (FPSO lefejtőtömlővel és tankerrel), `sc-onshore` (szárazföldi fúrótorony rotary tömlővel és himbás kúttal). A tömlő mindenhol piros.
- A heróban a három jelenet áttűnéssel vált, a tömlő „kirajzolódik” (stroke-animáció, csökkentett mozgásnál kikapcsol).
- A „minősítés kontra üzem” blokkban fotó helyett műszaki rajz van: hajlított tömlő MBR-rel, belső nyomással, nyomáslüktetéssel és hőmérséklettel.
- Az alkalmazásoknál a három illusztráció hármas sorban szerepel.
- Ha az ügyfél küld saját fotót, a hero és a hármas sor képhelyei egyszerűen cserélhetők.

## V3 – összeszedett szerkezet (2026.12.04.)
- **Egységes svájci rács minden szekcióban:** bal oldalt keskeny oszlop (sorszám 01–06 és címke, görgetéskor helyben marad), jobb oldalt egyetlen fő tartalomoszlop. Minden cím, bevezető, lista és ábra ugyanahhoz a bal élhez igazodik.
- **Hat szekció, kiszámítható ritmussal:** Bemutatkozás (fehér) · Szolgáltatások (világosszürke) · Terepi viselkedés és számítások (sötét) · Alkalmazások (fehér) · Vizsgálat és minősítés (világosszürke) · Kapcsolat (sötét).
- **Összevonások:**
  - A „minősítés kontra üzem” blokk a Bemutatkozás része lett, az ügyfél által javasolt címmel („Bridging the Gap…”).
  - A keresztmetszet teljes szélességben jelenik meg, alatta az A/B/C megfigyelések három oszlopban.
  - Az alkalmazási területek kétoszlopos sorlistába kerültek (a 4+3-as egyenetlen rács helyett).
  - A vizsgálati rész három egyforma listát kapott (programok, anyagvizsgálatok, minőségirányítás), a fehér doboz megszűnt.
  - A kapcsolatfelvétel teljes sötét szekció lett névjeggyel és űrlappal.

## V4 – valódi, licencelt iparági fotók (2026.12.04.)
- **Hero:** négy fotó lassú, filmszerű áttűnéssel (2,4 s áttűnés, 12 s lassú zoom, 7 s-onként váltás): tengeri platform, szárazföldi fúrótorony éjszaka, himbás kutak naplementében, FPSO szürkületben. Sötétkék színátmenet alulról és balról az olvashatóságért. A jelenetválasztó négy elemű, haladásjelző csíkkal. A forrásmegjelölés jobb felül, és az aktív képpel együtt vált.
- **Alkalmazások:** négy fotós kártya (tengeri platform, FPSO, szárazföldi fúrótorony, tengeri tömlőrendszer) forrásmegjelöléssel. A sarokban kis navy alapon a korábbi saját vonalas műszaki rajz.
- **Megmaradt:** tömlő-keresztmetszet (sima és érdes belső felület), MBR/nyomáslüktetés rajz, A/B/C jelölés, számítások, a lenyitható szolgáltatáslista, kétnyelvűség, a demó űrlap és a noindex.
- **Képek:** helyben tárolva, `img/photo/`, AVIF + WebP, 768/1280/1920 px (az alkalmazásoknál 768/1280), összesen kb. 2,1 MB minden méretre és formátumra együtt. A hero első képe elsőbbségi betöltésű (preload + fetchpriority), a többi a betöltés után, tétlen időben töltődik.
- **Licencek:** lásd `IMAGE-LICENSES.md`.
- **Teszt:** 320/360/390/430/768/1024/1440/1920 px, EN és HU – minden kép betöltődik (9/9), nincs vízszintes túlcsordulás, nincs konzolhiba és 4xx/5xx kérés. A noindex megvan, a menü, a jelenetváltás, a nyelvváltó, a lenyitható lista, a metszet-fülek és a demó űrlap működik (0 POST kérés). Képernyőképek: `_qa/`.

## V4.1 – hívás és ajánlatkérés gombok (2026.12.04.)
- **Fejléc (1181 px felett):** „Call / Hívás” gomb telefonikonnal (`tel:+36303997873`, 1500 px felett a teljes számmal) és „Request a Quote / Ajánlatkérés” gomb, amely a demó űrlapra visz.
- **Mobil és tablet (1180 px alatt):** alul rögzített sáv a két gombbal. Nem takar ki tartalmat (a body alsó margót kap), a menü nyitásakor és az űrlap láthatóságakor eltűnik. A mobilmenü alján is ott van a két gomb.
- A hero két gombja („Explore Our Expertise”, „Discuss Your Project”) az ügyfél kérése szerint változatlan.

## V4.2 – prémium finomítás (2026.12.04.)
- **Teljes szélességű, filmszerű fotósáv** a Bemutatkozás és a Szolgáltatások között („Fókuszunk / Our focus”): a SeaRose FPSO fotó sötétkék színátmenettel, lassú, görgetésre mozgó (parallax) képpel (Motion `scroll`, csökkentett mozgásnál kikapcsol). Az üzenet a PDF 5. és 16. diájára épül.
- **Kapcsolat:** halvány (22%-os), sötétkékkel letakart offshore fotóháttér.
