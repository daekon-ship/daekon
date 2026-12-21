# Gazda Centrum – látványterv V2 (2026-12-21)
Link: https://daekon-ship.github.io/daekon/latvanytervek/gazda-centrum/ (ugyanaz, mint a V1-é). Statikus index.html + style.css + app.js, saját Barlow betűk.

## Miért V2
A tulajdonos szerint a V1 túl nagy volt, és a hívásban kértek fele sem valósult meg. A V2 kompakt (kisebb címek és térközök,
fülváltó a két nagy „ajtó” helyett, vízszintes képes kártyák), és sorra veszi a hívás kéréseit.

## A hívás kérései → hol vannak az oldalon
- Bemutató oldal, nem webshop, egy webcímen → egyoldalas, kosár nélkül; minden termék a gyártóhoz visz.
- Barkács + Kert, benne termékkörök képpel és rövid leírással → „Mit találsz nálunk?” Barkács/Kert fül, 5-5 kör + „Nem találod? Hívj fel”.
- Márkák logóval, logóra kattintva a márka termékei → márkasor (Krause, Gorilla, Hecht + 3 üres hely); kattintásra fiók 4 termékkel és gyártói linkkel.
  A termékkörök „Krause / Gorilla / Hecht termékek >” gombja is ide visz.
- Katalógus (Hecht, a hecht.hu-n fent van; Tibor lefotózza) → zöld katalógussáv 4 laphellyel + Hecht-kínálat link.
- Google-cégprofil → a nyitóban értékelésblokk (4,8 · 100+ vélemény, ellenőrizve 12-21), Vélemények / Útvonal; a végleges oldalon élő adat.

## Képek és források
- Krause: hivatalos logó (krause-systems.hu logo.svg) + Dopplo, Tribilo, Dubilo, Vario termékfotó a krause-systems.hu termékoldalairól.
- Gorilla: logó és 4 termékfotó (Glue Original, Super Glue, Tape Black, Wood Glue) a uk.gorillaglue.com-ról.
- Hecht: a hecht.hu robotvédelme tiltja a gépi letöltést (nem kerültük meg) → szóvédjegy és rajzolt kategóriahelyek.
- A lábléc jelzi: a márkanevek, logók, fotók a gyártók tulajdonai, hivatkozással. AI- vagy stockkép nincs.

## Tibortól kell
Saját logó; teljes márkalista; a valós termékkörök (Barkács/Kert); boltfotók a rajzolt helyekre; Hecht-logó és -fotók (vagy a gyártótól);
katalógusfotók; nyitvatartás; melyik gyártói termék van ténylegesen a boltban.

## Ellenőrzés
VQA 1440/768/390/360/320: 0 hiba (CLS 0,011), csak ajánlás (szövegbeli telefonlinkek) és egy határeset-kontraszt (megfelel).
Kattintásos próba: fülváltás, márkafiók (Krause/Gorilla/Hecht), JS-hiba nincs.
