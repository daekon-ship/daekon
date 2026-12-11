# HONOSÍTÁS A-tól Z-ig Kft. – látványterv · átadás (belső)

> **V1.1 (2026. 12. 08.)** – ez a dokumentum a V1.0 óta **nem publikus** (a `public/` mappából ide került, a Pages-en 404).
> Mentési pont: `mentes/honositas-a-tol-z-ig-v1.0` ág (commit 8568869) és `mentes-v1.0/` mappa itt.

## V1.1 változásai
- **Jogszabály:** 2025.06.26-i kihirdetés / 07.01-jei hatály; engedélyezett vizsgálóállomások + kivételek; lejárt külföldi műszaki → időszakos vizsgálat; „csak érvényes magyar műszakival” állítás törölve; EGT + Svájc vs. harmadik ország; regadó: kW + környezetvédelmi osztály + eltelt idő, 2026-os alapösszeg 47 000 Ft (nem azonos a fizetendő adóval), 5E/5Z mentes; forgalmi I./II. rész pontosítva; vámkezelés egyedi esetei. Források: RESEARCH.md 2. pont.
- **Szöveg:** a javítócsomag 9 kötelező cseréje + teljes lektorálás (magázó, egységes, ígéretmentes).
- **Látvány:** az autó az első képkockától teljes; finomabb vonalrajz (üvegkitöltés, vállvonal, kilincsek, ötküllős felnik, féktárcsa, fényszóró- és hátsólámpa-fény); rendszám: dombornyomott keret, fényvisszaverődés, „ráforduló” magyar tábla – ~1,5 s alatt kész. Bemutatkozás: egyedi grafikai kompozíció (műszaki adatlap, forgalmi kártya, rendszám) a fotóhelyőrző helyett. Szolgáltatásokhoz egyedi vonalikonok. Mobilon alacsonyabb nyitóblokk, a CTA az első képernyőn.
- **Ajánlatkérő V2:** telefon VAGY e-mail elég; „Nem tudom” üzemanyag; utánfutónál nincs üzemanyag/kW; évjárat opcionális (1900–jövő év); kW tizedessel is (1–2000); teljes körű / egyes lépések / „Még nem tudom” egymást kizáró választás; visszahíváskérő; „csak kitalált adatot” felirat; a tájékoztató tudomásulvétele nem hozzájárulás (nincs jelölőnégyzet).
- **Biztonság:** CSP (`connect-src 'none'`, `form-action 'none'`), minden űrlapmező JS nélkül `disabled`, `autocomplete="off"` a demóban (élesítéskor `name`/`tel`/`email` autocomplete visszakapcsolandó), a szöveges adatmezőkön nincs `name` attribútum (csak a választógomb-csoportokon), nincs console-naplózás.

---


- **Előnézet:** https://daekon-ship.github.io/daekon/latvanytervek/honositas-a-tol-z-ig/ (noindex)
- **Állapot:** díjmentes látványterv, ügyfél-jóváhagyás nincs, megrendelés nincs (ajánlat elfogadva: 2026.12.07.)
- **Kutatás:** RESEARCH.md · **Domain/SEO:** DOMAIN-SEO.md · **QA:** QA.md (mind ebben a mappában)
- **Ügyféladatok és szolgáltatások egy helyen:** `js/data.js`

## 1. Három irány – és a választás

| | A) „Okmánytár” | B) „Rendszámváltás” ✔ | C) „Útvonal” |
|---|---|---|---|
| Ötlet | Világos, papírszerű, okmányos rács, pecsétszerű címkék | A rendszám mint márkajel: külföldi tábla → magyar tábla | Egy kék útvonal végigfut az egész oldalon Európától a magyar rendszámig |
| Paletta | törtfehér + grafit | grafit #10151D / #171F2B, törtfehér, platina, kék #2563EB | sötétkék + kék |
| Hős | betűk, okmányrács | rajzolt autó, letapogató fénycsík, rendszámváltás | térkép-vonal |
| Gyengeség | kevésbé „autós”, hivatalnak hat | – | a térkép és a végig futó vonal mobilon zsúfolt, scrolljacking-veszély |

**B nyert**, mert egy képben mondja el a szolgáltatás lényegét (külföldi autóból magyar rendszám), saját fotó nélkül is prémium és autóipari, és nem kell hozzá stock kép. A C irány jó elemét – a haladó útvonalat – az „Ügyintézés menete” szekció kapta meg, csak ott.

## 2. Tipográfia, színek, térközök

- **Címek:** Archivo (változó, wdth 78–86 %, wght 640–700) – precíz, félkondenzált, autóipari. Méretek mérsékeltek: H1 legfeljebb ~57 px, H2 legfeljebb ~42 px.
- **Szöveg:** Hanken Grotesk 17 px / 1,65.
- **Okmányadatok, címkék:** IBM Plex Mono Medium (cégjegyzékszám, adószám, állomásszámok).
- Mindhárom OFL 1.1, helyben, magyar karakterekre szűkítve (WOFF, összesen ~110 KB). Fraunces nincs.
- **Színek:** grafit `#10151D`, sötét háttér `#171F2B`, törtfehér `#F7F8FA`, platina `#A8B1BE`, kék `#2563EB` (világos alapon), világoskék `#7EA4FF` (sötét alapon szöveghez – 7,5:1).
- **Ritmus:** szekciók 88–148 px, 1200 px tartalom, 20–56 px oldalmargó; világos és sötét szekciók váltakoznak.
- Lekerekítés legfeljebb 3–5 px, nincs üveghatás, neon, indokolatlan színátmenet.

## 3. Szerkezet

Demósáv → fejléc (márkajel, 6 menüpont, Ajánlatot kérek) → nyitóblokk → 3 élethelyzet → Szolgáltatások (7, „Javasolt” jelöléssel) → Ügyintézés menete (5 állomás) → Szükséges dokumentumok (EU / EU-n kívüli kapcsoló + regisztrációs adó panel, forrásokkal) → Bemutatkozás (csak igazolt cégadatok, fotóhely) → Ajánlatkérő (3 lépés + összegzés) → GYIK (9 kérdés) → Kapcsolat → lábléc. Külön: `adatkezeles.html`, `impresszum.html` (tervezetek).

## 4. Mozgás (Motion 11.18.2, helyben)

| Elem | Mit csinál | Indító | Átadás |
|---|---|---|---|
| Nyitószöveg | sorban beúszik (16 px, 0,7 s) | betöltés | – |
| Autó vonalrajz | vonalanként megrajzolódik (1,3 s) | betöltés | 1,2 s-nál indul a letapogatás |
| Fénycsík + címkék | kék csík végigfut, megjelenik „alvázszám · eredetiség”, „műszaki adatlap”, „teljesítmény · kW” | betöltés után | 1,6 s-nál rendszámváltás |
| Rendszámváltás | a külföldi tábla halványul, a magyar tábla beúszik | betöltés után | – |
| Szekciók | egyszeri, finom beúszás | görgetés (inView) | – |
| Útvonal | a kék vonal a görgetéssel együtt telik ki, az állomások sorban jelennek meg | görgetés (scroll) | – |
| Űrlaplépések | rövid beúszás lépésváltáskor | kattintás | – |

`prefers-reduced-motion` esetén minden azonnal, teljes állapotban látszik. Nincs betöltőképernyő, nincs scrolljacking.

## 5. Ajánlatkérő (demó)

3 lépés + összegzés, folyamatjelző, visszalépés adatvesztés nélkül, kliensoldali ellenőrzés (évjárat 1950–jövő év, kW 1–1500 egész, telefon 8–15 számjegy, e-mail, kötelező adatkezelési elfogadás), hibánál fókusz az első hibás mezőre, képernyőolvasós állapotüzenetek. **Nem küld, nem tárol semmit** (nincs fetch, nincs localStorage, nincs süti); „küldéskor” törli a mezőket. Élesítéshez kell: szerveroldali fogadó (pl. PHP-mailer vagy űrlapszolgáltatás), spamvédelem, végleges adatkezelési tájékoztató.

## 6. Valós vs. helyőrző

- **Valós, igazolt:** cégnév, székhely, adószám, cégjegyzékszám, ügyvezető, e-mail.
- **Javaslat (jelölve):** a 7 szolgáltatás, a folyamat 5 állomása.
- **Helyőrző:** telefonszám („Egyeztetés alatt”), fotó (rajzolt keret), márkajel (ideiglenes tipográfiai „H | A–Z” rendszámtábla), működési terület.
- **Illusztráció:** a rajzolt autó és a rendszámok fiktívek, ezt a nyitóblokk felirata is jelzi.
- A székhely kifejezetten nem ügyfélfogadási helyként szerepel.

## 7. SEO és AI-keresés

- Egyedi title + description, OG-adatok, `img/og.jpg`, H1 → H2 → H3 hierarchia, szemantikus szekciók.
- Strukturált adat: `AutomotiveBusiness` kizárólag igazolt mezőkkel (nincs telefon, nyitvatartás, értékelés).
- **noindex, nofollow** marad – élesítéskor törlendő, és kell: canonical, saját domain, sitemap, Google Cégprofil (ha van ügyfélfogadás), FAQPage strukturált adat (a GYIK tartalma már erre írva).
- Kulcsszó-javaslatok és bővíthető aloldal-struktúra: RESEARCH.md 4. pont.

## 8. Tesztek (2026.12.07., Playwright + Chrome)

- 11 szélesség (320–1920 px): 0 konzolhiba, 0 vízszintes túlcsordulás, 0 külső kérés.
- 93/93 funkcionális ellenőrzés OK (390 és 1440 px): menü nyit/zár/Escape, összes menüpont és CTA, EU/EU-n kívüli kapcsoló, 9 GYIK, mobil CTA-sáv elrejtése az űrlapnál, űrlap minden ága (üres, hibás, javított, vissza, összegzés, HTML-befecskendezés ellen, küldéskor nincs hálózati kérés, nincs tárolás), jogi oldalak.
- Reduced-motion: minden tartalom látható.
- Kontraszt: minden szövegpár ≥ 4,5:1 (a mérés a RESEARCH melletti QA-jegyzetben).
- Teljesítmény (saját mérés, nem Lighthouse): 257 KB, 9 kérés; mobil, 4× CPU-lassítás + lassú 4G: FCP/LCP ~1,2 s, CLS 0,003; asztali LCP ~0,3 s.
- **Lighthouse nem futott:** a munkakörnyezetben nincs Lighthouse, és csomag telepítésére nem volt hálózati engedély. Élesítés előtt futtatandó; a noindex miatt a SEO-pontszám szándékosan alacsonyabb lesz – ezt nem kell „javítani”.

## 9. Hozzáférés-korlátozás

A GitHub Pages nyilvános statikus tárhely, valódi jelszavas védelmet nem ad (kliensoldali „jelszó” nem lenne valódi védelem, ezért nincs). Az oldal noindex, a listán kívül csak a link ismeretében érhető el. Valódi korlátozáshoz: a DAEKON VPS-en külön, izolált vhost HTTP Basic Auth-tal – az élő szolgáltatások érintése nélkül.

## 10. Mi NINCS benne

GSAP, Three.js, WebGL, React Bits, HorizonX – nem kellett és nem is szerepel. Nincs követőkód, nincs külső betűtípus vagy API.

## 11. Bekérendő az ügyféltől

Telefonszám · pontos szolgáltatási kör · működési terület · van-e ügyfélfogadás · logó (vagy jóváhagyás az ideiglenes jelhez) · saját fotók · valós, közölhető vélemények · alapítás/tapasztalat megerősítése · árazási logika · adatkezelési adatok (tárhely, feldolgozók).

## Arculat (2026.12.08.)
- Logó V1 (5 irány): elutasítva, fájlok: logo-v1/.
- Logó V2 (10 irány): logo.html, arculat/v2/, ?logo=1..10.
- Kiválasztva: 3. Rendszám-szóvédjegy és 4. Út → kidolgozott csomag: arculat.html, arculat/vegleges/ (színes/fekete/fehér változatok, névjegy-PDF 90×50+2 mm kifutó RGB-ben, FB-profilkép és -borító). Generátorok: _logo/build2.py, build3.py, pack.py.
- Nyomda előtt: CMYK-konverzió és próbanyomat; a névjegyen a telefonszám helyőrző.
- Végleges logó (2026.12.08.): 4. „Út” V3 – tömör A-sziluett, belső háromszög = út, perspektivikus felezővonal, kék célvonal; szóvédjegy Hanken Grotesk, az í ékezete kék útszaggatás. Generátor: _logo/build4.py. Kitéve: fejléc (img/logo-sotet.svg), lábléc (img/logo-jel-sotet.svg), favicon (img/favicon.svg), jogi oldalak. A 3. irány archiválva: logo-03-archiv/.

## 2026-12-08 – bemutató előtti javítás
- Telefonszám (az ügyfél levele alapján): 06 30 309 8301 – fejléc, nyitókép, mobil alsó sáv, kapcsolat, GYIK, JSON-LD.
- Szolgáltatások az ügyfél felsorolása szerint; teljes körű ügyintézés kiemelve; „Autóbehozatal és autókereskedelem” kivéve.
- Ajánlatkérő V3: ügytípus szerinti mezők (átírás / rendszámpótlás külföldi adatok nélkül kitölthető), nincs adatküldés.
- Kompaktabb oldal: mobil ~12 500 → ~9 650 px, asztali ~8 300 → ~6 750 px; GYIK 10 → 6.
- QA: 293 funkcionális ellenőrzés (honosítási és rendszámpótlási példa végigkattintva), 11 szélesség, 0 hiba, 0 túlcsordulás.

## 2026-12-09 – csak hívás
- Az ajánlatkérő és a visszahíváskérő űrlap kikerült (az ügyfél telefonon intéz mindent). Egyetlen konverzió: hívás a 06 30 309 8301 számra.
- Hívógomb mindig látható: asztali/tablet nézetben a ragadós fejlécben (kék, számmal), mobilon az első pillanattól látható alsó sávban.
- Adatkezelési tervezet igazítva: nincs űrlap, nincs adatgyűjtés.
- QA: 195 funkcionális ellenőrzés + 11 szélesség, 0 hiba.

## 2026-12-09 – véglegesítés ügyfélnek küldés előtt
- Kikerült minden belső jelölés a látható oldalról: verziószám, „Illusztráció · fiktív adatok”, a bemutatkozás „egyeztetés alatt” megjegyzése, a kapcsolat székhely-sora.
- Mobil nyitókép: a székhely/cégjegyzékszám sor elrejtve, így az autó és a rendszámok az első képernyőn látszanak.
- Fő szolgáltatás kártya átrendezve (sorszám nélkül), dokumentum-kapcsoló mobilon egy sorban, kisebb nyitókép-térköz.
- OG-kép újragenerálva az aktuális nyitóképből (hívógomb, új logó).
- Oldalhossz: mobil 8 103 → ~7 600 px, asztali 5 702 → ~5 470 px.

## 2026-12-09 – térkép a nyitóképen (az ügyfél ötlete) + az autó megmarad
- Közép-Európa-térkép, Magyarország kiemelve (3D-s kék sziget, Balaton, Duna/Tisza), 9 útvonal nyíllal Magyarország felé: D, NL, B, F, I, A, CZ (EU – folytonos), CH és USA (EU-n kívül, vámkezeléssel – szaggatott).
- Térképadat: Natural Earth 1:10m/1:50m (közkincs). Generátor: belso/.../_terkep/terkep.py + epit.py + beilleszt.py (az index.html <!--TERKEP--> jelölők közé ír).
- Animáció: útvonalak sorban kirajzolódnak, utána egy fénypont felváltva végigfut rajtuk; az aktív ország jelvénye kék, a külföldi rendszám országjele hozzá igazodik, érkezéskor Magyarország felfénylik és a magyar táblán végigfut a csillanás. Az autó balról begurul a térkép elé. Csökkentett mozgásnál / JS nélkül statikus, teljes kép.

## 2026-12-11 – VÉGLEGES VERZIÓ (teljes átadásra)
Látható oldalon nincs több bemutató-jelölés: kikerült a „Látványterv / Előzetes bemutató” sáv, a „Tervezet” feliratok, minden [szögletes zárójeles] kitöltendő rész, a ?logo= előnézet kódja. A logókoncepció-oldalak (arculat.html, logo.html, arculat/v2, arculat/vegleges, css/logo.css) átkerültek ide: belso/…/arculat-archiv/. A végleges logócsomag: public/…/arculat/logo/.
Jogi oldalak véglegesítve (hatályos 2026.12.11.): telefonszám, cégbíróság (Zalaegerszegi Törvényszék Cégbírósága – a 20-as cégjegyzék-előtag Zala vármegye), tárhely (jelenleg GitHub Pages, GitHub, Inc.), e-mail-adatfeldolgozó (Google Ireland Ltd. – Gmail), megőrzési idő (megkereséstől max. 1 év, megbízásnál jogszabály szerint), nincs süti/követés.
Az ügyféllel jóváhagyatandó: a megőrzési idő (1 év) és az adatkezelési szöveg; jogi ellenőrzés ajánlott.

### Költözés saját domainre – ellenőrzőlista
1. index.html, adatkezeles.html, impresszum.html: a `<meta name="robots" content="noindex, nofollow">` sor törlése.
2. index.html: og:url és og:image átírása a saját domainre; `<link rel="canonical" href="https://DOMAIN/">` hozzáadása.
3. Ha a tárhely nem GitHub Pages: impresszum „Tárhelyszolgáltató” bekezdés cseréje (név, cím, elérhetőség).
4. robots.txt (`User-agent: *` / `Allow: /` / `Sitemap: https://DOMAIN/sitemap.xml`) és sitemap.xml (3 URL) feltöltése a gyökérbe.
5. Google Cégprofil: logó = arculat/logo/HONOSITAS-ikon-1024.png, telefonszám 06 30 309 8301.
6. Élesítés után: Lighthouse- és mobilteszt a saját domainen.

## 2026-12-11 – tárhely: Roland saját VPS-e (DAEKON)
- Impresszum „Tárhelyszolgáltató”: Bartalos Roland e.v. (DAEKON), 2212 Csévharaszt, Dózsa György u. 16., nyilv.sz. 62868622, adószám 92413957-1-33, hello@daekon.hu; szerver: OVH SAS (OVHcloud), Roubaix – a daekon.hu impresszuma alapján (2026-10-29-i állapot). Telefonszám szándékosan nincs kiírva.
- Adatkezelés: tárhelyszolgáltató mint adatfeldolgozó + szervernapló-bekezdés (IP, időpont, oldal, böngésző; max. 30 nap; jogos érdek).
- Telepítéskor a VPS-en: külön virtual host / külön könyvtár, a DAEKON OS-t (app.daekon.hu) és a többi ügyfélprojektet nem szabad érinteni; HTTPS (Let's Encrypt); az access log megőrzése legfeljebb 30 nap (logrotate), hogy egyezzen az adatkezelési tájékoztatóval; statikus oldal, build nem kell – a public/latvanytervek/honositas-a-tol-z-ig/ tartalma másolandó (arculat/logo opcionális).
- A „Költözés saját domainre” lista 3. pontja ezzel teljesült; az 1., 2., 4–6. pont továbbra is a domain bekötésekor esedékes.
- 2026-12-11: Roland megerősítette, hogy a VPS az OVH-nál van – az impresszum szerver-sora végleges.
