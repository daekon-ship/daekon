# Szekeres Cukrászda – látványterv

## V2 – „Kirakat” irány (2026.12.20.)
Külön változat: `v2/` (https://daekon-ship.github.io/daekon/latvanytervek/szekeres-cukraszda/v2/). A V1 változatlanul megmaradt.
- **Ötlet:** a cukrászda kirakata. Világos kavicsszürke alap (#efebe2, #e3ded2), a méregzöld a „tinta” és két mély sáv (Történet, Kapcsolat). Vékony sárgaréz vonalak. Egy betűcsalád: Jost, mérsékelt méretek.
- **Nyitókép:** a film boltíves kirakatablakban fut (gépen jobb oldalt, telefonon felül, közel négyzetes ívben, kevesebb vágással, élesebb kép). A zene-választó kis tábla az ablak alján, a hang/szünet gomb az ablak alatt. A videó- és hanglogika ugyanaz, mint a V1 20. körében (telefonon csendes indulás a választó mögött, elhalványuló töltés, finom ismétlődés).
- **Fejléc:** középen a logó, balra a menü, jobbra a telefonszám. Telefonon logó balra, telefon-ikon és menü jobbra.
- **Kínálat:** étlap-szerű, kétoszlopos lista a saját vonalas rajzokkal, bal oldalt ragadó cím és tortarendelés-telefon.
- **Történet:** méregzöld sáv, évszám-szalag (10 év), a három nemzedék egymás mellett (telefonon egymás alatt).
- **Régen:** boltíves tábla „1 gombóc 50 fillér”, az akkori ízek.
- **Kapcsolat:** zöld sáv, cím, nyitvatartás-link, telefon, útvonal, térkép kattintásra.
- Szöveg és tények: azonosak a V1-gyel (ugyanazok a források). Vélemény-kártyák: valódi szöveg nélkül nincsenek kint.
- Tesztek: videó-folyamat 10/10 (telefon, gép), funkció 8/8 (menü, görgetés, mobilsáv, térkép, horgonyok, noindex, telefonszám, külső linkek), 320–1920 px kicsúszás nélkül.

## 21. kör (2026.12.10.) – vélemény-gomb
- A „Vélemények megnyitása” gomb a Facebook-oldal főoldalára mutat (`facebook.com/szekerescukraszda/`). A `/reviews` cím a Facebook mostani oldalain gyakran „nem elérhető” üzenetet ad, főleg bejelentkezés nélkül és a mobilos alkalmazásban.
- Vélemény-kártyák: a 4/2/1 oszlopos kártyarács (`.quote`) és a sablon (HTML-megjegyzés a `#velemenyek` előtt) kész. Valódi szöveg nélkül nem töltjük fel. A Facebook-értékelések szövegét a munkakörnyezetből nem lehet elérni, és máshol sem találtunk nyilvános, névvel ellátott vélemény-szöveget. Kell: képernyőképek a Facebook-értékelésekről, és az ügyfél hozzájárulása.

## 20. kör (2026.12.09.) – telefonos videó javítása
- **Telefonon/tableten** (érintőképernyő) a film azonnal, csendben indul a „Zenével / Zene nélkül” választó mögött. Nincs hangos indítási kísérlet, ami ott sosem sikerül, csak akadást és a YouTube saját gombjait mutatta. A „Zenével” gomb vagy egy koppintás az oldalon bekapcsolja a zenét (20%), visszaugrás nélkül. Görgetés nem számít választásnak.
- **Töltés közben a film elhalványul**, így a YouTube töltésjelzője és lejátszás-gombja soha nem látszik.
- **Ismétlődés**: a 40 mp-es részlet vége előtt finoman elhalványul, visszaugrik, és újra előtűnik. Nincs látható akadás.
- Gépen a viselkedés nem változott (csak az ismétlődés lett finomabb).
- Tesztek: videó-folyamat 10/10 (telefon és gép, szimulált lejátszóval), 14/14, 18/18, qa 15/15.

## 19. kör (2026.12.09.) – rajzolt kínálat, „Régen” fagylaltos tábla
- **Saját vonalas illusztrációk** (kézzel kódolt SVG, sárgaréz vonal a zöldön, egységes 1,4-es vonalvastagság): szelet sütemény, Dani kedvence torta, fagylaltkehely, gyümölcsös tortácska (mentes), emeletes torta, kávé. Nem fotó és nem AI-kép, hanem rajz. Ha megjönnek a saját fotók, a rajzok maradhatnak ikonnak, vagy a `board__ph` fotó kerül a helyükre.
- **Kínálat**: gépen 3×2-es, tableten 2×3-as tábla vékony elválasztókkal, telefonon rajz balra, szöveg jobbra.
- **„Régen”**: fagylaltos tábla: kehely-rajz, „1 gombóc – 50 fillér”, és az akkori ízek a forrás szerint (vanília, karamell, csokoládé, banán, citrom, meggy, eper, málna, fahéj, puncs, gesztenye).
- Telefonszám sehol nem törik két sorba.
- Tesztek: 7 szélesség, 14/14, zene–videó 18/18, qa 15/15.

## 18. kör (2026.12.08.) – finomítás
- A bevezető tényei már nem ismétlik az évszám-szalagot: 1968 óta saját műhely a Bakács utcában · 1999 az év fagylaltja (vanília, karamell) · 3 nemzedék.
- Kínálati tábla telefonon: egy keret, szélesebb szöveghasáb, nagyobb betű.
- Térkép-előlap: a rajzolt utcák középen elhalványulnak, a felirat nem ül a vonalakon.
- Telefonon a lábléc a képernyő aljáig ér (nem marad kavicsszürke csík a mobilsáv alatt).
- „Ahogy ma dolgozunk”: vékonyabb vonalak, sötétebb, olvashatóbb szöveg.
- Tesztek: 14/14, zene–videó 18/18, qa 15/15.

## 17. kör (2026.12.08.) – küldés előtti minőségellenőrzés
- **Zene-választó nem takar:** a „Zenével / Zene nélkül” most kis panel a nyitókép jobb alsó sarkában (telefonon a nyitószöveg alatt). A cím, a gombok és az egész oldal közben is használható. Ha a látogató máshová kattint, a film zenével indul (20%), az Esc vagy a „Zene nélkül” némítva indítja. A 40 mp-es ismétlődés változatlan.
- **Ha a film nem indul** (YouTube tiltva, hálózati hiba, adatkímélő mód): 8 mp után a nyitókép rövidebb, nyugodt zöld felületre vált, üres sáv nélkül. **Háttérfotó helye kész:** `<div class="vbg vbg--hq" data-poster="img/nyitokep.jpg" …>` – a fotó a film alatt és helyette is látszik. Fotó még nincs: az eredeti oldalon nincs fotó (csak a logó és az EMVA-infoblokk), a Facebookot nem kerüljük meg.
- **Termékfotók helye kész:** egy kínálati tétel elejére `<img class="board__ph" src="img/kinalat/….jpg" alt="…" width="800" height="600" loading="lazy">`. Csak az ügyféltől kapott fotó kerülhet be.
- **Logó:** továbbra is az eredeti oldalról töltődik (helyben tárolni ebben a körben nem lehetett, a munkakörnyezet nem éri el a domaint). A 190 px-es PNG Retina kijelzőn kissé lágy – SVG vagy legalább 600 px széles PNG kell az ügyféltől.
- **Mentes termékek:** új tájékoztató sor: „Az összetevőkről és az allergénekről vásárlás előtt a pultnál vagy telefonon adunk tájékoztatást.” Egyeztetendő: a „cukormentes” jelölés (1924/2006/EK: legfeljebb 0,5 g cukor/100 g; különben „hozzáadott cukor nélkül”), a „gluténmentes” (828/2014/EU: legfeljebb 20 mg/kg, közös műhelyben keresztszennyeződés-kockázat), és hogy a pultnál írásos allergéntájékoztató elérhető-e (1169/2011/EU).
- **Történet:** a nemzedékeknél az évszám a kiemelt elem, a bal oszlop gépen görgetéskor a helyén marad, sötétebb és nagyobb szöveg (16 px, 1,75 sorköz, max. 62 karakter).
- **Apróságok:** 320–360 px-en a hero-gombok teljes szélesek (a telefonszám nem törik), a „3 nemzedék” nem törik, a térkép felirata nem a rajzolt vonalakon ül.
- **Tesztek:** 7 szélesség (320–1920), funkcióteszt 14/14, zene/videó-teszt 18/18 (szimulált lejátszóval), linkek, telefonszám, horgonyok ellenőrizve.

## 16. kör (2026.12.08.) – évszám-szalag, díjpecsét, hibajavítás
- **Évszám-szalag** a Történet elején: 1929, 1947, 1965, 1968, 1971, 1999, 2011, 2020, 2023, 2025 (csak a forrásokkal igazolt évek). Gépen egy sorban, tableten két sorban, telefonon függőleges lista. A vonal görgetéskor rajzolódik ki.
- **Díjpecsét** a Fagylalt tételen: „1999 · Az év fagylaltja”.
- **Görgetéses megjelenés** a kínálatnál, nemzedékeknél, a régi árnál és a mai teendőknél (Motion inView). Csökkentett mozgásnál nincs animáció; 4 mp után minden látható elem biztosan megjelenik.
- **Hibajavítás:** a 13. körben a „Mentes termékek” tétel címe elveszett, és a térkép-gombostű ikonja (főoldal és pályázati aloldal) hibás jelölést kapott. Mindhárom javítva.

## 15. kör (2026.12.08.) – a film nem indul némítva
- **1. lépés:** a lejátszó betöltés után megpróbálja rögtön hanggal indítani a filmet (20% hangerő, a 40 mp-es részlet elejétől). Ha 1,6 mp múlva hanggal szól, kész.
- **2. lépés:** ha a böngésző nem engedi (első látogatás, Firefox, Safari, iPhone), a film megáll, és a nyitóképen megjelenik a „Belépés zenével” / „Zene nélkül” választó. Kattintásra a film a részlet elejétől indul, a választott módon. Az Esc a „Zene nélkül”-lel egyenértékű.
- **Tartalék:** ha a böngésző a kattintás után sem enged hangot (pl. iPhone + YouTube-beágyazás), a film némítva fut, és a hanggombbal lehet próbálkozni. Biztos megoldás erre a saját MP4 fájl.
- Csökkentett mozgás beállításnál nincs automatikus indítás, csak a választó jelenik meg.
- Háttér: Chrome – hanggal csak felhasználói mozdulat vagy magas Media Engagement Index után; Safari – hangos lejátszáshoz mozdulat kell; Firefox – alapból tiltja a hangos automatikus lejátszást.


## 14. kör (2026.12.08.)
- **Vélemények:** jóváhagyott idézet még nincs, ezért a szekció kompakt sáv lett: „Vélemények a Facebookon” cím és „Vélemények megnyitása” gomb (facebook.com/szekerescukraszda/reviews). Az „Akik már jártak nálunk” sor kikerült, a sáv 120–135 px magas. A `#velemenyek` horgony és a 8 kártyás rács (`ol.quotes`) megmaradt, kártyák nélkül a rács rejtve van.
- **Nyitvatartás:** a „Hol talál minket?” szakaszban a cím mellett (mobilon alatta) „Nyitvatartás” blokk van, benne „Aktuális nyitvatartás” Facebook-link és a telefonszám. Megerősített nyitvatartás nincs, ezért időpont nem szerepel. Közvetlenül alatta az „Útvonaltervezés” és a „Hívás” gomb.
- **Pályázat:** új aloldal (`palyazat.html`), a lábléc alsó sorából linkelve. Tartalma a jelenlegi oldal „Pályázat” menüpontja alapján készült: kedvezményezett, felhívás és kód, projektazonosító, összeg, mérték, tervezett befejezés, a beszerzések listája, valamint az EMVA infoblokk (a régi oldalról hivatkozva, link: agriculture.ec.europa.eu). Az aloldal is `noindex`.
- **Az infoblokk elhelyezése:** a projekt dokumentumait (támogatói okirat, tájékoztatási kötelezettségek) nem láttuk. A régi oldalon az infoblokk a főoldalon, a menü alatt jelenik meg. Élesítés előtt a tulajdonossal ellenőrizni kell, hogy a főoldalon is kötelező-e kitenni.
- **Ellenőrzés:** 390 és 1440 px. A Vélemények menüpont a szekcióhoz ugrik, az aloldalról is. A Pályázat link az aloldalra visz. A Facebook-, telefon- és útvonaltervező-linkek célja helyes. A 15 nézet hibátlan, JS-hiba 0, funkcionális teszt 14/14.


## 13. kör (2026.12.07.) – „Vendégeink mondták”
- **Új vélemény-szekció:** cím „Vendégeink mondták”, alcím „Akik már jártak nálunk.”, alul „További vélemények a Facebookon” gomb. A vélemények saját HTML-tartalomként jelennek meg: nincs Facebook-szkript, süti vagy bejelentkezés, így inkognitóban és reklámblokkolóval is működik.
- **Rács:** gépen 4×2, tableten 2×4, telefonon 1×8. Nincs carousel, az egy sorban lévő kártyák egyforma magasak. A rácsot 8 tesztkártyával 320–1920 px-en ellenőriztem (a tesztadat nem került fel).
- **Kártya:** bézs kavicsszürke alap, méregzöld szöveg, finom sárgaréz keret, nagy halvány „ idézőjel, név és dátum, Facebook-ikon és link, visszafogott hover.
- **Tartalom:** **a 8 valódi Facebook-vélemény még NINCS benne.** A Facebook-oldal ebből a környezetből nem olvasható, kitalált véleményt pedig nem teszünk ki. A lista (`<ol class="quotes">`) üres, és ilyenkor a rács rejtve marad. A kártyasablon az `index.html`-ben, a szekció előtti megjegyzésben van.
- **Szöveg:** „Több mint hat évtized, három nemzedék”; „2020 óta a család a Szekeres Finomságok Kft. keretében működteti a cukrászdát”; „Saját receptek” általános, nem igazolt állítás nélkül; a mentes termékeknél az aktuális kínálatról telefonon kell érdeklődni (kattintható szám).

### Bekérendő a vélemény-szekcióhoz
8 Facebook-ajánlás szövege változtatás nélkül (pl. képernyőkép vagy bemásolt szöveg), a dátumuk és a hivatkozásuk. A szerzők nevét csak hozzájárulással tesszük ki, különben „Facebook-vendég” felirat áll a kártyán. Csillagos értékelést nem adunk hozzá.

### Ügyféljóváhagyásra jelölt alapanyag-állítások (PBKIK 2020-as interjúból)
Közeli tehenészetből hozott nyers tej, saját verésű tejszínhab, csak vaj, friss tojás (tojáspor soha), főzött gyümölcsfagylalt. Ezek sajtóforrásból származnak, élesítés előtt a tulajdonosnak meg kell erősítenie őket.


## 12. kör (2026.12.06.)
- **Mobil (álló):** a film 16:10-es sávban, teljes szélességben jelenik meg, minimálisan kivágva (eddig az álló képernyőre nagyítva kb. 3,5–4-szeresen kellett kivágni, ezért volt homályos). A szöveg a film alatt, zöld alapon áll.
- **Akadás:** a lejátszó gépen 2× helyett 1,5×-es méretben renderel, mobilon normál méretben. A `vq=hd2160` kérést kivettem, és a film már nem vár a HD-minőségre, 0,3 mp után feltűnik.
- **Gép:** a hangikon mellé halvány „Kattintson a zenéért” felirat került. Hangos automatikus indítást a böngészők nem engednek, a zene az első kattintásra vagy billentyűre indul.
- **Lábléc:** a pályázati szöveg kikerült. Élesítéskor az EMVA-infoblokk megjelenítési kötelezettségét a pályázati dokumentáció alapján ellenőrizni kell.


## 11. kör (2026.12.06.) – zene ki/be görgetés közben
- **Hangerő:** 35% helyett 20% (`VOL`).
- **Mobil:** a „Hívás / Útvonal” sáv kapott egy harmadik, kis hangszóró gombot (56 px széles).
- **Gép:** lefelé görgetve a jobb alsó sarokban megjelenik egy 42 px-es kerek hanggomb.
- **Közös állapot:** a sáv gombja, a sarokgomb és a videón lévő ikon együtt vált. A gombok csak akkor jelennek meg, ha a film lejátszója betöltött.


## 10. kör (2026.12.06.) – véglegesítés és minőségellenőrzés
**Visszaállítás:** a módosítások előtti állapot a `backup/szekeres-2026-12-06` ágon (commit f194aaa) és a gitelőzményekben van meg.

### Módosítások
- **Tények:** az alapítás 1965, az 1947 Szekeres Károly szakmai kezdete. Ez a kettő mostantól külön szerepel: a hero „Mohács, 1965 óta”, a lábléc „1965 óta”, a JSON-LD-ben `foundingDate: 1965`.
- **Kínálat:** a pultkártyán hat tétel van, valódi forrásokból:
  - kedvenc régi sütemények (keleti csemege, lúdláb, párizsi csúcs);
  - Dani kedvence (főzött vaníliakrém, karamellás piskóta, eperpüré);
  - a vanília- és a karamellfagylalt, amellyel 1999-ben megnyerték az év fagylaltja versenyt;
  - mentes termékek (gluténmentes, laktózmentes, tejmentes, tejfehérje-mentes, cukormentes);
  - alkalmi torta és rendezvény;
  - kávé a 2025-ben megújult vendégtérben.
- **Történet:**
  - Attila és a felesége nyugdíjasként is segítenek.
  - Dániel kétszer járt fagylaltegyetemre.
  - 2025-ben megújult a vendégtér (világos színek, natúr fa, sötétzöld részletek), közben a busójárásra elvitelre kinyitottak.
  - A 60. évfordulót élő zenével ünnepelték, az épületen emléktábla van.
  - „Régi kollégák”: van, aki 30 éve dolgozik ott; a tanulók gyakran maradnak.
- **Kapcsolat:** „a buszpályaudvarral szemben”.
- **SEO:** új title és description, többszörös schema-típus, `areaServed`.
- **Videó:** `onError` ág (letiltott vagy hibás beágyazásnál a zöld háttér marad, a vezérlők eltűnnek). Fekvő mobilon a nyitókép kitölti a képernyőt, a hosszabb bevezető szöveg elrejtve.
- **Akadálymentesség:** a fejléc telefonlinkje legalább 40 px magas lett (érintési felület).

### Források (2026.12.06-án ellenőrizve)
- PBKIK 2025.10.07., „60 éves a mohácsi Szekeres cukrászda”: mentes termékek; keleti csemege, lúdláb, párizsi csúcs; fagylaltegyetem; a nyugdíjas szülők szerepe; 60. évforduló élő zenével, emléktábla; 30 éve ott dolgozó kolléga; változatlan alapreceptek.
- Coninvest 2025.04.26., „Családi örökség, Dani kedvence, busójelmez és megújuló design”: a buszpályaudvarral szemben; mindig van családtag a pultnál; vendégtér-felújítás (Nagy Veronika); 1999-es „Az év fagylaltja” vanília- és karamellfagylalttal; Dani kedvence leírása; nyitás elvitelre a busójárás idejére.
- BAMA 2022.02., PBKIK 2020.03., utazzitthon.hu, Mohácsi Újság 2025.09., cégnyilvántartás: lásd a 9. kört.

### Ügyféllel tisztázandó (ellentmondó vagy hiányzó adat)
1. Nyitvatartás. A források ellentmondanak egymásnak (K–V 9–17; H–Cs 9–18; K–V 9–12 és 13–21; 9–19), ezért az oldalon nincs feltüntetve.
2. A 60. évforduló időtartama: a Mohácsi Újság szerint szeptember 19–21., a PBKIK szerint öt napos rendezvénysorozat volt.
3. 1965 (a cukrászda megnyitása) vagy 1966 (magánkisiparos) – az utazzitthon.hu 1966-ot ír.
4. Az 1999-es verseny pontos neve és szervezője.
5. Ki adta a „Dani kedvence” nevet (a cikk szövegéből ez nem derül ki egyértelműen).
6. A második nemzedék pontos szerepe: ifj. Károly, illetve hogy Gábor dolgozik-e még a cukrászdában.
7. A logó vektoros fájlja, saját fotók, archív családi fotók, a film eredeti MP4 fájlja.
8. 3–8 kiválasztott Facebook-ajánlás, a szerzők hozzájárulásával. Addig csak a hivatkozás szerepel az oldalon.

### Tesztek (Playwright, Chromium, helyi szerver, külső kérések tiltva)
- 15 nézet: 320, 360, 375, 390, 412, 430, 768, 1024, 1280, 1366, 1440, 1920, 2560 px, valamint fekvő 844×390 és 932×430. Mindegyiken 0 vízszintes túlcsordulás, 0 JS-hiba, 0 sikertelen helyi kérés, 0 alt nélküli kép, 0 hibás belső horgony, és a nyitókép gombjai látszanak.
- A h1 27–37 px, a h2 21–26 px, a legkisebb betű 12 px (lábléc, jogi szöveg).
- Billentyűzet: a Tab sorrend logikus, a fókuszkeret mindenhol látszik.
- Kontraszt (WCAG AA): minden szövegpár legalább 4,8:1, a legrosszabb a térkép-tipp (4,81).
- Funkcionális teszt: 14/14.
- Labormérés, 390 px, külső kérések nélkül: LCP 60 ms, CLS 0,0016, ~145 kB helyi átvitel. **Ez nem Lighthouse-eredmény**: a Lighthouse ebben a környezetben nem érhető el (nincs telepítve, és a hálózat zárt). A YouTube-lejátszás, a hang és a térkép itt nem tesztelhető, ezek valódi böngészőben ellenőrizendők.

### Fennmaradó korlátok
- A film YouTube-beágyazás. A felbontást és a hangot a YouTube szabja meg, iPhone-on a hang bekapcsolása bizonytalan. Saját MP4 fájllal ez megoldódik.
- Nincs saját fotó, így nincs tartalék háttérkép sem. Ha a videó nem tölt be, sötétzöld háttér marad.
- A logó külső hivatkozás az ügyfél régi oldaláról.


## 9. kör (2026.12.04. este) – a család története, levegősebb oldal
- A Történet szekció most három nemzedéken vezet végig, és megvan benne a „Régen” blokk (50 filléres gombóc, 15 féle fagylalt) és az „Ahogy ma dolgozunk” rész is. A térközök újra nagyobbak.
- Források (ügyféllel ellenőrizendő):
  - BAMA, 2022.02. „Már a harmadik generáció keveri a krémest…”: id. Szekeres Károly (1929–2011), negyedik kérelemre kapott iparengedélyt; 1968 Zalka Máté (ma Bakács) utcai cukrászda, ma műhely; fiai ifj. Károly és Attila; unokák Attila és Dániel; 15 fagylaltíz, 50 filléres gombóc, kézzel írt receptek.
  - PBKIK, 2020.03. „Már az unoka vezeti a céget”: a cukrászdát 1965-ben nyitotta meg id. Szekeres Károly; Dániel vezeti; az édesanyja kb. 40 éve dolgozik a napi munkában; tanulmányai, svájci és ausztriai munka; közeli tehenészetből hozott nyers tej, saját tejszínhab, csak vaj, friss tojás, főzött gyümölcsfagylalt; vendégek Pécsről, Bajáról és Horvátországból.
  - utazzitthon.hu: 1947 óta cukrász; ifj. Károly 1965-től, Attila 1971-től cukrász; ifj. Károly fia, Gábor szintén cukrász.
  - Mohácsi Újság, 2025.09.: 60. évforduló, ünneplés 2025. szeptember 19–21.; „az egykor gyerekként vásárlók ma unokáikkal járnak vissza”.
  - Cégnyilvántartás: Szekeres Finomságok Kft., alapítva 2020.01.15.


## 8. kör (2026.12.04. este)
- A film hangja halkabb: 35%-os hangerőn szól (`VOL` a `js/main.js`-ben). A nagy hanggomb és a „Koppintson…” felirat kikerült. Helyettük két kis, kerek ikongomb van a film jobb alsó sarkában (mobilon a jobb felsőben): hang be/ki és szünet/lejátszás. A hang továbbra is az első koppintásra vagy kattintásra indul.
- A nyitókép gombjai: „Mit talál nálunk” és a telefonszám.
- Telefonon és gépen is tömörebb lett: kisebb térközök a szekciók között, tömörebb pultkártya, évszámos lista és véleménysáv.


## 7. kör (2026.12.04.) – a film csak a kezdőlapon, hanggal
- A film csak a nyitóképen van, teljes képernyőn. (2026.12.04. délután: visszaállítva az előző változatra, a film 6%-ánál kezdődő, 40 mp-es részlet ismétlődik, benne a film vágásaival.) A többi filmes blokk (kínálat melletti kocka, műhely-sáv, történet-csík, külön film szekció és ablak) kikerült.
- **Hang:** a böngészők nem engedik a hangos automatikus indítást, ezért a film némítva indul. A látogató első koppintására, kattintására vagy billentyűjére bekapcsol a hang, és amíg szól, görgetés közben is szól tovább. A „Hang be/ki” gomb és a „Film megállítása” gomb a nyitóképen van. Felül egy rövid jelzés látszik: „Koppintson bárhová, és szól a film hangja”.
- Csökkentett mozgás beállításnál a film nem indul magától, csak a gombra. Adatkímélő módban a gomb a YouTube-on nyitja meg a filmet.


## 6. kör (2026.12.03. este) – a film végig az oldalon
- A cukrászda saját filmje („Szekeres Cukrászda 60 Aftermovie 4K”, YouTube BLIJmcK_5Ms) öt helyen fut, némítva, mindenhol más részlettel. A részlet a film hosszának arányában indul (6%, 32%, 44%, 55%, 78%), 14 másodpercig megy, aztán elölről kezdődik (YouTube IFrame API, youtube-nocookie). Helyek: teljes képernyős nyitókép, a pultkártya melletti kocka, a teljes szélességű műhely-sáv, a történet alatti csík és a teljes film előnézete.
- A lejátszók csak akkor töltődnek be, ha a blokk a képernyő közelébe ér, és képernyőn kívül szünetelnek. Van „Videók megállítása” gomb. Csökkentett mozgás vagy adatkímélő mód esetén nincs háttérvideó. Borítóképet sehol nem használunk, ezért a gyerekes YouTube-borítókép sem jelenik meg.
- „A teljes film hanggal” gomb a nyitóképen és a film szekcióban is ott van, és teljes képernyős ablakban nyitja meg a filmet.
- A napellenző és a rajzolt kirakat kikerült. A fejléc világos, hogy a logó látsszon.
- Javítandó, ha meglesz a film: a részletek időpontjait érdemes kézzel kiválasztani a legszebb jelenetekre. Erre a `data-yt` értéke (arány) vagy másodpercre átírt kód szolgál.


## 5. kör (2026.12.03. este) – letisztultabb, prémiumabb újraterv
- **Koncepció:** a cukrászda kirakata. A fejléc alatt méregzöld–kavicsszürke csíkos napellenző fut, csipkés éllel. Alatta középre zárt cégtábla („Szekeres Cukrászda”, „Mohács, 1947 óta”). Ez alatt egy keretes kirakatablak áll, benne a cukrászda saját filmje, ami csak kattintásra indul, előkép nélkül.
- **Kínálat:** méregzöld pultkártya kettős sárgaréz vonallal, négy tétellel, rajzok nélkül.
- **Kivettem:** minden rajzolt illusztrációt, a 01–04 számozást, a nyilakat, a nagybetűs címkéket, a szóra szabott színkiemeléseket és a 8 üres véleménykártyát. A vélemények helyén egyetlen Facebook-sáv áll, amíg nincsenek jóváhagyott vélemények.
- **Mozgás (Motion):** egyetlen összehangolt nyitómozdulat: lehúzzák a napellenzőt, megjelenik a cégtábla, feltűnik a kirakat. Görgetésre nincs effekt.
- **Ellenőrzés:** 320–1920 px, túlcsordulás nincs, JS-hiba 0, funkcionális teszt 18/18.


## 4. kör (2026.12.03.) – szövegek
- Minden szöveget átírtam egyszerű, konkrét magyarra. A „három generáció, három réteg” koncepciószöveg, a rétegfeliratok és a történet melletti tortás grafika kikerült.
- A nyitókép címe: „Szekeres Cukrászda 1947 óta”. A bizalmi sávban: 1947, 61 éve, ~15 féle fagylalt, saját műhely.
- Csak ellenőrzött tény szerepel. A „61 év” és a „harmadik generáció” az ügyfél telefonos közléséből származik.

## 3. kör (2026.12.03.)
- **Betű:** egyetlen család, a **Jost** (helyben). Nincs változatválasztó. A dőlt kiemelések helyett álló, méregzöld kiemelés van.
- A „saját fotó helye” feliratok, az „egyeztetendő” jelölések és a jelöléskapcsoló kikerültek az oldalról. A nyitott kérdések csak ebben a dokumentumban vannak.
- **Galéria:** rejtve (`hidden`), a menüből is kikerült. Valódi fotók érkezésekor kapcsolható vissza (`GALLERY` tömb a `js/main.js`-ben).
- A nyitvatartás helyén most semleges szöveg áll („érdeklődjön telefonon / Facebookon”), amíg az ügyfél meg nem adja a pontos időpontokat.
- **Vélemények:** a 8 kártya semleges, szöveg nélküli előkészített hely. Kitalált vélemény nincs benne. A valódi, jóváhagyott Facebook-ajánlások még kellenek.

## 2. kör (2026.12.03.) – visszajelzés alapján
- **Kép:** a YouTube-borítókép (gyermek látható rajta) mindenhonnan kikerült: hero, film-előkép, galéria, og:image. A nyitóképen nincs háttérvideó. A film a saját szekciójában, kattintásra indul.
- **Színek:** az ügyfél arculati színei (telefonos egyeztetés): **bézs kavicsszürke** (≈ RAL 7032, `#b5b0a1`) és **sötét méregzöld** (`#1f3a2d`), krémfehér alappal (≈ RAL 9001). A pontos RAL-kódok megerősítendők.
- **Betű:** a Playfair és a Manrope kikerült. Három olvasható változat közül lehet választani a jobb alsó „Betű A/B/C” kapcsolóval vagy a `?v=a|b|c` paraméterrel: A = Libre Baskerville + DM Sans (alap), B = Young Serif + Figtree, C = Brygada 1918 + Hanken Grotesk.
- **Nyitókép:** világos osztott elrendezés. Jobbra egy boltíves „kirakatban” rajzolt háromrétegű torta épül fel rétegenként (Motion), a rétegek a három generációt jelölik.
- **Tortarendelés kivéve:** egyszerű bemutatkozó oldal lett. Ahol tortarendelés gomb volt, ott most hívás, illetve mobilon a „Hívás / Útvonal” sáv.
- **Új tény:** az ügyfél szerint a cukrászda 61 éves (ez összhangban van az 1965-ös láblécévvel), és háromgenerációs.
- **Kért anyag:** az ügyfél szerint fotókból kell építkezni (a film és a cukrászda belső tere). A film képkockáihoz és fotóihoz hozzáférés kell: a videófájl vagy a fotók.
- Teszt: 7 szélességen 0 túlcsordulás, 0 JS-hiba, funkcionális teszt 26/26.

---

# 1. kör (2026.12.03.)

**Élő előnézet:** https://daekon-ship.github.io/daekon/latvanytervek/szekeres-cukraszda/
**Ügyfél:** Szekeres Cukrászda (Szekeres Finomságok Kft.), 7700 Mohács, Dózsa György u. 2., +36 20 505 8077
**Állapot:** zárt bemutató, `noindex, nofollow`, az ügyfél jelenlegi oldala és domainje érintetlen. Az ügyfél nem kapott automatikus üzenetet.

## 1. Elemzés

- **Iparág, közönség:** helyi családok (ünnepi torták), visszatérő mohácsi vendégek (sütemény, kávé), nyári fagylaltozók és a Mohácsra látogató turisták (Busójárás, Mohács 500). A közönség mobilról keres: „cukrászda Mohács”, „tortarendelés Mohács”.
- **Erősségek:** 1947-ig visszanyúló családi hagyomány, három generáció, saját 4K-s film, aktív Facebook/Instagram.
- **A jelenlegi oldal gyengéi:** egyetlen termékfotó sincs rajta, nem jelenik meg rajta nyitvatartás, nincs tortarendelés, és a vélemények sem látszanak. A videó automatikusan, vezérlőkkel indul.

### Ellenőrzött tények (forrás)
| Tény | Forrás |
|---|---|
| 1947, alapító: Szekeres Károly, három generáció | szekerescukraszda.com főoldal, /cukraszat |
| A fagylaltból naponta átlagosan ~15 íz van, a gyümölcsösök szezonálisak | /cukraszat |
| Torták és sütemények egész évben, egyedi torták családi eseményekre és nagyobb összejövetelekre, kávékülönlegességek | /cukraszat |
| Értékek: hagyomány, minőség, fejlődés, emberség; „a múlt tisztelete” | /cukraszat |
| Tervek: helyi alapanyagok, műhelyfelújítás, ifjúsági foglalkozások | /tortenelem |
| Pályázat: 3301385621, 15 847 372 Ft (50%), VP3-4.2.1-4.2.2-1-21, tervezett befejezés 2023.08.31. | /pályázat |
| Cím, telefon, Facebook, Instagram, térképbeágyazás | /kapcsolat |
| Videó: „Szekeres Cukrászda 60 Aftermovie 4K” (BLIJmcK_5Ms), a cukrászda saját csatornáján, beágyazható | YouTube oEmbed |
| Cégnév, tulajdonosok: Szekeres Attila János, Szekeres Attila Jánosné, Szekeres Dániel Viktor | companywall.hu (cégadat) |

### Nem ellenőrizhető / bekérendő
Lásd lent a 8. pontot.

## 2. Három kreatív irány és a választás

1. **„Cukrászkönyv”**: krémszínű papír, csokoládébarna tinta, számozott fejezetek, mint egy régi cukrász receptfüzetében. *Kritika:* elegáns, de sok szöveggel könnyen „múzeumi” lesz, és a videónak nem ad szerepet.
2. **„Kirakat”**: sötét, filmszerű éjszakai kirakat, megvilágított vitrin. *Kritika:* erős első benyomást kelt, de fotók nélkül üres, a sötét felület pedig nem családias.
3. **„Rétegek”** (*ezt választottam*): a három generációt egy torta három rétege jeleníti meg. A nyitóképen a film fut egy aranyszegélyes „tortadoboz-keretben”, az oldal többi része világos papír- és csokoládétónusú. A Történet szekcióban görgetésre rétegről rétegre telik meg a rajzolt tortametszet. *Miért:* a koncepció a cukrászat saját nyelvén mondja el a családi történetet, a filmre épít (ez a legerősebb valódi anyag), és fotók nélkül is méltósággal kezeli a hiányzó képeket.

## 3. Felépítés

Fejléc (függő krémcímkében a logó, menü, Facebook, telefon) → **Hero** (némított háttérfilm, leállítható) → Bizalmi sáv → **Kínálat** (4 tétel, aszimmetrikus elrendezésben) → **Történet** („Rétegek”, idővonallal) → **Bemutatkozó film** (kattintásra hanggal) → **Vélemények** (8 kártya) → **Tortarendelés** (demó) → **Galéria** (szűrő, nagyítás) + Facebook-követés → **Kapcsolat** (útvonaltervezés, nyitvatartás, kattintásra betöltődő térkép) → Lábléc (pályázati blokk).
Mobilon alul rögzített „Hívás / Tortarendelés” sáv látszik a hero után, a test alján hagyott hellyel, hogy semmit ne takarjon. A **Jelölések** kapcsolóval (jobbra lent) bemutatáskor elrejthetők a „saját fotó helye” és „egyeztetendő” jelölések.

## 4. Arculat

- **Színek:** krém `#f8f2e8`, papír `#f0e6d6`, bézs `#e3d3ba`, csokoládé `#2b1a11` / `#43291c`, kakaó `#6e4b37`. Az arany `#a8834a` csak vonalra kerül; arany szövegnek krém alapon `#7d5f2f`, sötét alapon `#d9bd8a` (AA). Kiemelésnek meggy `#8a2e28`, takarékosan.
  ⚠ Az eredeti logó színeit nem tudtam mintavételezni (a logó csak az ügyfél szerveréről hivatkozott, letöltése nem volt elérhető). A paletta a brief szerinti krém–csokoládé–bézs–arany irány. A logó vektoros változata alapján finomítandó.
- **Betűk:** Playfair Display (címek, dőlt kiemelésekkel) és Manrope (szöveg), helyben, woff2-ben. Fraunces nincs. A méretek mérsékeltek: a H1 legfeljebb 3,6 rem, a H2 legfeljebb 2,6 rem.
- **Térközök:** a szekciók között `clamp(84px, 10vw, 148px)`, a konténer 1240 px, oldalt `clamp(20px, 5vw, 56px)`.
- **Komponensek:** címkelogó, „plate” kínálatkártyák (négyféle elrendezés), rétegtorta-SVG, idővonal-fejezet, értéktábla, véleménykártya, chip-választó, fájlfeltöltő előnézettel, lightbox, térképhomlokzat.

## 5. Mozgás (Motion 11.18.2, helyben: `js/vendor/`)

| Mi | Kiváltó | Átadás |
|---|---|---|
| A hero szövegei 0,12 s-os lépcsővel úsznak be, a keret finoman ráközelít, a borítókép lassan zoomol | betöltés | – |
| Hero-tartalom parallaxis (−60 px, halványul) | görgetés | a bizalmi sáv tiszta lapként érkezik |
| A háttérvideó áttűnése | 1,2 s-mal a betöltés után, a YouTube-feliratok eltűnésekor | képernyőn kívül szünetel |
| Kínálati kártyák, szekciófejek, vélemények, galéria | beúszás nézetbe kerüléskor (inView) | – |
| A torta rétegei fejezetenként telnek meg, a felirat cserélődik | görgetés (IntersectionObserver) | – |
| Galériaszűrés, lightbox, demó-visszaigazolás | kattintás | – |

`prefers-reduced-motion` esetén nincs animáció és nincs háttérvideó (csak borítókép). Takarékos adatforgalmi módban (Save-Data) sincs háttérvideó. Nincs töltőképernyő, és a görgetést sem téríti el semmi.

## 6. Adatvédelem, technika

- A háttérvideó a `youtube-nocookie.com` címről jön, némítva, ismétlődve, vezérlők nélkül, és megállítható. A bemutatkozó film és a Google Térkép csak kattintásra töltődik be.
- Az űrlap semmit nem küld el (`preventDefault`). A feltöltött kép csak helyi előnézet.
- Az egész JavaScript egyetlen `main.js` (kb. 19 kB, tömörítetlenül) plusz a Motion. Nincs keretrendszer.
- Strukturált adat: `Bakery` JSON-LD valós adatokkal (cím, telefon, koordináták, alapítás, sameAs). OG-címkék is vannak.
- Hozzáférés-védelem: a GitHub Pages valódi jelszavas védelmet nem ad. Ezért `noindex` van rajta, a link nincs sehol közzétéve, és a gyűjtőlista is noindex. Ha szigorúbb védelem kell, a VPS-en külön, Basic Auth-os aldomainre tehető.

## 7. Tesztelés (Playwright, Chromium)

- Szélességek: 320, 360, 390, 768, 1024, 1440, 1920 px. **Vízszintes túlcsordulás: 0, JS-hiba: 0** minden méreten.
- Funkcionális teszt: **32/32 OK** (390 és 1440 px). Ellenőrzött elemek: belső hivatkozások, 7 Facebook-link, 8 véleménykártya, mobilmenü nyitás/zárás, galériaszűrő, lightbox (nyilak, Esc, érintéses lapozás), az űrlap hibajelzése és demó-visszaigazolása, térkép- és filmbetöltés, jelöléskapcsoló, telefonlinkek, noindex.
- Két vizuális javítási kör készült. Javítva: rejtett előnézeti kép, átfedő idézőjel a véleménykártyán, galéria-hézag (10 elem), mobilos jelölésfeliratok, a jelöléskapcsoló helye, Motion `inView` hiba.
- **Korlát:** a tesztkörnyezetből külső szerver nem érhető el, ezért a logó, a videó és a YouTube-borítókép a képernyőképeken a beépített tartalékkal (szöveges logó, rajzolt kép) jelent meg. Élőben, böngészőben ezek betöltődnek. Lighthouse-mérést itt nem tudtam futtatni. Élesítés előtt a publikált oldalon kell mérni (cél: Performance ≥ 90, Accessibility ≥ 95, Best Practices ≥ 95, CLS ≤ 0,1, LCP ≤ 2,5 s).

## 8. Az ügyféltől bekérendő

1. **Logó** vektorosan (SVG/PDF) vagy legalább 1000 px-es PNG-ben, átlátszó háttérrel.
2. **Fotók:** torták, sütemények, fagylalt, kávé, belső és külső tér, a műhely, családi és archív képek. A galéria és a kínálat képhelyei a `GALLERY` tömbben (`js/main.js`) és a `.photo-slot` elemekben egy `src` megadásával cserélhetők.
3. **Történet:** 1947 Szekeres Károly pályakezdése vagy az első műhely éve? Mit jelöl az oldal láblécében szereplő 1965 (a mai üzlet megnyitását)? A második és harmadik generáció nevei, évszámai, szerepei.
4. **Nyitvatartás** (szezonális bontással, ha van) és nyilvános **e-mail-cím**.
5. **Facebook-vélemények:** 8 kiválasztott ajánlás szövege, a szerzők hozzájárulása a név megjelenítéséhez, valamint az aktuális ajánlási arány és értékelésszám, amit közösen ellenőrzünk. Addig a kártyák „Nem publikált” jelöléssel szerepelnek, kitalált tartalom nélkül.
6. **Termékkör:** készítenek-e esküvői tortát és rendezvényi süteménycsomagot, és mi a pontos kávékínálat?
7. **Tortarendelés:** rendelési határidő, választható ízek, allergénadatok, árak, átvétel, hova érkezzen az érdeklődés (e-mail, telefon), adatkezelési tájékoztató.
8. Hozzájárulás a „Szekeres Cukrászda 60” film háttérvideóként való használatához (a csatorna a cukrászdáé).

## 9. Fejlesztői átadás

- Nincs szükség GSAP-re, Three.js-re vagy WebGL-re. A Motion elég. React Bits/HorizonX-komponens nincs benne, és nem is kell hozzá.
- Élesítéskor: a képek WebP és AVIF formátumban, `srcset`-tel. A logó helyi fájlként. Az EMVA-infoblokk és a pályázati aloldal változatlan tartalommal kerül át. Az űrlaphoz szerveroldali végpont kell (PHP vagy e-mail-továbbítás), spamvédelemmel. SEO-migráció: `SEO-TERV.md`.
