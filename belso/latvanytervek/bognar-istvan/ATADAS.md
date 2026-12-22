# Bognár István – Villanyszerelő (Gyöngyös) – átadás

4. kör, 2026.12.22. Ügyfél-jóváhagyás nincs, éles domain nincs.
Előnézet: https://daekon-ship.github.io/daekon/latvanytervek/bognar-istvan/ (noindex)

## Irányok
- **A – Jegyzőkönyv (választott):** István a műszerével, előtte a lap, amin a pipák sorban meghúzódnak. A fő szolgáltatást (papír eladáshoz, kiadáshoz) azonnal érthetővé teszi.
- B – Végigfutó vezeték az oldalon: látványos, de villanyszerelőnél közhely, és nem a papírról szól.
- C – Piros műhelykocsi: jó fotók vannak hozzá, de a hibaelhárítást emelné ki, nem a felülvizsgálatot. Az anyag a Rólam és a Munkáim részbe került.

## 2–4. kör – Roland kérései
4. kör: István csak a nyitóképen látszik, máshol a munkája (kivágások a saját fotóiból); a logóból kikerült a neve.
Sokkal prémiumabb logó és oldal, jobb képelosztás, javított szövegek, kompaktabb oldal, a Munkáim mobilon ne legyen lapozós.
Mobil hossz 390 px-en: 7266 px helyett kb. 5650 px.

## Rendszer
- Betű: Host Grotesk, helyben. H1 54/42/36 px, H2 42/34/30, szöveg 17/16,5.
- Színek: éjzöld #0A1510, zöld #1A7048, arany #EDB548 (hívógomb, kiemelés), papír #F2F0E9, tinta #13201A.
- Töréspontok: 1300, 1000, 760 px. 760 alatt rögzített alsó sáv: Hívás + Messenger.
- Szolgáltatások: 4 képes panel, egyszerre egy nyitott (asztalon vízszintesen tágul, 1000 px alatt függőleges lista). JavaScript nélkül mind nyitva.
- Munkáim: 5 kép, kattintásra nagyítás (`<dialog>`).

## Mozgás (Motion, helyben, `js/motion.js`)
| Mi | Mikor | Hogyan |
|---|---|---|
| Nyitókép „felkapcsol” | betöltés | sötétből kivilágosodik, a szöveg felúszik |
| Jegyzőkönyv lapja, pecsét | görgetés | a lap felúszik, a pecsét rákerül |
| Műszeres fotó | görgetés | enyhe elmozdulás, csak asztalon |
| Szolgáltatáspanel | kattintás | kitágul (CSS) |
| Galéria | görgetés | elemenként, egyszer |

Csökkentett mozgásnál minden azonnal látszik. GSAP, WebGL, fizetős komponens nincs.

## Logó (4. kör)
**Roland 2026.12.22-én az arany villámos változatot választotta. István jóváhagyása még hiányzik.**
Az ügyfél logójának ötlete marad (izzó, átlós villám, zöld kör, alul ívelt „Villanyszerelés”), új rajzzal: vonalas izzó, arany villám a piros helyett, vékony arany gyűrű. Név nincs benne. Fájlok a `public/latvanytervek/bognar-istvan/logo/` mappában: pecsét (fő logó), profilkép, ikon, fekete-fehér, bélyegző. **A szín változott (piros → arany), ezt az ügyfélnek jóvá kell hagynia.**

## Fotók
Kizárólag az ügyfél Facebook-fotói, böngészőből lementve (kb. 780 px széles álló képek). Egységes színezést és élesítést kaptak, tartalmuk nem változott, AI-felskálázás nem volt. Élesítéshez az eredeti fájlok kellenek. A plombabontós képen a mérő száma elmosva. A borítókép második, kábelvágós fotója stockgyanús, ezért kimaradt. A földmunkás képből csak a felső rész van fent, ahol más ember nem látszik. A részletképek kisebb kivágások, ezért nagy monitoron lágyabbak.

## Honnan van az adat
- Szolgáltatások: 2024.05.04., 2024.07.13., 2025.01.21./02.09., 2025.02.25. bejegyzések és a szórólap.
- 40+ év, bemutatkozás: 2024.05.04.
- E.ON minősített, MVM Émász ajánlott szerelő, villamosbiztonsági felülvizsgáló, plombabontási engedély: borítókép.
- Terület: 2024.07.13. bejegyzés.
- A lakáseladás/kiadás **nem szerepel a Facebookján**; Roland közlése alapján került fel. Jogi állítás nincs az oldalon.
- A „Lakás, ház átvezetékelése” egy 2024.05.25-i nyereményjáték válaszlehetőségéből való.

Nyitott kérdések: `UGYFELKERDESEK.md`.
