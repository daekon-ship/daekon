# V10 (2026.12.12.) – az A (Iránytű) logó a végleges
- DAEKON döntése: az A · Iránytű logó (Spectral felirat) a végleges. A logo.html már csak ezt mutatja: a tetején a fekvő, álló és embléma változat sötétkék háttéren, letöltések (PNG kék/fehér, SVG sötét/világos: `arculat/a-iranytu/png/`, `arculat/a-iranytu/*.svg`), alkalmazási minta, változatok, színek.
- A B (Kiút) fájljai megmaradtak (`arculat/b-kiut/`, archív generátorok), de nyilvánosan nem szerepelnek.
- A weboldal fejléce, lábléce, faviconja, portré-helyőrzője és og-képe az A logót használja.

---
# V9 (2026.12.12.) – betűpárosítás az ügyfél választása szerint (2. „Elegáns”)
- Weboldal: címek **Spectral** (Regular/Medium), szöveg **IBM Plex Sans** (Regular/SemiBold) – helyben, OFL. Plus Jakarta Sans, Manrope, Lora-dőlt kivezetve.
- Logó: „G-FACTOR” Spectral Medium, nagybetűs, ritkított (0,10 em); „KÖNYVELÉS · GÖDÖLLŐ” IBM Plex Sans SemiBold. Álló változatokban kisebb felirat (a jel domináljon). Minden A/B változat, favicon, og.jpg újragenerálva.
- QA: 68 oldal–méret kombináció, 0 hiba.

---
# V8 (2026.12.12.) – új logófelirat
- A „G-Factor” felirat Lora helyett **Plus Jakarta Sans 700, nagybetűs, ritkított: „G-FACTOR”** (6 betűtípus-próba közül: `_forras/felirat_probak.py`). A „KÖNYVELÉS · GÖDÖLLŐ” sor is Plus Jakarta Sans 600. Minden A és B változat (fekvő, álló) újragenerálva; a weboldal és az og.jpg frissítve.

---
# V7 (2026.12.12. délután) – ügyfél-visszajelzés: „túl csicsás”, kompaktabb mobil
- Betű: Lora + Manrope helyett egyetlen, letisztult **Plus Jakarta Sans** (OFL, `fonts/plusjakarta-var.woff`, magyar ékezetekkel). A logó betűi (Lora/Bodoni körvonalként) változatlanok.
- Dőlt, arany sorok normál stílusra; gyémánt felsorolójelek pontra; a könyvelőváltás vízjel-iránytűje és a lábléc dísze kivéve; a nyitókép eltolt arany kerete kivéve (kicsúszott hatású volt).
- Fejléc teljesen átlátszatlan (görgetéskor nem dereng át alatta a tartalom).
- Kompakt mobil (< 768 px): kisebb betűméretek, szekciótávolság 56 px, kisebb fejléc (64 px), kisebb gombok/ikonok/portré. 390 px-en az oldal 8752 → 7343 px.
- Javítva: az asztali nyitókép alján lévő 10 px-es fekete csík (kivágási hiba az AVIF/WebP újrakódolásnál).
- QA: 68 oldal–méret kombináció, 0 hiba.

---
# G-Factor – látványterv V6 · átadás

## V6 (2026.12.12.) – „V4.0 Final Premium Polish” brief szerint
**Visszaállítási pont:** commit `f2eab3f` (V5). Hiányzó adatok: `HIANYZO-ADATOK.md`.

- **Szöveg:** a brief 6 konkrét javítása + teljes lektorálás (4 oldal), következetes nagybetűs „Ön”. Aloldalakon a nagybetűs EGYEZTETENDŐ helyett visszafogott „pontosítás alatt” jelölés; a nem megerősített e-mail az impresszumban sem jelenik meg; az adatkezelési tervezet mezőlistája = az űrlap mezői (téma mezővel).
- **Nyitókép:** új változat (nyomtatott űrlap jellegű, kitöltetlen lap a színes sávok helyett) – azonos méretben összevetve, ez lett a jobb. Előző: `archiv/nyitokep-v1/` (képek + generátor). AVIF most kisebb a WebP-nél (20/15 KB).
- **Portré:** egyetlen fájl – `img/portre.webp` (4:5). Fix méretarány, object-fit: cover, fókusz a felső harmadon → nincs torzulás, nincs elrendezésugrás (próbacserével mérve: CLS 0,0001–0,0002 fekvő tesztképpel is). A név és a szerep HTML-felirat.
- **B logó v3:** valódi Lora G betűforma, a vízszintes szárat az arany út váltja fel (a szár vastagságával indul, kifelé-felfelé szélesedik). 4 konstrukciós próba (`_forras/b_probak.py`), 16–256 px-en vizsgálva. Előzmények: `archiv/b-kiut-v1/`, `archiv/b-kiut-v2/`.
- **logo.html:** alkalmazási minták mindkét logóval – névjegy elő-/hátoldal, profilkép, weboldalfejléc (adatok nélkül); összehasonlító táblázat mobilon egymás alá rendezve.
- **Űrlap:** blur-ellenőrzés csak az első küldési kísérlet után (a hibaüzenet nem tolja el a gombot kattintás közben – valódi hiba volt), javításkor azonnal eltűnő hibák, általános CTA csak az automatikus témát törli, kettős gombnyomás-védelem, „Sikeres próba – ez csak bemutató” üzenet.
- **Akadálymentesség:** érintési célok ≥24 px (szolgáltatáslinkek, jelölőnégyzet), fekvő telefonon a fő gomb az első képernyőn.
- **QA:** 17 méret × 4 oldal = 68 kombináció (0 konzolhiba, 0 hibás HTTP-válasz, 0 túlcsordulás, 0 törött kép), 68 képernyőkép kontaktlapon átnézve + speciális esetek (menü, billentyűzet, 200% zoom, fekvő). Csak Chromium (Firefox/WebKit nincs telepítve). Lighthouse nincs; saját mérés mediánja: mobil LCP 1,18 s, asztali 1,38 s, CLS 0,0002.

---
# V5 (előzmény)

## V5 (2026.12.12.) – „V3.0 prémium véglegesítés” brief szerint
**Visszaállítási pont:** commit `7b72d99` (V4).

### Nyitókép
- **Fotó nem készült és nem került be.** Képgeneráló eszköz nem állt rendelkezésre, a munkakörnyezetből külső fotó nem tölthető le, és a DAEKON-szabály szerint stockfotó nem kerülhet az oldalra. Átmeneti megoldás: **fotóhatású, renderelt csendélet** (tölgy asztal, sötétkék bőrmappa arany sarkokkal, üres, adatmentes iratok, arany részletes toll, sárgaréz iránytű, oldalfény, meleg árnyék, mélységélesség, filmszemcse). Generátor: `_forras/nyitokep.py`. Kimenet: `img/nyitokep-asztali.{avif,webp}` (880×1100, 4:5) és `img/nyitokep-mobil.{avif,webp}` (960×720, 4:3), 24–38 KB.
- **Csere saját fotóra:** ugyanezekre a fájlnevekre, ugyanebben az arányban; az `alt` szöveget igazítani kell.

### Nyitóképernyő
Új bevezető (a brief javaslata), a három szolgáltatás külön sorban, egy fő gomb + szöveges „Könyvelőt váltanék →” link, telefonszám ikonnal, a bizalmi elemek egy tömör sorban. A „20 év” a nyitóképen egyszer szerepel. Kis kijelzőn (≤359 px vagy ≤640 px magas mobil) a gombok a szolgáltatássor elé kerülnek, hogy az első képernyőn legyenek; alacsony laptopon a kép a képernyőmagassághoz igazodik.

### Motívumrendszer (iránytű)
Könyvelőváltás-szekció háttere (halvány iránytű-rajz), arany vonallal összekötött 01–03 lépések, iránytű-ihletésű szolgáltatásikonok (körbe foglalt vonalrajz), iránytűs portréhely a bemutatkozásnál, lábléci iránytű-dísz.

### Szöveg
A `<main>` szövege 885 → 692 szó (−22%). Ismétlések kivéve (pl. „Vendéglátás – vendéglátóipari cég”: ágazati címkék + egy felsoroló mondat), az „előnyök” blokk megszűnt (a nyitókép és a bemutatkozás már elmondja), a GYIK 6 kérdés.

### Mobil hívósáv
`< 768 px`: a nyitókép után alul megjelenik a „Hívás” + „Üzenet küldése” sáv; a kapcsolat szekciónál, a láblécnél és nyitott menünél rejtve van, így semmit nem takar le tartósan.

### Logók
- A · Iránytű: változatlan geometria, ellenőrizve (G optikai közép 560 px-en ±2 px).
- B · Kiút v2: a G gyűrűjének végén vízszintes szár, amely perspektivikus, ívelt arany útként kifelé szélesedik; negatív terű felezővonal. Eredeti B archiválva: `belso/latvanytervek/g-factor/archiv/b-kiut-v1/` (SVG-k + generátor).
- `logo.html`: a tetején a két fekvő logó egymás mellett, azonos méretben, világos és sötét háttéren; utána a részletek. „irodatábla” javítva, technikai magyarázatok rövidítve.

### QA (helyi Playwright + Chrome)
Nézetek: 320×568, 360×800, 375×812, 390×844, 412×915, 412×891 (S26 Ultra-közeli feltételezés), 430×932, 768×1024, 1024×768, 1366×768, 1440×900, 1920×1080 – mindenhol 0 konzolhiba, 0 px túlcsordulás, menü/GYIK/űrlap/előválasztás/telefonlinkek rendben, a fő gomb az első képernyőn. Kontraszt 0 hiba, JS nélkül és reduced-motion mellett olvasható, HTML-szerkezet 0 hiba. Teljesítmény (lassított): mobil LCP 1,23 s, CLS 0,0002; asztali LCP 1,45 s, CLS 0,0001. **Lighthouse nem futott** (nincs telepítve, hálózat nélkül nem telepíthető). Előtte–utána: `qa/v5-elotte-utana-*.jpg`.

---
# V4 (előzmény)

## V4 (2026.12.12.) – „Prémium látványterv V2.0” brief szerint
**Visszaállítási pont:** commit `3727c9c` (V3; helyi git-címke: `g-factor-v3-visszaallitas` – a címke feltöltését a tároló nem engedte, a commit maga a visszaállítási pont).

### Szerkezet (index.html)
1. Nyitókép – egyedi, rajzolt íróasztal-csendélet (SVG: iratköteg, töltőtoll, sárgaréz iránytű, jegyzetfüzet), Motion-animációval; a „I. TÁBLA” felirat és a fejlesztői képaláírás törölve.
2. Könyvelőváltás (`#konyvelovaltas`, sötétkék) – szezonális kapcsoló: `js/config.js` → `switchSeason: 'evvaltas' | 'altalanos'` (csak a címke és a cím vált).
3–4. Szolgáltatások (3 egyedi vonalikon) + „Kiknek segítek?” (összevonva).
5. Bemutatkozás – portréhely monogramos emblémával; ágazatok 6 csoportban.
6–7. Az együttműködés – előnyök + menet (összevonva).
8. GYIK (7 kérdés). 9. Kapcsolat + bemutató űrlap. 10. Lábléc.

### Portré cseréje (amint megérkezik Gaál Éva saját fotója)
`index.html` → `<figure class="portrait">`: a `.portrait__frame` tartalma helyett `<img src="img/gaal-eva.webp" width="760" height="950" alt="Gaál Éva, a G-Factor könyvelője">` (4:5 arány, WebP, ~120 KB). A nyitókép SVG-je (`.hero__media`) szintén cserélhető saját irodai fotóra.
**Idegen személy fotója nem kerülhet az oldalra Gaál Évaként.** Stock fotó nem került be (DAEKON-szabály: csak az ügyfél saját képei); a brief által megengedett „részletgazdagabb egyedi illusztráció” készült.

### Űrlap (bemutató mód, nem küld, nem tárol)
- Két külön mező: *Vállalkozási forma* (egyéni vállalkozó, kft., bt., egyéb, vállalkozásindítás előtt) és *Miben segíthetek?* (könyvelés, könyvelőváltás, bérszámfejtés, adótanácsadás, vállalkozásindítás, elmaradt könyvelés rendezése, egyéb).
- `data-tema` attribútumú gombok előválasztják a témát (nyitókép „Könyvelőt váltanék”, könyvelőváltás-szekció, szolgáltatások „Érdeklődöm” linkjei).
- Telefonszám mindenhol: `+36 20 384 0027` / `tel:+36203840027` (7 hivatkozás).

### Ellenőrzésre vár (rejtve a főoldalon)
- E-mail (`gfactorkft@gmail.com`) – melyik cím legyen nyilvános? (`config.js` → `approved: true` után jelenik meg).
- Székhely (2100 Gödöllő, Ligeti Juliska u. 19.) – van-e ügyfélfogadás? A JSON-LD-ből is kivéve.
- Saját portré és esetleg irodai fotó.
- Impresszum: képviselő, tárhely (az aloldalon „Egyeztetendő” jelöléssel).
- Logó: A (Iránytű) vagy B (Kiút) – az ügyfél döntése.

### Logók (`arculat/a-iranytu/`, `arculat/b-kiut/`)
Mindkettőhöz: `fekvo-`, `allo-`, `jel-` × `vilagos | sotet | egyszinu-sotetkek | egyszinu-feher` + `favicon.svg`, `ikon-negyzet.svg`. Valódi vektoros SVG, betűk körvonalazva. Generátor: `_forras/logos_v4.py`. A régi útvonalak (`arculat/logo-fekvo-*.svg` stb.) az A változatot tartalmazzák, az oldal ezeket használja.
- **A · Iránytű** (finomítva): vastagabb kis ágak és érmekeret a kis méretű olvashatóságért; fejléc 56/60/66/70 px.
- **B · Kiút** (új): kontrasztos geometrikus G, a vízszintes szára kifelé szélesedő arany út, negatív terű felezővonallal.

### QA (2026.12.12., Playwright + Chrome, helyi szerver)
- 320, 360, 375, 390, 412, 430, 768, 1024, 1280, 1440, 1920 px: 0 konzolhiba, 0 px vízszintes túlcsordulás; mobilmenü (nyitás, fókusz, Esc), navigáció, aktív menüpont, GYIK, űrlap (6 hibaüzenet üresen, hibás telefonszám blokkol, helyes kitöltés → bemutató-visszaigazolás), téma-előválasztás (nyitókép, könyvelőváltás, szolgáltatás), telefonlinkek egyeznek, képek betöltődnek.
- Kontraszt: 0 hiba (390, 1440, menü); billentyűzet: minden fókuszpont látható keretet kap; reduced-motion és JS nélkül olvasható; aloldalak HTTP 200.
- HTML-szerkezet (saját ellenőrző: címkepárosítás, duplikált id, aria-hivatkozások, label-for): 0 hiba mind a 4 oldalon. (W3C-validátor nem volt elérhető – nincs hálózat.)
- Teljesítmény (helyi, lassított): mobil LCP 1,11 s, CLS 0,0002; asztali LCP 1,14 s; 14 kérés, 330 KB.
- Valódi eszközön és képernyőolvasóval nem tesztelve.

---
# V3 (előzmény)

## V3 (2026.12.12.) – végleges logó, küldhető állapot
- **Logó:** a 7. kör 04-es „Fekvő logó” változata lett kiválasztva (DAEKON döntése, 2026.12.12.). Iránytű/szélrózsa, közepén Bodoni G aranykeretes érmében; egy hosszabb arany ág kifelé-felfelé mutat (kivezető út); mellette „G-Factor” (Lora 600), arany vonal, „KÖNYVELÉS · GÖDÖLLŐ” (Manrope 600, a név szélességére zárva).
- **Fájlok (`public/latvanytervek/g-factor/arculat/`):** `logo-fekvo-vilagos|sotet.svg` (fő logó, fejléc/lábléc), `logo-allo-vilagos|sotet.svg`, `g-jel-vilagos|sotet.svg` (jel önmagában), `ikon.svg` (lekerekített, egyszerűsített ikon), `ikon-negyzet.svg`, `favicon.svg`; `img/favicon.svg`, `img/favicon-32.png`, `img/apple-touch-icon.png`, `img/og.jpg` újragenerálva.
- **Generátor:** `belso/latvanytervek/g-factor/_forras/logos_vegleges.py` (épít: premium.py, premium2.py, premium5.py, glyphs.py).
- Kivezetve: a korábbi „Út-G” jel, a `logo-mobil-*` és az `arculat/valtozatok/` (10 régi változat) – git-előzményben megvannak. A fejléc minden szélességen a fekvő logót mutatja (46 / 52 / 56 px magas).
- `logo.html` átírva: a végleges logó története, fekvő, álló, jel, ikon, színek, betűk, minimális méret.
- A logó továbbra is **arculati javaslat**, amíg az ügyfél jóvá nem hagyja (demó-sáv és lábléc jelzi).

---
# V2 (előzmény)

## V2 (2026.12.09.) – az ügyfél e-mailje alapján
Gaál Éva 2026.12.09-i e-mailje (DAEKON-nak) megerősítette:
- **Szolgáltatások:** könyvelés, bérszámfejtés, adótanácsadás.
- **Célcsoport:** egyéni vállalkozók (átalányadózók, KATA-s adózók, vállalkozói SZJA szerint adózók), kisvállalkozások (kft., bt.), induló vállalkozók, cégügyek rendbetétele, **könyvelőváltás** (évváltás miatt kapjon nagyobb hangsúlyt).
- **Tapasztalat:** több mint 20 év a szakmában; **felelősségbiztosítással** rendelkezik.
- **Eddigi ügyfélkör (ágazatok):** vendéglátóipari cég, tervezők, építőipari cég, kárszakértő cég, biztosítási ügynökök, grafikai tervező, szolgáltatók (műkörmös, pszichológus, kőműves, virágos).
- **Terület:** elsősorban Gödöllő és környéke; online országos vállalás is.
- **Arculat:** sötétkék + pezsgőarany + fehér; ne legyen túlzsúfolt, egyszerű, karakteres; szeretne kitűnni a gödöllői irodák közül.
- **Logó:** nincs; lehet a G betűből – „a kivezető utat, a megoldás felé vezető utat szimbolizálja”; más javaslatot is szívesen fogad.
- **Fénykép:** szerinte jó, ha van fénykép az oldalon → saját fotót kérni kell (a portréhely 2026.12.09-én DAEKON kérésére kikerült; fotó érkezése után visszatehető).
- **Telefon:** +36 20 384 0027 – megerősítve.

V2 változások: zöld → sötétkék paletta (#132A45 / #0E1F35 / #1E3A5F, arany #C2A578, szövegarany #7A5F34, fehér); „kivezető út” G-jel (fő logó; 2026.12.09. délután harmadszor átrajzolva: **Út-G** – maga a G egy út arany szaggatott felezővonallal, a G nyílásánál kifut a képből; a vonalas G „gyenge”, a Bodoni G + arany szár „nem hasonlít az ügyfél kérésére” volt) és 10 változat (`arculat/valtozatok/`); Szolgáltatások szekció 3 igazolt szolgáltatással + „Kiknek dolgozom” + kiemelt „Könyvelőt váltana az új évtől?” blokk; Bemutatkozás: 20+ év, felelősségbiztosítás, terület, ágazatlista; GYIK online-válasz megerősítve; telefon statikusan; SEO title/description/JSON-LD bővítve (telefon, areaServed).
Megjegyzés: „adótanácsadás” szolgáltatásként szerepel (az ügyfél szavai); „adótanácsadó” címet az oldal nem állít – ha szakképesítés/nyilvántartás van, megerősítés után feltüntethető.

---
# V1 (előzmény)

- **Előnézet:** https://daekon-ship.github.io/daekon/latvanytervek/g-factor/
- **Logókoncepciók:** https://daekon-ship.github.io/daekon/latvanytervek/g-factor/logo.html
- **Forrás:** `public/latvanytervek/g-factor/` (build nélküli statikus oldal) · belső anyagok: `belso/latvanytervek/g-factor/`
- **Állapot:** látványterv, `noindex, nofollow`, bemutató üzemmód. Éles domainre semmi nincs telepítve.

## Igazolt adatok (forrás: megbízás, 2026.12.08-i ügyfél-e-mail, nyilvános cégadatok)
Márkanév G-Factor · G-Factor Kereskedelmi és Szolgáltató Kft. · kapcsolattartó Gaál Éva Nikoletta · alapítás 2020.02.20. · székhely 2100 Gödöllő, Ligeti Juliska utca 19. · adószám 27341410-2-13 · cégjegyzékszám 13-09-204371 · tevékenység: **könyvelés**, személyesen végzi.
A cégadatbázisban szereplő mérnöki tevékenység szándékosan nem jelenik meg.

## Koncepció: „Főkönyv”
Szerkesztett, magazinszerű oldal. Vezérmotívumok: főkönyvi hajszálvonalak, római számozott elvek, a könyvelői **kettős összegzővonal** (a szólogóban és a nyitóképen is).
Nyitókép: saját SVG-csendélet (nem fotó, nem AI-kép) – betöltéskor a szétcsúszott iratlapok rendezett köteggé igazodnak = „Rendezett pénzügyek”.

### Szekciók
1. Bemutató sáv (csak demó módban) · 2. Fejléc (logó, 5 menüpont, kiemelt CTA; mobilon teljes képernyős, fókuszcsapdás menü, Esc-re zár) · 3. Nyitó (H1 „Könyvelés Gödöllőn / Rendezett pénzügyek. Nyugodtabb vállalkozás.”, 2 CTA, 2 tény) · 4. Ahogyan dolgozom (4 elv – szándékként, nem garanciaként) · 5. Szolgáltatások (Könyvelés kiemelve; 6 további kategória konfigurálható, jóváhagyásig „Jóváhagyásra vár”) · 6. Bemutatkozás (Gaál Éva középpontban, kitalált szakmai múlt nélkül; a 2020 csak cégbejegyzés; 2026.12.09.: a portréhely a DAEKON kérésére kivéve – az oldal fotó nélkül teljes) · 7. Együttműködés menete (3 lépés) · 8. GYIK (5 kérdés, akadálymentes harmonika) · 9. Kapcsolat (cégadatok, jelölt elérhetőségek, demó ajánlatkérő) · 10. Lábléc (cégadatok, impresszum, adatkezelés, logók).
Aloldalak: `impresszum.html`, `adatkezeles.html` (tervezetek, jelölt hiányokkal), `logo.html`.

## Arculat
| Token | Érték |
|---|---|
| Mély erdőzöld | #142D29 (fő) · mélyebb: #0F2420 (lábléc, sáv) |
| Másodlagos zöld | #244B40 |
| Pezsgőarany | #C2A578 (sötéten) · szövegként világoson: #7A5F34 (5,5:1) |
| Törtfehér / papír | #F7F5EF / #EFEBE1 · kártya #FCFBF8 |
| Szöveg | #26332F (12:1) · halvány #56665F |
| Címsor | Lora 500–600 (+ dőlt), mérsékelt méret: H1 max. 2,9rem, H2 max. 2,15rem. (2026.12.09.: a Cormorant Garamond túl vékony volt mobilon – az ügyfél/DAEKON elutasította, lecserélve; a logók is Lorával újrarajzolva.) |
| Szöveg | Manrope 400–700, 16–17 px |
Betűk helyben (`fonts/`, SIL OFL 1.1, licencfájlokkal). Lekerekítés 2 px, nincs színátmenet, nincs üveghatás, nincs kártyarács-ismétlés.
Térköz: szekciók `clamp(72px, 9vw, 128px)`, tartalomszélesség 1200 px, margó `clamp(20px, 5vw, 48px)`.

## Logók (`public/latvanytervek/g-factor/arculat/`)
1. **GF monogram – javasolt, ezt használja az oldal.** 2026.12.09.: a G és F külön áll, köztük vékony arany választóvonal (az egybeolvadó változat elutasítva). Betűje Bodoni Moda 620 (OFL, csak körvonalként a logóban; a Lora-s G/F „fura” volt). Forrásfont: `_forras/fonts/`. `1-monogram-vilagos/sotet.svg`, `1-monogram-fekvo-vilagos/sotet.svg` (fejléc/lábléc), `1-monogram-mobil-vilagos/sotet.svg`, `favicon.svg` (+ `img/favicon-32.png`, `img/apple-touch-icon.png`).
2. Tipográfiai szólogó: `2-szologo-vilagos/sotet.svg`.
3. Geometrikus embléma (főkönyvi sorokból G): `3-emblema-vilagos/sotet.svg`.
**10 logóváltozat** (2026.12.09.): `arculat/valtozatok/01–10-*-vilagos|sotet.svg` – körös és keret nélküli monogram, keretes monogram összegzővonallal, fekvő, álló, szólogó, szólogó kettős összegzővonallal, pecsét körbefutó felirattal, főkönyvi embléma, embléma + név; generátor: `_forras/logos10.py`. Mind vektoros körvonal (nem kell hozzá betűkészlet). Generátor: `belso/latvanytervek/g-factor/_forras/logos.py`. **Mindegyik arculati javaslat, nem jóváhagyott márkajelzés.**

## Mozgás (Motion 11.18.2, MIT, helyben)
| Mi | Kiváltó | Részlet |
|---|---|---|
| Iratlapok igazodása | betöltés, egyszer | 4 lap szórt helyzetből (±11°) a végállapotba, 0,12 s lépcsőzés, 1,1 s, `animateMini` (WAAPI) |
| Összegzővonal + pipa | betöltés, 1,25 s-tól | `stroke-dasharray` rajzolás |
| Toll | betöltés, 1,0 s | beúszik jobbról lentről |
| Szekcióelemek | görgetés (`inView`, 25%) | 18 px-es finom felúszás, egyszer |
A szöveg (LCP) nem animált. `prefers-reduced-motion`: semmi nem mozog. JS/Motion nélkül a végállapot látszik (2,5 s-os biztonsági háló). Nincs scrolljacking, nincs blokkoló betöltő.

## Konfiguráció – minden ügyféljóváhagyásra váró adat: `js/config.js`
- `demoMode: true` → a jelölések és a jóváhagyásra váró tételek látszanak (jelölve). `false` → csak az `approved: true` tételek jelennek meg (tesztelve).
- `contact.email / phone / seat` – mind `approved: false`; a székhely nem ügyfélfogadási iroda.
- `services[]` – 6 kategória, mind `approved: false`. Csak a könyvelés igazolt (HTML-ben).
- `online`, `faq.online` – online együttműködés csak megerősítés után.
- `about.intro` (saját bemutatkozó szöveg).

## Élesítési teendők
1. `demoMode: false`, jóváhagyott tételek `approved: true`.
2. `<meta name="robots">` + `googlebot` sor törlése, canonical + `og:url`, strukturált adat bővítése (`SEO.md`).
3. Valódi űrlapküldés (pl. PHP-mailer a tárhelyen) + a CSP `form-action` módosítása; adatkezelési tájékoztató véglegesítése jogi ellenőrzéssel.
4. Impresszum: képviselő, elérhetőség, tárhelyszolgáltató.
5. Fotó nincs az oldalon (a portréhely kivéve). Ha később mégis lesz saját fotó: AVIF + WebP + JPG.

## Mi NINCS benne (szándékosan)
Vélemények, csillagok, ügyfélszám, árak, tapasztalati évek, végzettség/minősítés (mérlegképes, adótanácsadó stb.), garanciák, ingyenes konzultáció, válaszidő-ígéret, országos szolgáltatás, „könyvelőiroda” megnevezés, idegen fotó. Követőkód, süti, külső betöltés (CSP: `connect-src 'none'`, `form-action 'none'`).
GSAP / Three.js / WebGL / React Bits / HorizonX nem kell és nincs benne.

## Ügyféltől még szükséges (V1 – a V2 e-mail után frissítve: lásd lent)
1. Pontos szolgáltatások (a 6 kategóriából melyik igaz), célcsoport (egyéni vállalkozók, kft.-k, bt.-k, induló vállalkozások?).
2. Szolgáltatási terület (Gödöllő és környéke? Pest vármegye?), online együttműködés lehetősége.
3. Van-e személyes ügyfélfogadás, és hol (a székhely nem tüntethető fel irodaként megerősítés nélkül).
4. Nyilvános e-mail és telefonszám megerősítése (+36 20 384 0027?), melyik e-mail legyen a weboldalon (gfactorkft@gmail.com vagy gaal.evi9@gmail.com).
5. (Fotó most nem szükséges – a portréhely kivéve.)
6. Saját bemutatkozó szöveg; szakmai háttér/végzettség/nyilvántartási adatok – csak ha szeretné feltüntetni.
7. Logó: a három koncepcióból melyik, vagy saját meglévő logó / színigény.
8. GYIK: mit válaszolna a könyvelőváltásra és az online munkára a saját gyakorlata szerint.
9. Impresszumhoz: a cég képviselője; tárhely/domain terve.

## Ismert korlátok
- A konkurens oldalakról nem készült képernyőkép (a munkakörnyezet hálózata nem érte el őket) – az elemzés a szöveges tartalmukon alapul (`KUTATAS.md`).
- A GitHub Pages nyilvános: valódi hozzáférés-korlátozás itt nem lehetséges, csak `noindex`. Védett bemutatóhoz külön, jelszavas hely kell (pl. a DAEKON VPS-en, elszigetelten).
- A teljesítményt helyben mértem (lassított CPU/hálózat), nem terepi (CrUX) adat.
- Raszteres kép most csak az OG-kép (JPG) és az ikonok.

## Ügyféltől még szükséges (V2 után)
1. Saját fotó (portré és/vagy munkakörnyezet) – az ügyfél szerint jó, ha van.
2. Melyik e-mail-cím legyen az oldalon (gfactorkft@gmail.com vagy más).
3. Van-e személyes ügyfélfogadás, és ha igen, hol (a székhely csak megerősítés után tüntethető fel irodaként).
4. Az adótanácsadáshoz kapcsolódó szakképesítés/nyilvántartás – csak ha szeretné feltüntetni.
5. Logóválasztás: „kivezető út” G-jel (javasolt) vagy a 10 változat valamelyike.
6. Impresszumhoz: a cég képviselője; tárhely/domain terve.
