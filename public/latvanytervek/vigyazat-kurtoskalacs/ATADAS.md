# Vigyázat Kürtöskalács – látványterv V6.0 · átadás

## V6.0 (2026-12-17) – az oldal teljes átdolgozása
Visszajelzés: gagyi szövegek, túl sok üresség; legyen sokkal vevőhívogatóbb és profibb.
- Új szerkezet: Hero (fotó + „Frissen a nyársról” matrica, erősebb cím és szöveg, 3 előny, következő piacnap) → futó ízszalag → Ízek (6 kártya: 5 saját fotó + fahéjas színes kártya) → Vegán kürtős (sötét sáv, krétatábla-fotó) → Rendezvényre (3 érv, büfékocsi-fotó, 2 CTA) → Időpontkérés (4 lépés + naptár + kitöltött jobb panel + tulajdonosi nézet) → Gyakori kérdések (5) → piros kapcsolat-sáv → lábléc.
- Szövegek újraírva, természetes hangon; tények csak a FB-oldalból, a krétatábláról és a kocsi feliratairól (kedd piac, 6 íz, vegán, kávé/tea/hideg ital). Árat, nyitvatartást, véleményt nem írtunk.
- Belső/meta szövegek levéve (Logótervek link, „bemutató” lábléc). A logó a fejlécben ideiglenes (3-fekvo), a választás után cserélendő.
- QA: 360/390/768/1024/1440 px, mozgással görgetve: 0 hiba, 0 túlcsordulás, 0 rejtett szöveg, 0 törött kép; foglalási folyamat asztalon és mobilon OK.

## V5.4 (2026-12-17) – „VIGYÁZAT!” végig nagybetűvel (kérés), 3 px betűköz, a cap-magasság max. 50 px, hogy az Á ékezete beférjen a szalagba.

## V5.3 (2026-12-17) – betűtípus-változatok
Visszajelzés: a 3E (csík nélküli) logó jó, a „Vigyázat!” betűje lehetne jobb. 12 változat ugyanarra a logóra, csak a címbetű más (`logo/betuk/`, SVG + PNG, generátor `_forras/betuk.py`): Bevan, Bagel Fat One, Alfa Slab One, Rye, Shrikhand, Rammetto One, Calistoga, Chango, Coustard Black, Rozha One, Lilita One, Yeseva One (mind SIL OFL).

## V5.2 (2026-12-16) – az ügyfél saját fotói a weboldalon
A felhasználó 7 fotót küldött. Bekerült: büfékocsi a krétatáblával (A kocsi szekció), krétatábla (Ízek), cukros + kakaós (egy fotóból kettévágva), kókuszos, diós (Ízek fotórács). Kimaradt: a pestós/sajtos belsejű kürtős fotó (a kínálatban nem szerepel – rákérdezni), és a 2. kókuszos (duplikátum). Fotók: `img/*-480/800/1200.(jpg|webp)`, EXIF-forgatás javítva.
Belső/meta szövegek („Krétatábla”, „Fotón is”, „tulajdonossal átnézzük”) levéve az oldalról.

## V5.1 (2026-12-16 délután) – a 3-as (Bevan, szalagos) kidolgozva
Visszajelzés: a 3-as tetszik, de a kürtős még mindig nem hasonlít igazi kürtőskalácsra, és a gőz kilóg.
- Új kürtős (`_forras/k3.py`): valódi spirál (a hengeren körbefutó, vetített csavarvonal-varratok), hullámos/„tésztadudoros” körvonal a menetek szerint, világos menet-tető + sötét horony, cukorkristályok, üreges tető, és a jellegzetes lefelé tekeredő tésztacsík a tetején.
- Elhelyezés automatikus illesztéssel (`fit()` a `_forras/logo.py`-ban): a kürtős + gőz + csík minden pontja a tábla belső keretén belül és a szalag fölött van, vízszintesen középre igazítva.
- Változatok: `3a-kretabla`, `3b-nagy-kurtos`, `3c-piros`, `3d-sotet`, `3e-csik-nelkul`, `3-fekvo` (weboldal fejléc), `ikon`. A többi 9 irány törölve.

## V5.0 (2026-12-16) – 10 különböző logó
Visszajelzés: a V4.1 változatai túl hasonlók; 10 tényleg különböző fajta kell, és a betűtípus sem elég jó.
- 10 koncepció, mind más betűvel és felépítéssel (`logo/`, SVG + 2400 px PNG; generátor `_forras/logo.py`; TTF-ek az `_forras/`-ban, mind SIL OFL a google/fonts-ból):
  01 Paytone One embléma · 02 Anton fekvő tábla piros sávval (most a weboldal fejlécében) · 03 Bevan krém tábla szalaggal · 04 Abril Fatface elegáns · 05 Racing Sans „Vigyázat, forró!” · 06 Holtwood One SC kerek pecsét · 07 Sigmar kivágott matrica · 08 Righteous neon · 09 Calistoga – a saját piros-fehér táblájuk nyíllal · 10 Rubik – a STOP-tábla az Á ékezete helyén.
- Közös: lapos kürtős-illusztráció (`_forras/kflat.py`), a gőz mindenhol a táblán belül.

## V4.1 (2026-12-16) – az 1-es és 3-as irány kidolgozva
Visszajelzés: a gőz kilóg a logóból (a tábla keretéből); a legjobbak az 1-es (embléma) és a 3-as (tábla), ezeket kell jobbá tenni.
- A gőz mindenhol a tábla belső keretén belül marad; a kürtős nagyobb és optikailag középre került (`centered()` a `_forras/logo.py`-ban).
- Változatok: `1a-emblema` (+sötét), `1b-emblema-goz-nelkul`, `1c-emblema-fekvo` (+sötét, ez a weboldal fejlécében), `3a-tabla`, `3b-tabla-feher`, `3c-tabla-goz-nelkul`, `ikon`. A 2-es, 4-es, 5-ös irány törölve.

## V4.0 (2026-12-16 reggel) – logó újra, profi kivitelben
Visszajelzés a V3.3-ra: „nagyon rossz logók”. Kérdésre: rossz a kürtős rajza, a betűtípus, amatőr/olcsó a hatás, és maga a szó szerinti STOP-tábla is – de az irány maradjon STOP, csak sokkal profibb.
- **Új kürtős** (`_forras/kflat.py`): lapos, designer-stílusú illusztráció – üreges, enyhén szélesedő cső, széles világos tésztaszalagok + vékony sötét varrat, lapos árnyékcsík jobbra, finom „tésztadudorok” a körvonalon; nincs színátmenet, szalvéta, cukorszórás. Paletta: #E6A245 / #F8D38E / #B0611D / #C77A2A / #4E250B.
- **Új betűk:** Dela Gothic One (név), Bricolage Grotesque 700 (alcím), Rammetto One (csak a retró matricán) – mind SIL OFL, a google/fonts repóból; a TTF-ek és licencek az `_forras/` mappában. A logókban görbékké alakítva.
- **5 koncepció** (`logo/`, SVG + 2400 px PNG; generátor `_forras/logo.py`): `1-emblema` (+sötét), `2-felkialtojel` (a „!” szára a kürtős, pontja mini STOP-tábla; +sötét), `3-tabla`, `4-retro`, `5-monogram` („V!” a táblában + név; +sötét), `ikon`.
- A weboldal fejléce/lábléce/ikonja most `5-monogram` / `5-monogram-sotet` / `ikon`. A weboldal szövegbetűje még Archivo – a logó kiválasztása után cserélendő a logóhoz illő párosra.

## V3.3 (2026-12-16) – STOP-tábla logócsalád
Visszajelzés: az 5 irányból csak az 1-es (STOP-tábla) jó, a többi gyenge; ahhoz hasonlókat kér, sokkal jobban.
- A 2–5. irány (háromszög, rombusz, kordon, kör) törölve. Új, csak STOP-táblás sorozat (`logo/`, SVG + 2400 px PNG, generátor `_forras/logo.py`, alap-segédek `_forras/logo-alap.py`, kürtős `_forras/kicon.py`):
  1. `stop-1-klasszikus` · 2. `stop-2-felkialtojel` (a „!” szára a kürtős) · 3. `stop-3-oszlopon` (oszlop + fehér kiegészítő tábla „KÜRTŐSKALÁCS – keddenként a piacon”) · 4. `stop-4-kitoro` (a kürtős kilóg a tábla tetején) · 5. `stop-5-feher` (fehér alap, piros keret/felirat)
  + `stop-fejlec`, `stop-fejlec-sotet` (vízszintes), `stop-ikon` (profilkép).
- A weboldal fejléce/lábléce/ikonja most a `stop-fejlec` / `stop-ikon`.

## V3.0 (2026-12-15 éjjel) – logó elölről, képek nagy része le
Megbízói kérés: először a logó; 5 nagyon jó „vigyázatos” logó, ami tényleg figyelmeztető tábla (STOP-tábla jellegű), benne a kürtős; a képek többsége le.
- **5 új logó** (`logo/`, SVG + 2400 px PNG, generátor `_forras/logo.py`, Archivo görbékben):
  1. `1-stop` – nyolcszögű STOP-tábla, gőzölgő kürtős + VIGYÁZAT!
  2. `2-haromszog` (+ `-ikon`, `-sotet`) – KRESZ figyelmeztető háromszög, a „!” szára a nyárson álló kürtős
  3. `3-rombusz` – sárga-fekete veszélyjelző, „VIGYÁZAT, FORRÓ!”
  4. `4-kordon` – a saját táblájuk: piros-fehér kordonszalag-sávok, kürtős a nyíl helyén
  5. `5-kor` – kerek tábla/pecsét, körbefutó felirat
- **V3.2:** az egyszínű piktogram (V3.1) csavarnak/szerszámnak hatott, előtte (V3.0) gyrosnyársnak – ügyfél-visszajelzés. Helyette **színes étel-illusztráció** (`_forras/kicon.py`): aranybarna csavart tészta világos és sötét spirálsávval, cukorkristályok, üreges teteje sötét belsővel, alul fehér papírszalvéta piros csíkkal, vékony gőz; −10° döntés (háromszögben egyenes, szalvéta nélkül, mint a „!” szára).
- (Elvetett) közös kürtős-piktogram (V3.1): **nyárs nélkül** (a nyárs + szűkülő forma gyros-nyársnak hatott – ügyfél-visszajelzés), üreges cső látható nyílással, a hengeren körbefutó ívelt spirálvarratok, recés (bevágott) körvonal a tésztacsík széleinél, −12°-os döntés (a háromszögben egyenes), gőz.
- **Weboldal:** a büfékocsi-, krétatábla- és táblafotó lekerült (fájlok törölve); csak a hero kürtős-fotó maradt. A fejlécben ideiglenesen a 2-es (háromszög) logó van, amíg nincs döntés.
- Az előző (V2) logók törölve.

## V2.0 (2026-12-15) – teljes újrakezdés
Megbízói visszajelzés a V1-re: „nagyon AI az egész”, rossz a betűtípus, rossz az irány, sokkal jobb logó kell. Ezért V1-ből semmi nem maradt:
- **Rajzolt illusztrációk törölve.** Helyettük a Facebook-oldal 3 valódi fotója (kürtősök a piacon, büfékocsi a táblával, a piros tábla), a böngészőben megnyitva, eredeti felbontásból (1456–1100 px széles kivágások), átméretezve, egyéb módosítás nélkül. A büfékocsi fotón az autók rendszáma elmosva. A krétatábla külön kivágás ugyanarról a fotóról.
- **Betű:** Young Serif + Hanken Grotesk helyett egyetlen család: **Archivo** (változó, keskeny 80% címekhez, 100% szöveghez). H1 max 44 px, H2 max 34 px.
- **Irány: „A tábla”** – a saját piros-fehér táblájuk színei (#C8161D, fehér, krétatábla-fekete), szögletes gombok, kordonszalag-csík (animált) a szekcióhatárokon. Krém/karamell paletta, lekerekített kártyák, ikonsorok, „4 lépés” blokk, alkalmak-rács törölve.
- **Rövidebb oldal:** Hero (fotó + szöveg + következő piacnap) → A kocsi (teljes szélességű fotó + adatdoboz) → Ízek (krétatábla + lista) → Rendezvényre (naptár + kérőpanel + tulajdonosi demó) → Kapcsolat (tábla fotó) → lábléc.
- **Ízek a krétatábláról:** vaníliás, fahéjas, kakaós, kókuszos, színes cukros, diós; „Vegán termék – tej-, tojás- és laktózmentes”. A kocsin: kürtőskalács, hideg ital, kávé, tea (Segafredo). Ár: a pult mögötti papíron van egy ár, de olvashatatlan/bizonytalan → nem írtuk ki.
- **Logó: 3 új irány** (`logo/`): A) a tábla letisztítva, B) kordonszalag, C) kürtős-felkiáltójel (ez van a weboldalon). Mind Archivo, görbékké alakítva, SVG + 2400 px PNG. Generátor: `_forras/logo.py`.
- Motion: hero fotó függönyszerű feltárása + lassú zoom, büfékocsi fotó parallax, ízlista lépcsőzetes beúszás, folyamatsor felvillanása, naptár lapozás, tulajdonosi panel; `prefers-reduced-motion` alatt minden kikapcsol.
- QA: 360–1920 px, nincs vízszintes görgetés, nincs konzolhiba; foglalási folyamat automatikusan végigtesztelve (asztali + mobil).

### V2.1 javítás (2026-12-15 este)
Hiba: mozgással (nem csökkentett módban) a görgetésre beúszó blokkok szövegei láthatatlanok maradtak. Ok: a Motion 11.18 `inView` visszahívása `IntersectionObserverEntry`-t kap, nem elemet – az animáció az eseményre ment, nem a blokkra. Javítás: `e.target || e`, `amount:0` + alsó margó, és 2,5 mp-es biztonsági háló (ami látótérben van, de még átlátszó, azonnal megjelenik). Ugyanez a logóoldalon. Ellenőrzés: valódi görgetés mozgással 360/390/1024/1440 px, mindkét oldalon 0 láthatatlan elem, 0 konzolhiba. **Tanulság: a QA-t mozgással is futtatni kell, nem csak reduced-motion módban.**

---
## Korábbi: V1.0 (elvetve)

Élő: https://daekon-ship.github.io/daekon/latvanytervek/vigyazat-kurtoskalacs/ · Logó: `logo/` (https://daekon-ship.github.io/daekon/latvanytervek/vigyazat-kurtoskalacs/logo/)

Build nélküli statikus oldal: `index.html`, `css/vigyazat.css`, `js/app.js`, Motion 11.18.2 helyben (`js/vendor/`). `noindex`.

## Forrás (Facebook, 2026-12-15)
Az oldal: https://www.facebook.com/profile.php?id=61597710442243

| Adat | Állapot |
|---|---|
| Név: Vigyázat Kürtöskalács, kategória: Termék/szolgáltatás | ellenőrzött (FB) |
| Bemutatkozás: „Mi tradicionális termék elkészítését végezzük, az egyedi kézműves termékünk a Kürtöskalács.” | ellenőrzött (FB), szó szerint idézve |
| Hely: Albertirsa | ellenőrzött (FB) |
| Keddenként az albertirsai piacon, „szuper ajánlattal” | ellenőrzött (FB-poszt, 2026-12-14); az ajánlat tartalma nem látszott → nem írtuk ki |
| Telefon: +36 70 382 9426 | Messengerben adta meg a tulajdonos a megkeresésre |
| Büfékocsi, rajta „KÁVÉ, TEA” felirat | fotóról; **a kávé/tea kínálatot egyeztetni kell** |
| Natúr és színes cukorszórásos kürtős | fotóról |
| Fahéjas, diós, kakaós, kókuszos | **Minta** – az oldalon is így jelölve |
| Árak, nyitvatartás, kiszállási körzet, rendezvényfeltételek | **nincs adat → nem szerepel** |
| 1 FB-értékelés | tartalma nem ismert → nem idéztük |

## Képek
Az FB-oldalon 4 kép van (kürtős a piacon, büfékocsi, a piros tábla, egy „V” grafika). Ezeket ebből a munkamenetből csak bélyegkép-méretben lehetett elérni, ezért **nincs fotó a terven**: saját rajzolt SVG képi világ (nyárson forgó kürtős, büfékocsi, a piros tábla, ízek). Stock/AI kép nincs. Ha az ügyfél elküldi az eredeti fotókat, a hero melletti „Kedden piac” rész, a „Hol találsz” kártyák és az ízek oldalsáv kapjon valódi képet.

## Koncepció – három irány
| Irány | Lényeg | Döntés |
|---|---|---|
| **A) „Vigyázat!” tábla** ✔ | A saját piros táblájuk (fehér alap, piros betű, balra mutató nyíl) a vezérmotívum; krém tészta-alap, karamell, kakaó; a nyíl a szekciócímkék jele; a naptár a középpont | Kiválasztva: a márka saját jelére épül, vidám, de nem gyerekes, és a foglalás kerül a középpontba |
| B) „Parázs és cukor” | Sötét, esti vásári hangulat, izzó fények | Elvetve: szép, de sablonos „street food” hatás, és nem a valós piros-fehér márkájukra épül |
| C) „Piaci almanach” | Újságszerű, heti piaci naptár, szerkesztőségi tördelés | Elemei átkerültek A-ba (naptár, „kedd” kiemelés), önállóan túl száraz |

## Logó (`logo/`)
- Ötlet: a „Vigyázat!” felkiáltójele egy nyárson álló kürtőskalács, a pontja a piros jelzés.
- Betű: Young Serif (OFL), alcím Hanken Grotesk 620 (OFL). **A logók szövegei útvonallá vannak alakítva** – betűtípus nélkül is helyesek.
- Változatok (SVG + 2400 px PNG): fő vízszintes világos/sötét, csak szóvédjegy (fejléc), középre zárt, piros tábla, jel (profilkép/ikon), csak jel.
- Generátor: `_forras/logo.py` (fontTools, a projektmappából futtatva); a weboldal rajzai: `_forras/art.py`. A fejlécben 172 px széles szóvédjegy.

## Tipográfia
- Címek: Young Serif 400 – H1 clamp(31–46 px), H2 clamp(26–34 px), H3 19–24 px. Nincs óriás méret.
- Szöveg: Hanken Grotesk (változó) – alap 16 px / 1.65, lead 16–18 px, címkék 12–13 px nagybetűs, 0.14–0.16em ritkítás.
- Fraunces nincs.

## Színek
`--cream #F7EFE2` (alap) · `--paper #FCF8F1` · `--sand #EFE3D0` · `--line #E2D3BC` · `--ink #2B1A12` · `--ink-2 #5B4334` · `--red #C42B26` (tábla) · `--car #C98A3D` · `--car-d #9C5A22` · állapotok: ok `#3E7A4A`, várakozó `#B9791E`, foglalt `--red-soft #F6DCD6`.

## Térközök
8 / 16 / 24 / 40 / 64 / 104 px (`--s1…--s6`); szekciók 104 px (mobilon 76 px), kártyák 26–40 px belső térköz, rácsközök 18–28 px.

## Szerkezet
Fejléc (sticky, telefonszám + „Időpontot kérek”) → Hero (rajzolt nyárs, kedd-piac jegyzet) → „Miért Vigyázat?” (szó szerinti FB-idézet + 4 lépés) → Ízek (fotón látott vs. Minta) → Hol találsz (piac kedden / büfékocsi) → **Rendezvényre: naptár + kérő űrlap** → Így működik (4 lépés + tulajdonosi demó) → Alkalmak + „amit a hívásnál kérdezünk” → Kapcsolat → lábléc. Mobilon alsó sticky sáv: Hívás | Időpontot kérek.

## Foglalás – működés (bemutató)
- Naptár: aktuális hónap + 12 hónap, múlt napok tiltva. Állapotok: szabad, egyeztetés alatt (sárga), foglalt (piros, nem választható), kedd = piacnap (karamell pont; esti rendezvényt javasol).
- Űrlap: alkalom (chipek), helyszín, vendégszám, kezdés, időtartam, név*, telefon* (min. 9 számjegy), visszahívás ideje, megjegyzés. Hibaüzenet mezőnként.
- Elküldés után: „Megkaptuk, hamarosan hívunk”, a nap „egyeztetés alatt”.
- **Tulajdonosi nézet (demó):** telefonos értesítés-előnézet (SMS), kérések listája, **Hívás** (tel: link az ügyfél számára), **Elfogadom** (a nap foglalt lesz + az ügyfélnek menő SMS szövege), **Nem vállalom** (a nap felszabadul + elutasító SMS szövege).
- Minden adat `localStorage`-ben (`vk-latvanyterv-v1`), 3 „Minta” jelölésű foglalással. **Valódi SMS/e-mail nem megy ki** – ezt az oldal tetején és a tulajdonosi nézetben is jelezzük.

### Élesítéshez kell (Tervezett)
1. Szerver + adatbázis a kérésekhez (pl. Supabase / saját PHP+MySQL).
2. SMS-küldés a tulajdonosnak és az ügyfélnek (pl. Seeme, Twilio) + e-mail (pl. Resend); a tulajdonosi gombok egyedi, aláírt linkkel az SMS-ből is működjenek.
3. Bejelentkezés a tulajdonosi felülethez (egyszerű jelszó vagy magic link).
4. Spam elleni védelem (honeypot + rate limit), GDPR adatkezelési tájékoztató az űrlap alá.
5. Opcionális: Google Naptár szinkron a foglalt napokra.

## Mozgás (Motion 11.18.2, `prefers-reduced-motion` alatt minden kikapcsol)
| Elem | Mit csinál | Indító | Átvezetés / tartalék |
|---|---|---|---|
| Hero szöveg | sorra beúszik (16 px, 0.7 s, 80 ms lépcső) | betöltés | – / azonnal látszik |
| Hero rajz | 0.96→1 nagyítás és beúszás; görgetéskor 60 px-t lassabban mozog (parallax, csak transform) | betöltés + görgetés | a következő szekció „rácsúszik” / statikus |
| Nyárson forgó kürtős | a csavart sávok folyamatosan vándorolnak → forgás illúziója (CSS, 2.4 s), gőz felszáll, alatta meleg fény lélegzik | folyamatos | – / álló kép, halvány gőz |
| Szekciók (`data-rv`) | felúszás 18 px, 0.7 s, egyszer | 15% láthatóság | – / azonnal látszik |
| Naptár hónapváltás | rács vízszintesen becsúszik a lapozás irányából (24 px, 0.35 s) | kattintás | – / azonnali csere |
| Űrlap megjelenése | elemek lépcsőzetesen beúsznak (40 ms) | napválasztás | mobilon a panelhez görget |
| Sikeres küldés | pipa rugós felugrás | küldés | – |
| „Így működik” csíkok | a 4 piros vonal egymás után kitöltődik (0.35 s lépcső) | 40% láthatóság | – / teli csíkok |
| Tulajdonosi nézet | panel jobbról becsúszik, értesítések felülről érkeznek | gomb | Esc / háttér bezár |
| Mobil sticky sáv | csak a hero gombjai után jelenik meg; elrejtődik az űrlapnál, a kapcsolatnál és a láblécnél | görgetés | – |

## Újrahasználható komponensek
gombok (`.btn--red/--ghost/--cream/--sm`), címke (`.tag`, `--minta`, `--terv`, `--ok`), szekciófej (`.sec__head`), szemöldökcím nyíllal (`.eyebrow` + `#i-sign`), lépéssor (`.steps`, `.flow`), ízlista (`.flav__item`), naptár (`.cal`, `.day` állapotokkal), kérőpanel (`.form`, `.chips`, `.fld`), kérés kártya (`.req`), telefon-előnézet (`.phone`, `.notif`).

## Mi NINCS benne
Nincs GSAP, Three.js/WebGL, React Bits vagy licencelt HorizonX elem – nem is kellett hozzá. Nincs backend, nincs valódi értesítés.

## QA (2026-12-15)
360 / 390 / 430 / 768 / 1024 / 1366 / 1440 / 1920 px: nincs vízszintes görgetés, nincs konzolhiba. Foglalási folyamat automatikusan végigtesztelve asztali és mobil nézetben (validáció, küldés, egyeztetés alatti nap, tulajdonosi elfogadás, SMS-előnézet). Képernyőképek: `_tesztek/`.

## Ügyféllel egyeztetendő
- Telefonszám megjelenhet-e az oldalon (Messengerben adta meg).
- Pontos piaci nyitvatartás kedden; van-e más állandó hely/nap.
- Ízek és árak; van-e kávé/tea (a kocsi felirata alapján).
- Kiszállási körzet, minimum rendezvény-időtartam, áram/víz igény, helyigény.
- Kérnek-e SMS-t, e-mailt vagy mindkettőt; ki kapja (egy vagy több telefon).
- Eredeti fotók a kürtősről, a büfékocsiról és a tábláról.
- Logó: tetszik-e a felkiáltójel-kürtős, marad-e a tábla-piros.

## V7.0 – „Piaci pult” teljes újratervezés (2026-12-17)
Visszajelzés: „nagyon gyenge, a képek elhelyezése szar, 100-szor jobbat”.
- Új arculat az oldalon: meleg krém alap (#F6EEE2), sötét barna (#1E1612), piros (#C8161D), karamell kiemelés; címsor betű: Bricolage Grotesque (OFL, változtatható, saját tárhelyen: fonts/bricolage-var.woff), szöveg: Archivo.
- Képek: boltíves (kürtős-forma) keretek; hero = fő fotó boltívben + billentett diós „polaroid” + forgó piros matrica; dőlt piros kordonszalag-sáv futó felirattal.
- Ízek: interaktív étlap – bal oldalon ragadós (sticky) nagy fotó, jobb oldalon a 6 íz; rámutatásra/kattintásra vált a kép. Fahéjashoz nincs saját fotó → a krétatábla, felirattal jelölve („Fotó hamarosan”).
- Vegán: sötét sáv, krétatábla + vaníliás/kakaós páros fotó egymásra fektetve.
- Rendezvény: a teljes büfékocsi széles fotója (rendszám kitakarva), „Erről ismersz meg” címke, alkalmak, 3 érv-kártya.
- Kapcsolat: a valódi „Vigyázat! Kürtőskalács” tábla fotója („Ezt a táblát keresd a piacon”).
- Új képvágások: img/hero-*, f-vanilia/f-kakao/f-kokusz/f-dio/f-szines/f-tabla-*, duo-*, kocsi-szeles-*, tabla-jel-*.
- Motion: hero boltív-feltárás, matrica rugós beugrás, parallax (hero kis fotó, vegán fotó, kocsi fotó), kártyák lépcsőzetes beúszása; reduced-motion esetén minden statikus.
- QA: 1440/1024/768/390/360 – 0 hiba, 0 kilógás, 0 rejtett elem, 0 törött kép; foglalási folyamat asztali és mobil nézetben OK.
- Nyitott: logó-betű kiválasztása (logo/betuk/ 01–12), a pesztós kürtős szerepel-e a kínálatban.

## V8.0 – „Tiszta pult” (2026-12-17)
Visszajelzés V7-re: „minden el van csúszva, a képek rosszak, nem elég élesek, a Vigyázat-tábla nem kell, jobban vágd körbe”.
- Minden ferde, elforgatott, egymásra csúszó elem kikerült (matrica, ferde szalag, billentett fotók, tábla-fotó). Egyenes rács, azonos alapvonalak.
- Termékfotók: 5 kürtős a saját fotóikból kivágva (háttér eltávolítva: kézi körvonal + GrabCut finomítás, _forras-ban: /home/claude/scripts/cutout.py, export_k.py), színkorrekció + élesítés, 1400 px magas WebP/PNG (img/k-*-1400/700). Egységes krém „pulton” állnak, lágy árnyékkal.
  Megjegyzés: a vaníliás és a színes cukros forrása a Facebook-fotó (alacsonyabb felbontás); éles 4K-s termékfotókhoz új fotózás kell.
- Hero: 3 kivágott kürtős a pulton; alatta 3 tényes infósáv (következő piacnap, vegán tészta, kitelepülés).
- Ízek: 6 egyforma kártya (fahéjas: „fotó hamarosan” – nincs saját fotó).
- Vegán: fotó nélküli, tipografikus blokk (Tej / Tojás / Laktóz nélkül).
- Rendezvény: a büfékocsi saját, éles (1932×2576) fotója 4:5 keretben + 3 érv.
- Kapcsolat: tábla-fotó helyett telefon + gombok doboza.
- QA: 1440/1024/768/390/360 – 0 hiba/kilógás/rejtett elem/törött kép; foglalás OK.

## V9.0 – kompaktabb, új betű, látványosabb képek (2026-12-18)
- Betű: Schibsted Grotesk (OFL, fonts/schibsted-var.woff) címekre és szövegre is; Archivo és Bricolage kikerült.
- Kisebb méretek: h1 max 46 px, h2 max 32 px; mobilon 15 px alap, 29/23 px címek, 60 px szakasztávolság.
- Képminőség: zajszűrés, CLAHE helyi kontraszt, részletkiemelés, élesítés, színkorrekció (/home/claude/scripts/export_k2.py); diós kivágás javítva.
- Hero: mélypiros reflektoros háttér, sötét fa pult, „Frissen a nyársról” címke.
- Íz-kártyák: ízenként saját színű háttér (vanília, kakaó, kókusz, színes, dió); mobilon 2 oszlop.
- Javítva: a rendezvény-ikonok nem a kör közepén voltak (CSS span-ütközés); a mobil alsó sáv eltakarta a gombokat (most elrejtődik a gombok fölött).


## V9.1 – kevesebb telefonszám, emberibb szöveg, színezett képek (2026-12-18)
- A telefonszám már csak a láblécben szerepel; mindenhol máshol „Hívás” gomb (fejléc, hero, menü, kapcsolat, mobil sáv). A GYIK melletti szám és a nagy szám a kapcsolatnál kikerült.
- Szövegek egyszerűsítve, rövid, hétköznapi mondatok; kitalált / reklámízű fordulatok törölve.
- Kürtős-fotók ízenként színkorrigálva (meleg, aranyos tónus, vibrance, csúcsfény): export_k2.py grade().

## V10.0 – sötét prémium nyitókép, gőz, fahéj-rajz (2026-12-18)
- Sötét, meleg nyitókép (és sötét fejléc); a kürtősök fölött finom, animált gőz (reduced-motion esetén nincs).
- Fahéjas kártya: rajzolt fahéjrudak „fotó hamarosan” jelöléssel (nem hamis fotó).
- Vegán rész tömör, egysoros sávvá alakítva.
- Alkalmak címkékként; mobilon a lépések és az üres foglalási panel elrejtve (rövidebb oldal).

## V10.1 – teljes átnézés, finomítások (2026-12-18)
- Kivágások széle simítva (kontúrsimítás + erősebb szélszűkítés): nincs csipkés szél és világos glória.
- Íz-kártyák: a vízszintes „pult-csík” helyett lágy talpárnyék, így nem vág át a kürtősön.
- Foglalási panel: az üres hely helyett alul „Sürgős? Hívj minket” kártya.
- Kapcsolat doboz: egyenletes belső tér; mobilon a vegán ikon a címhez igazítva.

## V11.0 – egységes stúdió (2026-12-18)
- Íz-kártyák: cukorka-színek (rózsaszín, kék stb.) helyett egységes sötét, meleg stúdióháttér, meleg peremfény és talpárnyék; fehér szövegrész.
- Sablonelemek kivéve: szaggatott vonal a feliratok előtt, sorszámok, ikonok rózsaszín körökben.
- Hero pult fa erezettel, mélyebb piros vignetta.

## V12.0 – kevesebb színváltás, kocsi-fotó nélkül (2026-12-18)
- Felületszínek: csak sötét (nyitókép, kapcsolat+lábléc) és egy krém alap; a fehér, bézs, piros és sötét szakaszváltások megszűntek, a szakaszokat vékony vonal választja el.
- Vegán: fehér kártya a krém alapon.
- Rendezvény: a büfékocsi fotója kikerült (img/kocsi-* törölve); szöveg + alkalmak + fehér kártya a 3 ponttal.
- Kapcsolat: sötét, a piros „Hívás” gomb a fő gomb.

## V13.0 – egyszerű webes logó, letisztítás (2026-12-19)
- Új, egyszerűsített webes logó (logo/web/): piros nyolcszög fehér, csíkos kürtőssel + VIGYÁZAT! felirat Schibsted Grotesk 800-zal (görbékké alakítva); fehér (sötét háttérre) és sötét változat, ikon + favicon + apple-touch-icon. A krém doboz a logó mögül kikerült.
- Kivéve: „Frissen a nyársról” címke, dátumdoboz, 4 lépéses sor, vegán címkék, alkalom-címkék, kapcsolat alatti link, 2 ismétlő GYIK-kérdés.
- A végleges arculati logó (logo/betuk/ 01–12) továbbra is választásra vár; a webes változat ehhez igazítható.

## V13.1 – szövegek újraírva, logó nélkül (2026-12-19)
- Kérésre nincs logó az oldalon (a logót külön kapja az ügyfél): fejlécben, mobil menüben és láblécben csak HTML felirat – „Vigyázat!” + „Kürtőskalács · Albertirsa”. Favicon és apple-touch-icon link kivéve.
- Szövegek újraírva, élőbb, hétköznapi hangon (pl. „Miben forgassuk meg?”, „Hívj ki minket a büfékocsival”, „Melyik nap legyünk ott?”), kitalált állítás nélkül.

## V13.2 – saját átnézés (2026-12-19)
- Minden kis felirat (kicker) egységesen piros (sötét részen arany); a naptár fejléce a többihez igazodó egyoszlopos.
- Kapcsolat: a doboz kivéve, a két gomb jobbra igazítva; íz-kártyák szövegmagassága kiegyenlítve, kürtősök kicsit nagyobbak; vegán szöveg szélesebb.

## V14.0 – foglalás SMS nélkül (2026-12-19)
- SMS-küldő kivéve. Új folyamat: a vásárló csak a szabad napokat választhatja; rövid űrlap (alkalom, település, vendégszám, név, telefon, megjegyzés) → „Félretettük neked a napot” + nagy „Felhívom most” (tel:) gomb; ha nem hív, a tulaj e-mailben kapja a kérést és visszahív.
- Tulajdonosi nézet (éles oldalon jelszavas): bal oldalt naptár, egy koppintás = szabad ↔ foglalt (a vásárlók ezt látják); jobb oldalt beérkezett kérések „Visszahívom”, „Lefoglalom” (a napot foglaltra állítja), „Nem vállalom” gombbal, és az e-mail előnézete.
- Éles működéshez: szerveroldali tárolás + e-mail küldés (pl. egyszerű PHP/serverless + SMTP), jelszavas admin. SMS nem kell.

## V14.1 – átnézés (2026-12-19)
- Vásárlói naptár egyszerűbb: csak Szabad / Foglalt (+ kedd: piacnap, csak este); az „egyeztetés alatt” állapot csak a tulajnál látszik. Minta foglalt napok már az aktuális hónapban is.
- Rendezvény: a gomb a szöveg alá került, mobilon a kártya után.
- Lábléc mobilon tagolt sorokban; tulajdonosi gomb naptár ikonnal.

## V15.0 – tulajdonosi felület külön linken (2026-12-19)
- A nyilvános oldalról minden „bemutató/minta” jelzés és a tulajdonosi nézet kikerült, éles oldalként néz ki.
- Külön tulaj felület: tulaj/ (https://daekon-ship.github.io/daekon/latvanytervek/vigyazat-kurtoskalacs/tulaj/), belépővel. Látványterv-jelszó: kurtos (csak böngészőben ellenőrizve; élesben szerveroldali belépés kell).
- Felület: köszönés + dátum, 3 szám (új kérés, foglalt nap 30 napon belül, következő foglalás), Kérések (Új / Lefoglalt / Mind fülek; Visszahívom, Lefoglalom, Nem vállalom, Foglalás törlése, e-mail előnézet), Napok naptár (koppintás = szabad ↔ foglalt), visszajelző üzenetek. Ugyanazt a böngészőadatot használja, mint a weboldal, így a weboldalon leadott foglalás azonnal megjelenik.

## V16.0 – fejléc „Vigyázat!” nélkül, csalogatóbb szöveg, telefonos tulaj nézet (2026-12-19)
- Fejléc: „Kürtőskalács / Albertirsa · piacon és rendezvényen”; lábléc: „Vigyázat Kürtőskalács”.
- Vevőcsalogatóbb szövegek: hero („Ropogós, cukros kéreg, puha, foszlós belső…”), ízek, rendezvény („Vigyük ki a kürtőst a rendezvényedre”), foglalás („Foglald le a napot, mielőtt más teszi”), kapcsolat.
- Tulaj felület mobilon: egymásba ágyazott dobozok megszüntetve, 3 szám egy sorban (rövid dátum), kérés-kártyán két nagy gomb egymás mellett + „Nem vállalom” szöveges link, naptár külön kártyán.

## V17.0 – vizuális finomítás (2026-12-19)
- Hero: kürtősök kisebbek, nem érnek a doboz tetejéig, látszik fölöttük a gőz.
- Krém alap finom papírszemcsét kapott (nem lapos).
- Foglalás: a jobb panel nem nyúlik üresen; naptárnapok rámutatásra kiemelődnek, kedd-jelölés halványabb.
- Íz-kártyák rámutatásra emelkednek; tényes sáv levegősebb; GYIK nyitott kérdése piros.

## V18.0 – kisebb feliratok, egyszerű lábléc (2026-12-19)
- Lábléc: a nagy „Vigyázat Kürtőskalács” felirat helyett egy-két sor kis szöveg (13,5 px).
- Címméretek csökkentve: h1 max 40 px (mobil 26), h2 max 28 px (mobil 21), naptár- és panelcímek 19–20 px, mobilmenü 20 px; fejléc felirat 18 px.

## V19.0 – prémium tipográfia, több levegő, több tartalom (2026-12-19)
- Betűk: Instrument Serif (címek, ízek nevei, dőlt kiemelések) + Instrument Sans (szöveg, gombok) – mindkettő OFL, saját tárhelyen. Schibsted kivezetve.
- Kisebb, finomabb betűk (alapszöveg 15,5 px, vékony serif címek), sokkal nagyobb térközök (szakaszok 128 px, mobil 84 px).
- Új tartalom: „Így készül” (4 lépés), „Hova hívhatsz?” (6 alkalom) + „Rendezvényre így megy” (4 lépés), „Hol találsz meg?” (kedd, piac, következő piacnap, útvonal és Facebook gomb). Menüben „Hol vagyunk?”.

## V19.1 – talpas betű visszavonva, betűválasztó oldal (2026-12-19)
- Az ügyfélnek nem tetszett az Instrument Serif: a weboldal ideiglenesen újra Schibsted Grotesk (a V19 térközei és új tartalma maradt).
- Betűválasztó: betuk-oldal/ – ugyanaz a nyitókép + ízes rész 8 betűvel: 1 Manrope, 2 Plus Jakarta Sans, 3 Hanken Grotesk, 4 Albert Sans, 5 Inter Tight, 6 Onest, 7 Urbanist, 8 Figtree (mind OFL).

## V20.0 – Plus Jakarta Sans (2026-12-20)
- Az ügyfél nem tudott választani a 8 betű közül („mind jobb”), így a betűválasztó 2-es változata lett: Plus Jakarta Sans (OFL, fonts/plusjakartasans-var.woff) a weboldalon és a tulaj felületen. Címek 700, szöveg 400, gombok 600.

## V20.1 – szövegcsiszolás (2026-12-20)
- Ízek, alkalmak, „Így készül”, rendezvény és kapcsolat szövegei élőbbre írva, kitalált állítás nélkül.

## V21 – javítások a Chrome-os átnézés után (2026-12-20)
- Menü kiemelése: minden szakasz a legközelebbi menüpontot emeli ki (Így készül → Vegán, Alkalmak → Rendezvényre, GYIK/Kapcsolat → Hol vagyunk?), a nyitóképnél egyik sem aktív.
- Íz-kártyák: a képek már nem átlátszóságból úsznak be (gyors görgetésnél egy pillanatra üres volt a kártya), csak finom elmozdulással.
- Új oldal: `adatkezeles.html` – adatkezelési tájékoztató TERVEZET (sárgával a kitöltendő adatok: név, cím, adószám, e-mail, tárolási idő, szolgáltatók). Linkelve a foglalási űrlapon és a láblécben.
- Tulaj felület böngészőfül-címe: „Vigyázat!” helyett „Vigyázat Kürtőskalács”.
- QA: 1440/1024/768/390/360 px – 0 hiba, 0 túlcsordulás; foglalás → tulaj elfogadás folyamat OK.
