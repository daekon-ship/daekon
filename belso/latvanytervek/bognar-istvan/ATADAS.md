# Bognár István – Villanyszerelő (Gyöngyös) – átadás

2. kör, 2026.12.22. Ügyfél-jóváhagyás nincs, éles domain nincs.
Előnézet: https://daekon-ship.github.io/daekon/latvanytervek/bognar-istvan/ (noindex)

## Irányok
- **A – Jegyzőkönyv (választott):** István a műszerével, előtte a lap, amin a pipák sorban meghúzódnak. A fő szolgáltatást (papír eladáshoz, kiadáshoz) azonnal érthetővé teszi.
- B – Végigfutó vezeték az oldalon: látványos, de villanyszerelőnél közhely, és nem a papírról szól.
- C – Piros műhelykocsi: jó fotók vannak hozzá, de a hibaelhárítást emelné ki, nem a felülvizsgálatot. Az anyag a Rólam és a Munkáim részbe került.

## 2. kör – Roland kérései
Prémiumabb megjelenés, erősebb logó, jobb képelosztás, javított szövegek, kompaktabb oldal, a Munkáim mobilon nem lapozós.
Mobil hossz 390 px-en: 7266 px helyett kb. 5350 px; asztali: 5113 helyett 4100 px.

## Rendszer
- Betű: Host Grotesk, helyben. H1 50/40/34 px, H2 38/32/29, szöveg 17/16,5.
- Színek: éjzöld #0D1B14, zöld #208555 (a logóból), világoszöld #5CC494 (sötét alapon), piros #E23A35 (egy aláhúzás), papír #F3F4EF.
- Töréspontok: 1000, 760 px. 760 alatt rögzített alsó sáv: Hívás + Messenger.
- Szekciók: sötét nyitó, papír (eladás/kiadás), fehér (szolgáltatások), sötét galéria, papír (rólam), sötét kapcsolat + lábléc.
- Szolgáltatások: natív `<details>` lista, egyszerre egy nyitva; asztalon mellette a hozzá tartozó kép vált, mobilon a kép a soron belül van.

## Mozgás (Motion, helyben, `js/motion.js`)
| Mi | Mikor | Hogyan |
|---|---|---|
| Nyitókép és szöveg | betöltés | a kép lassan beáll, a sorok felúsznak, pipák sorban |
| Iratok | görgetés | a hátsó lapok szétnyílnak |
| Szolgáltatások | kattintás | sor kinyílik, kép áttűnik |
| Folyamat, galéria, képesítések | görgetés | elemenként, egyszer |

Csökkentett mozgásnál és JavaScript nélkül minden azonnal látszik. GSAP, WebGL, fizetős komponens nincs.

## Logó (2. kör)
Az ügyfél logójának továbbrajzolása: ugyanaz az izzó, piros villám, zöld kör és ívelt felirat. Tömör izzó vékony vonal helyett, zömökebb villám, a felirat a körrel egyívű, a villám nem ér bele. Kis mérethez felirat nélküli ikon, van fekete-fehér változat. Fájlok: `public/latvanytervek/bognar-istvan/logo/`.

## Fotók
Kizárólag az ügyfél Facebook-fotói, böngészőből lementve (kb. 780 px széles álló képek). Élesítéshez az eredeti fájlok kellenek. A plombabontós képen a mérő száma elmosva. A borítókép második, kábelvágós fotója stockgyanús, ezért kimaradt. A földmunkás képen más ember is látszik, ezért nincs fent.

## Honnan van az adat
- Szolgáltatások: 2024.05.04., 2024.07.13., 2025.01.21./02.09., 2025.02.25. bejegyzések és a szórólap.
- 40+ év, bemutatkozás: 2024.05.04.
- E.ON minősített, MVM Émász ajánlott szerelő, villamosbiztonsági felülvizsgáló, plombabontási engedély: borítókép.
- Terület: 2024.07.13. bejegyzés.
- A lakáseladás/kiadás **nem szerepel a Facebookján**; Roland közlése alapján került fel. Jogi állítás nincs az oldalon.
- A „Lakás, ház átvezetékelése” egy 2024.05.25-i nyereményjáték válaszlehetőségéből való.

Nyitott kérdések: `UGYFELKERDESEK.md`.
