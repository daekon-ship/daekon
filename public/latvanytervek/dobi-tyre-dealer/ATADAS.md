# V6.0 javítás 2 – villarajz törölve
Roland kérésére az animált villarajz lekerült a főoldalról és a Termékek oldalról. A villa kártyája világosszürke szövegtábla (kék felső sáv), amíg nem érkezik valódi villafotó; ekkor egyszerűen `<figure class="kat__kep">` kerül az elejére, és a `kat--kepnelkul` osztály törölhető.

# V6.0 javítás – nyitóblokk fotó nélkül
Roland: a kék csík a gumin rossz, a lenti (közeli) gumikép alig látszik – a nyitóképet tegyem a lenti kép helyére, a nyitóblokkba ne kerüljön kép.
- A nyitóblokk csak szöveg (kék–ezüst vonalpár, cím, alcím, gombok) + a sötét szalag; ferde sávok sehol.
- A gumi kártyán a teljes jelenet (két gumi a gépen) látszik 4:3-ban; a homályos futófelület-kivágás törölve. Így minden fotó egyszer szerepel a főoldalon.

# V6.0 (2026.12.04.) – ügyfélnek küldhető változat
Roland briefje: karakteresebb ipari nyitóblokk, eredeti fotók megfelelő kivágással, a névjegy színei és motívumai következetesen, egységes három termékkategória, igényes megoldás a hiányzó villafotóra, verziólinkek nélkül, teljes szövegezés (megadott címek és termékszövegek), rövidebb GYIK és tanácsok, webshop említése sehol.
A V5.3 mentése: `v5/`.

## Mi változott
- **Nyitóblokk:** bal oldalt a megadott főcím és alcím, jobb oldalt a gumis fotó kivágva (a két gumi és a váz), a névjegy ferde vágásával; a kép sarkában a névjegy kék–ezüst ferde sávjai. Alatta sötét szalag (a névjegy szövegsávja) a 4 tevékenységgel, horgonylinkként. Cégadat nincs a nyitóblokkban (csak a láblécben).
- **Termékek:** három egyforma kártya (4:3 kép, alul kék–ezüst sáv, sorszám, cím, megadott szöveg, „Ajánlatkéréshez:” egy sor, két link). Gumi: futófelület-részlet; ülés: beszerelt ülés kivágva. **Villa:** nincs hamis fotó és nincs üres doboz – grafit alapon vonalas méretrajz (hossz, vastagság, rögzítés), ami a szöveget is alátámasztja. Valódi villafotó érkezése után egyszerűen cserélhető `<img>`-re.
- **Vizsgálatok:** sötét grafit sáv, a megadott mondattal és a három vizsgálattal.
- **Csere jelei:** termékenként 2 rövid pont. **Bemutatkozás:** a megadott szöveg + Dobi Dávid névvel és telefonnal. **GYIK:** 4 rövid kérdés.
- **Ajánlatkérés:** telefon és e-mail nagy, kattintható csempén, mellette a bemutató űrlap.
- **Termékek oldal:** a megadott termékszövegek, rövid adatlisták, e-mail-sablonos ajánlatkérő gombok, 3 lépéses menet.
- Verziólinkek eltávolítva (a mentések elérhetők maradnak a mappákban, de semmi nem hivatkozik rájuk).
- Minden webshop-/kosár-említés törölve (főoldal, GYIK, impresszum).
- A CSS-t egy fájlba újraírtam (a V5 javítórétegei nélkül); a JS-ből kikerült a menü- és galéria-kód.

## Arculat (tokenek)
- Kék `#0B5EAC` (hover `#094D8E`), tinta `#121316`, grafit `#1C1E22`, ezüst `#BCBDC1`, papír `#F4F4F2`.
- Motívumok: kék + ezüst vonalpár a címek felett, ferde sávok a nyitófotón, kék–ezüst sáv a kártyaképek alján és a lábléc tetején, sötét szalag.
- Betű: Archivo (változó, helyben). H1 1,6–2,25 rem, 88% szélesség; H2 1,3–1,6 rem; törzs 15,5 px. Nincs óriás betű.
- Térközök: szekció 56–96 px, tartalomszélesség 1160 px, oldalmargó 20–48 px.

## Reszponzív
- ≤860 px: egyoszlopos nyitóblokk (szöveg → fotó ferde felső vágással → 2×2 szalag), fejléc logó + „Ajánlat” + hívás ikon, alsó hívássáv (az ajánlatkérő résznél és a láblécnél elrejtve).
- 600–900 px: termékkártyák 2 oszlopban. ≥900 px: 3 oszlop.

## Mozgás (Motion 11.18.2, helyben)
- Betöltés: nyitószöveg lépcsőzetesen (0,6 s), a fotó halványan beúszik enyhe nagyításból, a ferde sávok becsúsznak, majd a szalag elemei.
- Görgetés: szakaszok egyszeri felúszása (16 px), a villarajz vonalai „megrajzolódnak”.
- Csökkentett mozgásnál, Motion nélkül vagy ha a `dobi.js` hibás/nem tölt be, minden azonnal látszik (a fejléc-szkript 2,5 s után leveszi az `anim` osztályt, ha a `window.dobiKesz` jelzés nincs meg).

## Bemutató űrlap – biztonság
- A mezőknek nincs `name` attribútuma, így a böngésző semmilyen adatot nem tud továbbítani.
- Inline `onsubmit="return false;"`: a beküldést akkor is megállítja, ha a `dobi.js` hibás vagy blokkolt (tesztelve: 0 kérés).
- Teljesen kikapcsolt JS mellett a gomb az oldalt újratölti (`?#kapcsolat`), adat nélkül (tesztelve).
- Élesítéskor: `name` attribútumok vissza, valódi küldés (pl. PHP mail / űrlapszolgáltatás), spamvédelem, adatkezelési szöveg véglegesítése.

## Tesztek (Playwright, Chromium, 2026.12.04.)
- 4 oldal × 6 szélesség (320, 390, 768, 1024, 1440, 1920): vízszintes túlcsordulás 0, kilógó elem 0, konzolhiba 0, sikertelen kérés 0, minden kép betöltött, nem maradt rejtett elem.
- Funkció: kategória-előválasztás a kártyákról, űrlap-validáció, kész üzenet, GYIK nyitás, mobil hívássáv, nagyító (nyíl, Esc), minden belső link és kereszthorgony él, noindex minden oldalon, elérhetőségek és cégadatok minden oldalon egyeznek.

## V6.0 kiegészítés – a névjegy teljes tartalma
- Dávid kérése: minden, ami a névjegyen van, kerüljön fel. Bekerült a **gumiszerelés és -vágás**: a gumi kártyán, a nyitóblokk szalagján, a bemutatkozásban (a megadott szöveg ezzel bővült), a Termékek oldalon (új „Szolgáltatás” sor), a láblécben és a meta leírásokban.

## Ügyféllel egyeztetendő
- Minden bekérendő anyag (fotók, kérdések a szerelésről/vágásról, logó, domain): **HIANYZO-KEPEK.md**.
- Nyilvántartó bíróság az impresszumban.

# V5.3 kiegészítés – Kínálat oldal
- Új rész: **Így megy az ajánlatkérés** (4 lépés: hív/ír → adatok, fotók → ajánlat → átvétel egyeztetése). Szállítási időt, garanciát nem ígér.
- Új rész: **Mit érdemes lefotózni?** (gumi oldalfal, ülés + rögzítés, villa jelölése, a gép adattáblája).
- Tesztek újra: 56 nézet, túlcsordulás 0, hiba 0.

# V5.3 (2026.12.04.)
Roland: „túl kompakt, brutálisan rövid – találj ki tartalmat, de ne legyen AI-szöveg”.
- Új főoldali részek, csak valós, ellenőrizhető tartalommal (nincs kitalált ár, márka, készlet, vélemény):
  - **Mikor van itt a csere ideje?** (#csere): gumi / ülés / villa, oszloponként 4 gyakorlati jel.
  - **Röviden rólunk** (#rolunk): 2019 óta Debrecen, nincs webáruház, Dobi Dávid egyeztet közvetlenül, kiknek dolgoznak.
  - **Gyakori kérdések** (#gyik): 6 natív `<details>` kérdés (online rendelés, gumiméret, ülés- és villaadatok, vizsgálatok, ajánlatkérés).
- Menü: új „Rólunk” pont; az aloldalakon a #rolunk/#csere/#gyik horgonyok a főoldalra mutatnak (build.py).
- Ügyféllel egyeztetendő: a „Kiknek dolgozunk” lista és a csere-jelek szövege (Dávid nézze át).
- Tesztek: 8 oldal × 7 szélesség, túlcsordulás 0, hiba 0; űrlap, nagyító, horgonyok OK.

# V5.2 (2026.12.04.)
Roland: „a logó jobb volt a fejlécben”, „egymás után kétszer szerepel ugyanaz a kép – elég egyszer”.
- Logó vissza a fejlécbe, mindig látszik (asztal 46 px, mobil 40 px magas); a nyitóképből kikerült.
- **Minden fotó egyszer szerepel:** a nyitókép szöveges (mellette asztalon rövid cégadat-lista), a gumi- és az ülésfotó a „Amit forgalmazunk” részben; a főoldali galéria megszűnt. A Kínálat oldalon a csomagolt ülés képe a beszerelt ülés mellé került, a külön galéria ott is megszűnt (a képek kattintásra nagyíthatók).
- Tesztek: 8 oldal × 7 szélesség, túlcsordulás 0, hiba 0.

---
# Dobi Tyre Dealer Kft. – látványterv V5.1 (2026.12.03.)

**V5.1** (Roland: „túl AI-os”, „minek vágtad körbe a képeket – direkt azért küldte, hogy ne vágd össze”, „túl nagy”):
- **Fotók eredeti formában:** Dávid képei teljes képként, kivágás és körbevágás nélkül (a csomagolt ülés képéről csak a telefonos képernyőkép fekete sávjai lettek levágva; a beszerelt ülés képén egy idegen autó rendszáma elmosva). A V4-es kivágott termékképek (`img/v4-*`) a főoldalon már nincsenek használva.
- **Kisebb méretek:** H1 max 30 px, H2 max 24 px, törzs 15,5 px, logó a nyitóképben 280 px (mobil 220 px), gombok 42 px.
- **Kevesebb „AI-jel”:** nincs nagybetűs felirat minden cím felett, nincs 01/02/03 számozás, nincs szürke második címsor, nincs árnyék, sávdísz vagy stúdióhatás; egyszerű, tárgyszerű szöveg.
- Szerkezet maradt (V5): nyitókép → Amit forgalmazunk → Vizsgálatok → Képek → Ajánlatkérés.
- **Tesztek (mérve):** 8 oldal × 7 szélesség = 56 nézet, túlcsordulás 0, hiba 0; funkciók rendben.

---
# Dobi Tyre Dealer Kft. – látványterv V5 „Összeszedett” (2026.12.03.)

**V5** (Roland: a V4 „vágós”, mobilmenü pontjai minden egyes képhez külön visznek, a logó nem látszik rendesen, „teljesen tervezd újra”).
- **Egyoldalas, rövid főoldal:** nyitókép → Termékek (gumi · ülés · villa egy sorban, mindegyik saját kivágott képpel, 2 soros ajánlatkérési tipp, link) → Vizsgálatok (egy sáv) → Galéria (egy sor, 4 saját fotó) → Ajánlatkérés (3 lépés + telefon/e-mail + űrlap) → lábléc. Oldalmagasság asztalon ~3400 px (V4: ~6500).
- **Navigáció:** 3 menüpont (Termékek, Vizsgálatok, Kapcsolat) + telefon + Ajánlatkérés. **Mobilon nincs hamburgermenü**: logó, „Ajánlat” gomb, hívás gomb; alul hívássáv. A V4 mobilmenü-hibája (első pont a fejléc alá csúszott) ezzel megszűnt.
- **Logó:** a nyitóképben nagyban (430 px széles, mobilon 330 px), élesített, kétszeres felbontású változat (`img/v5-logo-*.webp`); a bal szélén a névjegy levágott festékfoltja elhalványítva. A fejlécben a kis logó görgetéskor jelenik meg (egyszerre csak egy logó látszik).
- **Névjegy-motívum:** a kék–ezüst ferde sávpár a nyitókép gumija mögött, mint a névjegy alján; lábléc tetején ugyanez a sávpár.
- Részletes kínálat oldal (`termekek.html`) ugyanebben a rendszerben, a láblécből és a Termékek szekcióból érhető el.
- **Mentések:** `v1/` · `v2/` · `v3/` · `v4/`.
- **Tesztek (mérve):** 8 oldal (4 V5 + 4 mentés) × 7 szélesség = 56 nézet: túlcsordulás 0, konzolhiba 0; űrlap, nagyító, szűrő, hívássáv, linkek rendben.
- Nyitott: „non-marking” megerősítése, villafotók, eredeti (vektoros) logófájl.

---
# Dobi Tyre Dealer Kft. – látványterv V4 „Termékstúdió” (2026.12.03.)

**V4** (Roland: a V3 „nagyon gyenge, sokkal prémiumabb kell”). A legnagyobb ugrás a **fotókezelés**: a saját fotókból OpenCV GrabCut-tal, kézi előtér/háttér jelöléssel **kivágtam a termékeket** (gumipár, beszerelt ülés, csomagolt ülés), és semleges stúdióháttér elé, lágy talajárnyékkal kerültek – úgy, mint egy gyártói termékoldalon. Nem AI-kép: az ügyfél eredeti fotói, csak háttér nélkül (`img/v4-*`, átlátszó WebP).
- **Hős:** sötét grafit „színpad” (#17181A), a fehér gumipár kivágva, lágy fénnyel és árnyékkal; a gumi görgetésre finoman elfordul (Motion). Alatta termékválasztó (01–03) kivágott bélyegképekkel.
- **Ritmus:** sötét nyitás → világos katalógus → sötét zárás (kapcsolat, fehér űrlapkártyával) → világos lábléc.
- **Termékek:** gumi – valódi helyszíni fotó + méretleolvasó; ülés – kivágott termék stúdióháttér előtt; villa – műszaki rajz. Aloldalon a gumi sötét stúdióban.
- **Mentések:** `v1/`, `v2/` (V2.1), `v3/`.
- **Tesztek (mérve):** 6 oldal × 7 szélesség = 42 nézet, túlcsordulás 0, hiba 0; funkciók rendben.
- **Korlát:** a kivágások telefonfotókból készültek (porosak, a gumik teteje a targonca alatt volt, ezért elhalványítva). Igazi stúdiófotó (fehér háttér, 3–4 kép/termék) még sokat emelne.
- „Non-marking” – Dáviddal megerősítendő.

---
# Dobi Tyre Dealer Kft. – látványterv V3 (2026.12.02.)

**V3 – letisztult ipari katalógus** (Roland: a V2.1 „nem elég jó, nem elég prémium”; zavarta a fotók hatása, az elrendezés, a tipográfia és a színek – a választott irány: letisztult katalógus).
- **Mentések:** `v1/`, `v2/` (V2.1) – változatlanok, archív jelöléssel.
- **Fotók:** a 3 saját fotóból egységes 5:4-es keretek, szoros vágás a termékre (kevesebb parkoló, autó), egységes színkezelés (telítettség −18%, enyhe kontraszt), szürke kerethátter, alatta hajszálvonalas képaláírás. Új fájlok: `img/v3-*`.
- **Tipó:** Archivo, mondatkezdő (nem csupa nagybetű), 600-as vastagság, enyhén széles (104%), szűk betűköz. H1 max 41 px, H2 max 31 px, törzs 16 px. A második H1-sor szürke („Az ipari munkavégzés alapjai.”).
- **Színek:** fehér + papír (#F5F5F3), tinta (#141518), a névjegy kékje csak gombokon, számokon, linkeken; a kék–ezüst sávpár egyetlen apró jelként. Nincs fekete szekció, nincs színátmenet, nincs lekerekítés.
- **Elrendezés:** 12 hasábos rács; hős (szöveg + keretes fotó) → hajszálvonalas termékjegyzék (01–03) → katalógustételek egységes rendben (szám · kép · leírás + „Ajánlatkéréshez” adattábla + gomb) → ajánlatkérés menete → vizsgálatok táblázatos, másodlagos listában → 3 hasábos galéria → kapcsolat világos űrlappal → világos lábléc.
- **Mozgás (Motion):** finom felúszás, képek lassú beúszása enyhe nagyításból, a rajzok vonalai megrajzolódnak.
- **Tesztek (mérve):** 6 oldal (4 V3 + V1 + V2 mentés) × 7 szélesség = 42 nézet: túlcsordulás 0, konzolhiba 0, rejtve maradt elem 0; menü, űrlap, nagyító, szűrő, hívássáv, linkek rendben. Lighthouse nem futott.
- A „non-marking” megnevezés a fotóból következtetett – **Dáviddal megerősítendő.**

---
## Korábbi kör (V2.1) leírása

**V2.1 – vizuális audit (Roland kérésére: „túl nagy minden”):** az egész méretrendszer visszavéve – törzsszöveg 16 px, H1 max 38 px (mobil 23–30 px), H2 max 30 px, H3 20 px, gombok 48 px magasak (V2.0: 54), fejléc 74/60 px, logó 52/40 px, termékindex-bélyegek 64/52 px, címkék 10–11 px, szekciótávolság 56–96 px, űrlapmezők 44 px, mobil hívássáv 50 px. A gumifotók `nyomot nem hagyó` felirata szakmai „non-marking” megnevezésre cserélve (hős címke: „Fehér tömörgumi · Non-marking kivitel”). **Dáviddal megerősítendő, hogy non-marking gumit forgalmaz** – ez a fotóból következtetett adat.


**Bemutató:** https://daekon-ship.github.io/daekon/latvanytervek/dobi-tyre-dealer/
Aloldalak: `termekek.html` (Kínálat), `impresszum.html`, `adatkezeles.html`.
**V1 mentés:** `v1/` → https://daekon-ship.github.io/daekon/latvanytervek/dobi-tyre-dealer/v1/ (változatlan, csak az archív jelölés került rá).
Nem indexelhető (`noindex, nofollow`), nem éles, az űrlap nem küld és nem tárol adatot. Webshop, kosár, ár, regisztráció nincs.

## Miért teljes újratervezés
Az ügynökség (Roland) a V1-et elutasította: nem volt elég prémium, ipari és kereskedelmi. A V2 nulláról épült: új tipó, új rács, új szekciórend, új mozgás. A V1-ből csak a valós adatok, a képek és a logó maradtak.

## Kutatás
11 európai és hazai oldal (VETTER, bigtyres, TVH, Continental, Trelleborg, Grammer, Watts, Bolzoni, KAUP, Niketrans, Zsolaka) – részletek és a beépített tanulságok: `KUTATAS.md`. Ezekről az oldalakról képernyőképet nem lehetett készíteni (a munkakörnyezet hálózata nem engedi), az elemzés a letöltött szerkezeten, szövegen és prospektusokon alapul.

## Koncepció: „raktári címke”
- **Az első képernyőn minden benne van:** H1 („Targoncagumik és alkatrészek. Az ipari munkavégzés alapjai.”), egymondatos alcím, ajánlatkérés + telefonszám gomb, és alatta a fekete **termékindex** (01 Gumik · 02 Ülések · 03 Villák) fotóval/rajzzal.
- **Aszimmetrikus, váltakozó szekciók:** 01 Gumik – sötét, kifutó nagy fotó + méretleolvasó blokk; 02 Ülések – fehér, két fotóból álló átfedő kollázs; 03 Villák – műszaki rajzlap (nincs villafotó); kék „Így kér ajánlatot” sáv; grafit, **másodlagos** vizsgálati sáv; aszimmetrikus galéria; kapcsolat + sötét űrlap.
- **Formavilág a névjegyről:** kék–ezüst ferde sávpár (hős fotó alja, kollázs, lábléc, aloldal fejléc), a fotó ferde bal éle, vágott sarkú gombok nyílblokkal, számozott címkék, hajszálvonalak. Lekerekítés és színátmenet nincs.

## Arculat
| Szerep | Szín |
|---|---|
| Fő kék (névjegy) | `#0B5EAC` |
| Mély kék | `#094D8E` |
| Világos kék (csak sötét alapon) | `#6AA8E6` |
| Fekete / grafit | `#0E0E0E` / `#18191B` |
| Ezüst (névjegy) | `#BCBDC1` |
| Grafit szöveg (névjegy „KFT”) | `#6D6E71` |

**Tipó:** Archivo (OFL), egyetlen változó fájl helyben (`fonts/archivo-var.woff`, 85 KB; wght 400–900, wdth 75–125). Címek: wdth 75, 850, nagybetűs; (V2.1-ben csökkentve, lásd fent.) Címkék: 11–12 px, 0,16 em betűköz.
**Logó:** a névjegyről kivágott változat (V1-ből) – világos háttéren; a láblécben fehér sávon. **Jobb minőségű eredeti logó kell.**

## Mozgás (Motion 11.18.2, helyben)
1. Betöltés: hős szöveg lépcsőzetesen (70 ms), a fotó a ferde vágás mentén nyílik (1 s), majd a kék–ezüst sávok és a termékindex.
2. Görgetés: szöveg felúszik; a képek balról jobbra „lehúzódnak” (clip-path); a műszaki rajzok vonalai megrajzolódnak; a gumifotó finom parallaxisa (asztali); az ajánlatkérés-lépések fehér vonala a görgetéssel töltődik.
3. `prefers-reduced-motion` vagy Motion hiánya esetén minden azonnal látszik. Nincs töltőképernyő, nincs görgetés-eltérítés.

## Fotók
Csak az ügyfél 3 saját fotója, új vágásokkal: hős (ikerkerék), gumi-közeli (futófelület), ülés a fülkében (rendszám elmosva), csomagolt ülés. Villáról nincs fotó → műszaki rajz „Illusztráció” jelöléssel + fotóhelyek a galériában (főoldal 1, Kínálat 4).

## Belső finomítási körök (Playwright, teljes oldalas képek 1440 és 390 px-en, szemrevételezve)
1. **1. kör:** a H1 hat sorba tört → oszlopszélesség és méret igazítva (4 sor asztalon); a villa-ikon „L” betűnek látszott → valódi villasziluett (horgok, sarokív, elvékonyodó csúcs); a méretjelölés felirata a gumirajzon ütközött → mutatóvonal + címke; a villarajz feliratai kilógtak → nézet bővítve; kék sávon a fekete gomb nyílblokkja beleolvadt → sötét blokk; a gumi-szekció ugyanazt a fotót ismételte → közeli vágás.
2. **2. kör:** aloldalak V2-re építve; mobil H1 5 sorra; méretblokk mobilon kétoszlopos; kollázsfelirat rövidítve; jogi oldalak fejléce.
3. **3. kör:** Kínálat fejléc szövegkontraszt, e-mail-link mérete; galéria utolsó sora hézagos volt → 3×4 oszlop; 1024–1260 px között a termékindex nevei rácsúsztak a nyilakra → nyíl elrejtve, kisebb bélyegkép.

## Tesztek (ténylegesen mérve, Chromium/Playwright)
- 5 oldal (4 V2 + V1 mentés) × 7 szélesség (320, 360, 390, 768, 1024, 1440, 1920) = **35 nézet: vízszintes túlcsordulás 0, konzolhiba 0, rejtve maradt animált elem 0.**
- Működés: mobilmenü (Esc is), termék-CTA előválasztja a kategóriát, űrlap-validáció, demó-visszajelzés, nagyító (nyilak, Esc, lapozás), galériaszűrő, mobil hívássáv, belső horgonyok és relatív linkek – mind rendben.
- Fejlécek: oldalanként 1 H1; minden képnek ALT. Kontraszt: kék/fehér 6,5:1, szürke szöveg sötéten ≥ 7:1, `#6AA8E6` fekete alapon ≥ 7:1.
- **Lighthouse nem futott** (nem telepíthető itt) – pontszámot nem jelentünk.

## SEO
Egyedi title/description (főoldal a brief szerint), szemantikus HTML, Organization JSON-LD valós adatokkal, Open Graph. Éleshez: `_eles/robots.txt`, `_eles/sitemap.xml`, kikommentezett canonical.

## Ügyféllel egyeztetendő (változatlan)
- A névjegyen „forgalmazása, szerelése, vágása” áll – a szerelés és a gumivágás **nincs** az oldalon, amíg Dávid meg nem erősíti.
- Személyes ügyfélfogadás a székhelyen? Kiszolgált terület? Villafotók és további képek (cél 7–10). Jobb logófájl. Domain, tárhely, cégbíróság, adatmegőrzési idő. Kell-e űrlap élesben.
- Márka, ár, készlet, határidő, garancia: szándékosan nincs.

## Fájlok
`index.html` (főoldal, közös fejléc/lábléc forrása) · `_forras/build.py` + `_forras/test-*.html` → aloldalak · `css/dobi.css` · `js/dobi.js` · `fonts/` · `img/` (`v2-*` az új vágások) · `KUTATAS.md` · `v1/` (mentés) · `v-*.jpg` (előnézetek) · `_eles/`.
