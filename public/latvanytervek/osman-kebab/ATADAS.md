# Osman Kebab – V6.3 · ügyfél-előnézet (javított)

## V6.3 (2026-12-17) – teljes átnézés utáni javítások
- Szöveg: „since 2020” → „2020 óta”; konkrét nyitószöveg; a kínálat-kártyák (az étlapot ismételték) törölve, helyettük a hero-kártya
  Tál/Pita/Tortilla/Baklava gombjai az étlap kategóriájára ugranak; baklava-blokk rövidítve („Jól esik”, „Gyorsan fogy” ki);
  „Vendégeink mondták.” → „Értékelések”, a kiemelt témák a forrás (Gasztronómia Túrul) szerint; kiszállítási blokk egyszerűsítve,
  a telefonszám-ismétlés csökkentve; OG-leírásból „Pécel szívében” ki.
- Nyitvatartás: `hours.confirmed:false` mellett nincs „Ma:” sor, a heti tábla alatt „megerősítésre vár” jelzés (élesben nem látszik);
  a JSON-LD-ből a nem megerősített nyitvatartás kivéve. `confirmed:true` esetén zárva tartáskor az összesítő figyelmeztet.
- **Irány (tulajdonosi döntés, 12-17): webes rendelés saját rendeléskezelő adminnal** (rendelés beérkezik, elfogadás/elutasítás,
  státusz). Az SMS-mód csak régi (V6.0) átmeneti tartalék, nem a cél. A bemutató már a webes menetet mutatja: név, telefon, cím
  (házhoznál), összesítés, leadás → „az éles oldalon a rendelés a rendeléskezelő felületre érkezik”.
- SMS-tartalék (ha mégis kellene): az SMS-szöveg ékezet és különleges jel nélküli (GSM-7, egy SMS-be több fér); számítógépen nincs SMS-gomb,
  helyette „Rendelés másolása” + hívás; a záró üzenet nem állítja, hogy a rendelés megérkezett; telefonszám legalább 9 számjegy;
  a kosár 12 óra után kiürül.
- Impresszum: Üzemeltető / Tárhelyszolgáltató szakasz (adatok élesítés előtt az ügyféltől); adatkezelés az impresszumra hivatkozik.
- Facebook-ellenőrzés (12-17, belépés nélkül): cím, telefon, 94% / 54 vélemény, 1,6 E követő, oldal létrehozva 2020-10-04 – egyezik.
  A napi nyitvatartás belépés nélkül nem látszik; 12-15-i bejegyzés: technikai ok miatti zárás után újranyitás 12:00-tól.
- QA: funkcionális próba 42/42 (mobil + asztal, bemutató + szimulált SMS-mód; `experiments/osman-qa/proba63.py`),
  vqa 1440/768/390/360/320: HIBA 0, túlcsordulás 0, konzolhiba 0.


## V6.1 (2026-12-16) – hivatalos termék- és árlista beépítve
Forrás: az üzlet „Termék-és-árlista.xlsx” (`_forras/termek-es-arlista.xlsx`).
- Hús: csirke / borjú / **mix** (fele-fele) – mindhárom ár az étlapon, kapcsolóval váltható.
- Tál / Pita / Tortilla × Sima / Feta / Istanbul, valódi összetétellel; **dupla hús** felár: tál +1200 Ft, pita/tortilla +800 Ft.
- Köretek: sült krumpli 950 Ft, pirított pita 850 Ft. Baklava: pisztáciás 1200 Ft, csokis 1000 Ft (diós nincs a listán, kivéve). Italok: XIXO 400 Ft, HELL 500 Ft (+50 Ft visszaváltási díj).
- Kiszállítás Pécelen 300 Ft – a rendelés összesítőjében és az SMS-ben hozzáadódik.
- QA 53/53 OK, éles SMS-mód tesztelve.

---


## V6.0 (2026-12-16)
- Az eredeti logó marad (a 20 új koncepció a `logo/v2/`-ben, az oldalról nem linkelve).
- **Élesítés egy kapcsolóval** (`OSMAN_SITE` a `business.js`-ben) – lásd `ELESITES.md`.
- **Valódi rendelés SMS-ben** (`orderMode:'sms'`): név/telefon/cím kötelező, összesítő, a vevő telefonja küldi az SMS-t – szerver és adattárolás nélkül. Bemutató módban (most) marad a bemutató üzenet.
- Rendelési kártyán „Ma: 11:00 – 20:00” (Europe/Budapest).
- Új oldalak: Adatkezelési tájékoztató, Impresszum, 404; manifest, Restaurant JSON-LD (értékelés nélkül), új OG-kép (logó + szöveg).
- Takarítás: galéria/lightbox kód, illusztrációk, fel nem használt képek törölve (img 23 MB → 0,8 MB).
- QA 53/53 OK + éles mód tesztje (SMS-szöveg, kötelező mezők).

---


## V5.0 (2026-12-15)
- Nyitókép fotó nélkül: tipográfia + rendelési kártya (logó, telefonszám, kínálat, útvonal). Az ügyfél fotói kis felbontásúak, nagy méretben nem elég jók.
- Kínálat: fotó helyett 4 számozott kártya (tál, pita, dürüm, baklava).
- Galéria törölve; minden „egyeztetendő” felirat és forrásmegjegyzés törölve; köretek/italok kategória kivéve.
- Házhozszállítás: 3 lépés (hívd – mondd be – visszük).
- Az oldalon jelenleg nincs fotó: ha az üzlet küld eredeti, nagy felbontású képeket, a nyitóképbe és a kínálatba visszatehetők.

---


## V4.0 (2026-12-15) – személyre szabva a Facebook-oldal alapján
Forrás: https://www.facebook.com/profile.php?id=100063631058041 (bejelentkezve, nyilvános tartalom).
- **Új saját fotók** (`_forras/facebook/`, 4K-változatok `img/`): szakács a nyárssal és friss tortillával (nyitókép), tál fémtálcán (kínálat), nyárs + elviteles doboz (Rólunk), homlokzat „Afiyet olsun! Osman Kebab” cégtáblával (Kapcsolat), tál sötétkék háttéren (galéria). A képek a Facebook-oldal fényképnézőjéből, eredeti felbontásban kerültek ki. **Felhasználási engedély az üzlettől kérendő.**
- **Adatok a bejegyzésekből:** 1,6 E követő, 94% (54 vélemény); házhozszállítás 2026. február 18. óta Pécel egész területén; szombaton is nyitva; H–P 11–20, Szo 11–17 (egy későbbi napi poszt 11–19-et ír); Istanbul = paprika, kukorica, feta; Mix = csirke és borjú; a tortilla helyben, frissen készül; „titkos szósz”; a Yilmaz testvérek nyitották meg a teraszt; megújult üzlet 2026-ban.
- A Facebook-link a megadott oldalra mutat.
- Nem került be: időszakos akciók (ajándék baklava), álláshirdetés, régi telefonszám (06 30 019 4748), egy régebbi pultfotón látott falafel és eltérő árak.
- QA 56/56 OK.

---


## V3.2 (2026-12-15) – 4K képek, természetes hatással
- A 3 saját fotó (gyrostál, terasz, étlaptábla) 3840 px széles változatban, `srcset` 640–3840 px – nagy kijelzőn 4K, telefonon kisebb fájl.
- Módszer (`_forras/sr.py`, `_forras/natural4k.py`): Real-ESRGAN ×4 és sima Lanczos ×4 **keveréke** (55/45), enyhe élesítés és finom fotószemcse, hogy ne legyen „műanyag”, AI-s hatású. Színt, kontrasztot nem állítottunk. Nincs kivágás, nincs új kép.
- A felnagyítás nem ad hozzá valódi részletet: ha az üzlet elküldi az eredeti, nagy felbontású fotókat, azokra érdemes cserélni.
- QA: 56/56 OK. Mobil lassú 4G: LCP ≈ 2,1 s, CLS ≈ 0.

---


## V3.1 (2026-12-15)
- **Demó opciók levéve:** szósz, extra feltét (demóárakkal) és köretválasztás törölve, „demó” feliratok sehol. A termékválasztóban csak az igazolt hús (csirke/borjú), mennyiség és megjegyzés maradt. Új opció a `js/data/menu.js` `options` részébe vehető fel, ha az ügyfél megadja.
- **Képkeretek javítva:** a nyitókép csúcsíves kerete most pontosan a kép szélén fut (azonos alakzat és pozíció), a kínálatfotó eltolt kerete helyett vékony szegély közvetlenül a képen.
- Megmaradt (a brief kötelező eleme): a rendelés végén „Ez egy bemutató rendelés. Valódi rendelés nem kerül továbbításra.”
- QA: 56/56 OK.

---


## V3.0 (2026-12-15) – kompakt kör (megbízói visszajelzés: túl nagy minden, rossz betű, „AI-képek” nem kellenek)
- **Betű:** Cormorant Garamond kivéve → **Archivo** (címek, 650–700) + Manrope (szöveg). Dőlt betű nincs.
- **Méretek:** H1 max 42 px, H2 max 30 px, alapszöveg 15 px; szekciótávolság 44–72 px; nyitókép nem teljes képernyős; az oldal 9 900 px-ről ~6 350 px-re rövidült (1440 px-en).
- **Képek:** a felskálázott / „javított” 4K-s képek, részletkivágások és a fotósáv **törölve**. Csak a 3 eredeti saját fotó, módosítás nélkül (csak átméretezés, max. eredeti méret: 1242 / 1080 px).
- Galéria: 3 eredeti kép egy sorban. Mobilon az érintési felületek ≥ 44 px maradtak.
- QA: 55/55 OK. Mérés (mobil lassú 4G + 4× CPU): LCP ≈ 1,9 s, CLS 0.

---

# V2.0 (felülírva a V3-mal)

## V2.0 (2026-12-15) – prémium kör + 4K képek
- **4K képek:** a 3 saját fotó helyben, Real-ESRGAN (realesr-general-x4v3) modellel 4×-esre nagyítva, majd finom javítás (helyi kontraszt, élénkség, élesítés): `_forras/sr.py`, `_forras/media4k.py`. Változatok 640–3840 px, AVIF + WebP + JPG, `srcset`-tel – telefonon nem tölt 4K-t. **A felskálázás nem pótolja az eredeti nagy felbontású fájlt**: ha az üzlet megadja az eredeti fotókat, azokra cserélendők.
- **Új részletképek ugyanazokból a fotókból:** hús és szósz, hasábburgonya, friss zöldség, és egy teljes szélességű fotósáv a húsról. Nincs új, idegen vagy generált kép.
- **Nyitókép:** teljes magasságú, filmszerű; nagy csúcsíves fotó a jobb oldalon, lassú „ken burns” közelítés, tények 2×2-es rácsban.
- **Kínálat:** rajzos dobozok helyett nagy saját fotó + számozott, szerkesztőségi „index” lista (tál, pita, dürüm, baklava).
- **Étlap:** illusztrációs csempék helyett számozott kategóriafejek. **Galéria:** csak valódi képek (6), üres fotóhelyek kivéve.
- Finom filmszemcse, vékonyabb címbetű (Cormorant 500), parallaxis fotósáv (Motion scroll, csak transform).
- QA újra: 55/55 OK (320–1920 px). Mérés: mobil lassú 4G + 4× CPU: LCP ≈ 1,8 s, CLS 0; asztali LCP ≈ 0,26 s.

---

# V1.0 átadás

**Mappa:** `public/latvanytervek/osman-kebab/` · **Tervezett cím:** https://daekon-ship.github.io/daekon/latvanytervek/osman-kebab/ (**még nincs publikálva – jóváhagyásra vár**)
**Logókoncepciók:** `logo/index.html` (5 irány, PNG-k: `logo/png/`, SVG-k: `logo/`)
**Állapot:** 2026-12-14 · `noindex, nofollow` · build nélküli statikus oldal · Motion 11.18.2 (helyben)

> Őszinte állapot: működő front-end látványterv. A rendelés **bemutató**: nem küld rendelést, SMS-t, e-mailt, nem indít fizetést, nem kér és nem tárol személyes adatot. A kosár csak a böngésző `localStorage`-ében él (`osman-kosar-v1`).

## 1. Kreatív irányok (3 → 1)
| Irány | Ötlet | Értékelés |
|---|---|---|
| A) **Nyárs és boltív** ✔ | Sötét szerkesztőségi ételdesign; az oszmán csúcsív a hero-fotó kerete, a forgó nyárs függőleges aranyvonala a vezérmotívum; csirke/borjú kapcsoló az étlaptábla két oszlopából | Kiválasztva: a márka saját jelére (nyárs) épül, a két valódi ételfotót nagyon jól kezeli, nem sablonos |
| B) Isztambuli csempe | Krém alap, Iznik-kék csempeminta, világos, napfényes | Elvetve: a brief sötét palettájától eltér, a kék idegen az ügyfél barna–arany logójától |
| C) Street food plakát | Erős tipó, ferde sávok, nagy számok | Elvetve: túl hangos, nagy betűs – a DAEKON-szabályok kerülik; „prémium” érzetet nem ad |

## 2. Designrendszer
- **Színek:** #15110E szénfekete · #D8AC69 arany · #F6EBDD krém · #85452D réz · #63432E barna (+ #1C1713 / #251E19 / #3A2F26 tónusok). Kontraszt: arany/krém a sötéten ≥ 8:1, réz a krémen ≈ 6:1.
- **Betűk:** Cormorant Garamond (címek, magyar karakterkészletre szűkítve, `fonts/*-hu.woff`) + Manrope (UI). Fraunces nincs. Mérsékelt méretek: H1 max 66 px, H2 max 46 px. Címekben lining számjegyek.
- **Motívumok:** csúcsív (`img/arch-mask.svg`, `arch-line.svg`), anatóliai nyolcágú csillag halk háttérmintaként, szaggatott étlapsorok, rombusz felsorolásjel.
- **Ritmus:** sötét hero → sötétbarna váltakozó kiemelt fogások → étlap → krém baklava-szekció → történet idővonallal → aszimmetrikus galéria → vélemények → réz színű házhozszállítás → kapcsolat.
- **Gombok:** szögletes (2 px), min. 44–50 px magas. Mobilon alsó sáv: Étlap / **Hívás** (kiemelt) / Kosár.

## 3. Mozgás (Motion, `js/app.js`)
1. Betöltés: a hero-fotó a boltívben felfelé kinyílik (clip-path, 0,9 s), a szöveg lépcsőzetesen beúszik (90 ms), a nyárs aranyvonala lefut. A H1 nem animált (LCP).
2. Görgetés: szekciófejek, sorok, galériaképek finom felúszása (inView, 0,7 s, egyszer).
3. Modalok/kosár: háttér-áttűnés + kártya felcsúszás (mobilon alulról).
4. `prefers-reduced-motion`: minden azonnal látható, nincs animáció. Nincs scroll-hijacking.

## 4. Implementált funkciók
- Sticky, görgetéskor kompakt fejléc; aktív menüpont-jelzés; mobil teljes képernyős menü.
- Étlap a `js/data/menu.js`-ből: 6 kategória, keresés (ékezetfüggetlen), kategóriaszűrő, **csirke/borjú árkapcsoló**, státuszcímkék (étlapfotó / 2026-os bejegyzés / egyeztetendő).
- Termékválasztó: hús (igazolt), köret / szósz / extrák (**demó** jelöléssel), mennyiség, megjegyzés, élő ár.
- Kosár: mennyiség, törlés, extrák és megjegyzés kiírása, részösszeg, végösszeg (ár nélküli tételek külön jelezve), localStorage-megőrzés.
- Bemutató rendelés 3 lépésben: átvételi mód → összesítés → „Ez egy bemutató rendelés. Valódi rendelés nem kerül továbbításra.”
- Galéria: 3 valódi kép + 3 jelölt fotóhely; lightbox nyilakkal, billentyűzettel (←/→/Esc), mobilon húzással, bezárás gombbal.
- Nyitvatartás-rendszer (`js/data/business.js`): heti rend, ünnepnapok, rendkívüli zárás, rendelési időablak, közlemény, Europe/Budapest. **`confirmed:false` → nincs nyitva/zárva jelzés.** A `window.OSMAN_openState()` már kész az éles használatra.
- Házhozszállítás-konfiguráció: zónák, díj, minimum, idő – most mind „egyeztetés alatt”.
- SEO: title/description, szemantikus szekciók, 1 db H1, alt szövegek, OG-kép (`img/og-osman-kebab.jpg`), faviconok (eredeti logóból), `noindex, nofollow`.

## 5. Valós vs. helyőrző tartalom
- **Valós:** név, cím, telefon, 2020, logó (eredeti, változatlan), 2 ételfotó, étlapfotó, árak az étlapfotóról, történet a 2021-es Péceli Hírek-interjúból, 2026. júliusi felújítás, 3 baklava, FB 94%/54, Google 4,5.
- **Demó / jelölt:** szószok, extrák és demóárak, köretválasztás, rajzolt illusztrációk (nyárs, tortilla, tálca, ital), fotóhelyek (belső tér, pult, nyárs), térképvázlat.
- **Nem került be:** hamburger, falafel (nem igazolt), Falatozz-link (már nem fogad rendelést), „saját fűszerezés” (a forrásban nem olvasható), vendégnevek/idézetek, strukturált értékelési adat.

## 6. Tesztek (2026-12-14, Playwright/Chromium, helyi szerver)
- `_tesztek/qa-eredmeny.json`: **55/55 OK** – 320, 360, 390, 412, 430, 768, 1024, 1440, 1920 px: nincs vízszintes túlcsordulás, konzolhiba, hibás kép, 4xx; menüpontok, szűrés, keresés, árkapcsoló, termékválasztó, árképzés ((3690+900)×2 = 9180 Ft), kosár, csökkentés, megőrzés újratöltés után, törlés, rendelési demó, Esc, lightbox, tel:/FB/IG/térkép linkek, noindex, alt, érintési felületek ≥ 44 px, alsó sáv nem takar, reduced-motion.
- Képernyőképek: `_tesztek/kepernyo-390x844*.jpg`, `768x1024`, `1440x900`, `1920x1080` (+ teljes oldal), funkcióképek (`funkcio-*.jpg`).
- **Teljesítmény** (`_tesztek/teljesitmeny.json`, Playwright-mérés – Lighthouse ebben a környezetben nem futtatható): mobil, lassú 4G (1,6 Mbps, 150 ms) + 4× CPU: **LCP ≈ 1,4 s, CLS ≈ 0,0002**, ~365 KB, 15 kérés. Asztali: LCP ≈ 0,15 s, CLS 0. A Lighthouse-pontszámot publikálás után, a GitHub Pages címen kell lemérni.
- Javított hibák a QA során: Motion „none” végértéke 0 méretűre zsugorította a modalokat; 320 px-en a bizalmi lista túllógott; toast takarta a kosár végösszegét mobilon; AVIF-méretek csökkentve (LCP 2,9 s → 1,4 s).

## 7. Később szükséges – éles rendelési rendszer
1. Ügyféladatok véglegesítése (lásd `_kutatas/ugyfeltol-bekerendo.md`), `confirmed:true` a nyitvatartásnál.
2. Backend: rendelésfogadó API (pl. a DAEKON VPS-en **külön, izolált** szolgáltatásként), adatbázis, konyhai felület (értesítés, elfogadás, becsült idő), SMS/e-mail visszaigazolás.
3. Jogi: ÁSZF, adatkezelési tájékoztató, süti-tájékoztató; GDPR szerinti adatkezelés, megőrzési idő.
4. Fizetés (ha kell): bankkártya-szolgáltató (pl. SimplePay/Barion) – csak külön döntés és szerződés után.
5. Szállítási zónák (irányítószám/térkép), díjak, minimum, rendelési időablak; telefonos rendelés megtartása.
6. Saját domain, Restaurant schema (értékelés nélkül), Google Cégprofil összekötése, indexelés engedélyezése.
7. Valódi fotózás: belső tér, pult, nyárs, pita, dürüm, baklava (a fotóhelyek cserélhetők: `PHOTOS` / `data-illu`).

## 8. Restaurant schema – tervezet (élesítéskor)
```json
{"@context":"https://schema.org","@type":"Restaurant","name":"Osman Kebab",
 "address":{"@type":"PostalAddress","streetAddress":"Rákos utca 1.","postalCode":"2119","addressLocality":"Pécel","addressCountry":"HU"},
 "telephone":"+36300953880","servesCuisine":["török","kebab","gyros"],"foundingDate":"2020",
 "sameAs":["https://www.facebook.com/Osman-Kebab-105543134655996","https://www.instagram.com/osmankebabpecel/"],
 "openingHoursSpecification":"(megerősített nyitvatartás után)","hasMenu":"(saját domain)/#etlap"}
```
Értékelési (aggregateRating) adatot nem teszünk bele.

## 9. Logókoncepciók
`logo/index.html` – 5 irány a nyárs-motívumra: 01 Nyárs-O, 02 Isztambuli pecsét, 03 Boltív, 04 Szeletelt betűkép, 05 Jelvény újrarajzolva. Mindegyikhez sötét és világos jel, fekvő változat, alkalmazási minták (kraft doboz, homlokzati tábla, zárómatrica, favicon). A weboldalon **az eredeti logó maradt**, a csere csak tulajdonosi jóváhagyás után. Végleges logónál: betűk körvonalazása, arculati kézikönyv.
