# HONOSÍTÁS A-tól Z-ig – domain- és SEO-stratégia (belső, V1.1)

Készült: 2026. 12. 08. · Nem publikus (a `belso/` mappa nem kerül a GitHub Pages-re).
Domaint nem vásároltam és nem regisztráltam.

---

## 0. A legfontosabb korlát – őszintén

**A .hu foglaltságot a hivatalos nyilvántartásban (domain.hu / info.domain.hu) ebből a munkakörnyezetből nem tudtam ellenőrizni.** A domain.hu kereső és a webwhois csak böngészős JavaScripttel működik, a WHOIS-port és az info.domain.hu elérése a fejlesztői környezet hálózati szabályai miatt tiltott volt (HTTP 403), a Claude in Chrome bővítmény pedig nem volt elérhető.

Ezért **egyik domaint sem jelölöm szabadnak.** Három kategóriát használok:

- **FOGLALT (bizonyított):** élő weboldal fut rajta, vagy korábban elemzett, működő oldal.
- **NINCS NYOMA:** a keresőben nem találtam hozzá tartozó oldalt – ez **nem jelenti**, hogy szabad (lehet regisztrált, de üres vagy parkoltatott).
- **ELLENŐRIZENDŐ:** mielőtt bármelyiket ajánlanánk az ügyfélnek, egyenként meg kell nézni a https://www.domain.hu/domain-kereses/ oldalon (2 perc kézi munka).

Az előélet-vizsgálat (Wayback Machine) ugyanezért nem futott le – ezt a kézi ellenőrzéssel együtt el kell végezni (web.archive.org/web/*/domain).

---

## 1. Jelöltek

| Domain | Állapot | Bizonyíték | Kulcsszó-relevancia | Megjegyezhetőség | Hatókör | Megjegyzés |
|---|---|---|---|---|---|---|
| autohonositas.hu | **FOGLALT** | Élő oldal: „Autó Honosítás”, Győr (2026.12.08.) | nagyon erős | nagyon jó | országos | Közvetlen országos versenytárs, nem megszerezhető |
| jarmuhonositas.hu | **FOGLALT** | Élő versenytárs oldal (V1.0 elemzés, 2026.12.07.) | erős | jó | országos | – |
| hivataloshonositas.com | **FOGLALT** | Élő versenytárs (Budapest) | közepes | jó | országos | .com |
| forgalomba-helyezes.hu | **FOGLALT** | Válaszolt, de tartalma nem volt olvasható (V1.0) | erős | jó | országos | – |
| auto-honositas.hu | ELLENŐRIZENDŐ | – | nagyon erős | jó (kötőjel gyengíti) | országos | A foglalt autohonositas.hu-val összetéveszthető |
| gepjarmuhonositas.hu | ELLENŐRIZENDŐ | – | erős | közepes (hosszú) | országos | – |
| forgalombahelyezes.hu | ELLENŐRIZENDŐ | – | erős | közepes | országos | Összetéveszthető a foglalt kötőjeles változattal |
| kulfoldiautohonositas.hu | ELLENŐRIZENDŐ / NINCS NYOMA | – | erős (hosszú farok) | gyenge (hosszú) | országos | Csak kiegészítőnek |
| autohonositaszala.hu | ELLENŐRIZENDŐ / NINCS NYOMA | keresőben nincs | erős helyi | jó | helyi (vármegye) | **Legjobb helyi jelölt** |
| autohonositas-zala.hu | ELLENŐRIZENDŐ / NINCS NYOMA | – | erős helyi | közepes | helyi | Ha az előző foglalt |
| autohonositaskeszthely.hu | ELLENŐRIZENDŐ / NINCS NYOMA | – | erős helyi | közepes | város | Csak 301-es átirányításra |
| autohonositasheviz.hu | ELLENŐRIZENDŐ / NINCS NYOMA | – | gyenge (kis keresési piac) | közepes | város | Nem javaslom |
| autohonositasgyenesdias.hu | ELLENŐRIZENDŐ / NINCS NYOMA | – | gyenge | gyenge | falu | Nem javaslom |
| autohonositaszalaegerszeg.hu | ELLENŐRIZENDŐ / NINCS NYOMA | – | közepes | gyenge (hosszú) | város | Csak ha az ügyfél ott ténylegesen dolgozik |
| honositasatolzig.hu | ELLENŐRIZENDŐ / NINCS NYOMA | – | márka + „honosítás” | **nagyon jó** | országos | **Legjobb márkadomain** – egyezik a cégnévvel |
| honositas-a-tol-z-ig.hu | ELLENŐRIZENDŐ / NINCS NYOMA | – | márka | közepes (sok kötőjel) | – | Csak 301-re, elgépelés ellen |

További, általam javasolt jelöltek (mind ELLENŐRIZENDŐ): `autohonositasbalaton.hu` (Balaton-parti turisztikai/autós keresésekhez, ha a működési terület kiterjed rá), `honositaszala.hu` (rövid, helyi), `regadougyintezes.hu` (csak ha a regadó-ügyintézés önálló szolgáltatás lesz – különben nem kell).

**SEO-potenciál becslés:** keresési volumen-adatbázishoz (Google Keyword Planner, Ahrefs, Semrush) nincs hozzáférésem, ezért **számot nem közlök**. A becslés minőségi: a „honosítás” típusú keresések jellemzően országos, tranzakciós szándékúak; helyi kiegészítővel („Keszthely”, „Zala”) a verseny jóval kisebb. Élesítés előtt a Keyword Planner adataival kell számszerűsíteni.

---

## 2. Ajánlás

### Fő domain (márka + kulcsszó, országos használhatóság)
**honositasatolzig.hu** – ha szabad.
- Pontosan a cég neve, ezért hiteles, nem csak kulcsszóhalmaz („exact match” kockázata nélkül).
- Tartalmazza a „honosítás” szót.
- Könnyű bemondani telefonon („honosítás a-tól z-ig pont hu”).

### Helyi fődomain-alternatíva
**autohonositaszala.hu** – ha szabad, és az ügyfél vármegyei szinten dolgozik.
Javaslat: **ne legyen külön weboldal**, hanem 301-gyel a fő domain helyi aloldalára mutasson (`/autohonositas-zala/`). Két külön oldal ugyanazzal a tartalommal duplikáció és doorway-kockázat.

### Kiegészítők (legfeljebb 3)
1. `honositas-a-tol-z-ig.hu` → 301 a fő domainre (elgépelés, kötőjeles írásmód).
2. `autohonositaszala.hu` → 301 a `/autohonositas-zala/` aloldalra.
3. `autohonositaskeszthely.hu` → 301 a `/autohonositas-keszthely/` aloldalra – **csak** ha az ügyfél megerősíti, hogy Keszthelyen ügyfelet fogad / ott dolgozik.

### Három legerősebb domainjavaslat
1. honositasatolzig.hu (fő)
2. autohonositaszala.hu (helyi, 301)
3. honositas-a-tol-z-ig.hu (védelmi, 301)

---

## 3. Stratégia

### Domain és átirányítás
- Egyetlen kanonikus domain HTTPS-sel, `www` nélkül (vagy csak az egyik, a másik 301).
- Minden kiegészítő domain **állandó (301)** átirányítás, útvonal-megtartással, DNS-szinten vagy webszerveren. Nincs tükrözött tartalom.
- A látványterv noindex jelölése élesítéskor törlendő; canonical, sitemap.xml, robots.txt kell.

### Aloldal-struktúra (csak valós tartalommal)
- `/` – főoldal (a látványterv)
- `/szolgaltatasok/auto-honositas/`
- `/szolgaltatasok/forgalomba-helyezes/`
- `/szolgaltatasok/regisztracios-ado/`
- `/autohonositas-zala/` – **csak** ha a vármegyei működés igaz; egyedi tartalommal (hol van ügyfélfogadás, mely vizsgálóállomásokkal dolgozik, helyi tapasztalatok, saját fotók).
- `/autohonositas-keszthely/` – ugyanígy, csak valós helyi jelenlét esetén.
- `/nemet-auto-honositasa/` – országspecifikus tartalom (Zulassungsbescheinigung Teil I/II, tipikus kérdések) – ez valódi információs érték, nem doorway.
- `/gyakori-kerdesek/` – FAQPage strukturált adattal.

**Tilos:** városnév-cserés, sablonos aloldalak tömege, több domainen futó azonos oldalak.

### Google Cégprofil
- Csak akkor, ha van **valós ügyfélfogadási cím** vagy szolgáltatási terület. A székhely jelenleg nem ügyfélfogadási hely – ha ügyfelet ott nem fogadnak, „szolgáltatási terület” típusú, elrejtett című profil kell.
- Kategória: a Google kategórialistájából a legközelebbi (pl. „Gépjármű-ügyintézés” jellegű; élesítéskor a felületen kell kiválasztani).
- Valós fotók, nyitvatartás, telefonszám; vélemények csak valódi ügyfelektől, kérésre (vásárolt vagy saját vélemény tilos).
- NAP-egység (név, cím, telefon) mindenhol azonos: weboldal, Cégprofil, Facebook.

### Search Console
- Domain-tulajdon igazolása DNS TXT rekorddal (a fő domainre és a 301-es domainekre is).
- sitemap.xml beküldése; a régi/kiegészítő domainek „Címváltozás” eszköze csak akkor, ha korábban önálló oldalként indexelve voltak.
- Figyelendő: lefedettség, Core Web Vitals (a látványterv mobil LCP-je ~1,2 s lassított mérésben), keresési kifejezések (első 4–8 hét adatai alapján bővíteni a GYIK-et).

### Helyi konkurencia (Keszthely, Hévíz, Gyenesdiás, Zalaegerszeg, Zala vármegye)
| Versenytárs | Hol | Erősség | Rés, amit megcélzunk |
|---|---|---|---|
| FastRent (FastDrift Kft.) – fastrent.hu/szolgaltatasok/auto-honositas/ | Keszthely/Hévíz | Közvetlen helyi, többnyelvű | Nincs folyamat, iratlista, űrlap, GYIK |
| Autoland Zala (eredetisegvizsgalatzala.hu) | Zalaegerszeg | Vizsgahely + eredetiség egy helyen | Általános autós oldal, nem honosítás-fókuszú |
| Horváth Autódoki (horvathautodoki.hu) | Zalaegerszeg | Személyes hangvétel | Honosítás mellékszolgáltatás |
| Zala vármegyei kormányhivatal (hatósági vizsgálóállomás) | Zalaegerszeg | Hivatalos | Nem ügyintéző, nem ad ajánlatot |
| Országos szereplők (autohonositas.hu, jarmuhonositas.hu, autougyintezes.hu) | országos | Erős kulcsszavas domain | Nincs helyi jelenlét a Keszthely–Hévíz térségben |

A helyi „autóhonosítás Keszthely / Hévíz / Gyenesdiás / Zala” keresésekben **dedikált, tartalmas honosítási oldal nem látható** (2026.12.08-i keresés alapján, nem helyezésmérés). Ez reális esélyt ad az élre kerülésre, de **első helyet nem lehet garantálni**: a Google helyi találatait a Cégprofil, a távolság, a vélemények és a tartalom együtt határozza meg.

### Célok (ambiciózus, nem ígéret)
- 3 hónap: indexelés, helyi kulcsszavakra első oldal a Search Console adatai szerint.
- 6–9 hónap: „autóhonosítás Keszthely / Zala” típusú keresésekben top 3, Cégprofil a helyi térképes találatok között – valós vélemények és saját tartalom mellett.

## 4. Teendő a döntés előtt
1. Kézi foglaltság-ellenőrzés a domain.hu-n a fenti listára (különösen: honositasatolzig.hu, autohonositaszala.hu, honositas-a-tol-z-ig.hu, autohonositaskeszthely.hu).
2. Wayback Machine-előélet a kiválasztottakra.
3. Ügyféllel: működési terület, ügyfélfogadás, telefonszám – ezek nélkül a helyi stratégia nem véglegesíthető.
