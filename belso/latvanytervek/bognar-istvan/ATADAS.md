# Bognár István – Villanyszerelő (Gyöngyös) – átadás

1. kör, 2026.12.22. Ügyfél-jóváhagyás nincs, éles domain nincs.
Előnézet: https://daekon-ship.github.io/daekon/latvanytervek/bognar-istvan/ (noindex)

## Irányok
- **A – Jegyzőkönyv (választott):** István a műszerével, előtte a lap, amin a pipák sorban meghúzódnak. A fő szolgáltatást (papír eladáshoz, kiadáshoz) azonnal érthetővé teszi.
- B – Végigfutó vezeték az oldalon: látványos, de villanyszerelőnél közhely, és nem a papírról szól.
- C – Piros műhelykocsi: jó fotók vannak hozzá, de a hibaelhárítást emelné ki, nem a felülvizsgálatot. Az anyag a Rólam és a Munkáim részbe került.

## Rendszer
- Betű: Red Hat Display (címek), Red Hat Text (szöveg), helyben. H1 44/37/31 px, H2 34/27, szöveg 17/16,5.
- Színek: zöld #208555 (a logóból), mély #123A27, piros #D92B26 (csak hangsúly), tinta #14251C, halvány #F3F7F4.
- Töréspontok: 1240, 1000, 760 px. 760 alatt rögzített alsó sáv: Hívás + Messenger.
- Szekciók: nyitó, eladás/kiadás, szolgáltatások, munkáim, rólam, kapcsolat.

## Mozgás (Motion, helyben, `js/motion.js`)
| Mi | Mikor | Hogyan |
|---|---|---|
| Nyitókép kinyílik | betöltés | alsó maszk |
| Lap becsúszik, pipák sorban | betöltés | onnan vezet a jegyzőkönyvek listájához |
| Folyamat, jegyzőkönyvek, képesítések | görgetés | elemenként, egyszer |

Csökkentett mozgásnál és JavaScript nélkül minden azonnal látszik. GSAP, WebGL, fizetős komponens nincs.

## Logó
Az ügyfél saját logója vektorosan újrarajzolva: ugyanaz az izzó, villám, zöld és felirat. Változás: a villám hegye nem vág a feliratba, vékony rés választja el az izzótól, a sugarak szimmetrikusak. Kis mérethez felirat nélküli ikon, van fekete-fehér változat is. Fájlok: `public/latvanytervek/bognar-istvan/logo/`.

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
