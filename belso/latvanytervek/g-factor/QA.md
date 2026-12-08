# G-Factor V1.0 – tényleges QA-eredmények (2026.12.09., helyi Playwright + Chrome)

Futtatva: `_forras/qa.py`, `_forras/audit.py`, `_forras/perf.py` a `public/` mappát kiszolgáló helyi szerveren.

| Szélesség | Konzolhiba | Vízsz. túlcsordulás | Menü (nyit / Esc / ugrás) | Asztali nav | GYIK | Űrlap: üres → hibák | Űrlap: helyes → demó-visszajelzés |
|---|---|---|---|---|---|---|---|
| 320 | 0 | 0 px | ✓ / ✓ / ✓ | – | ✓ | 5 hiba, fókusz: f-nev | ✓ |
| 360 | 0 | 0 px | ✓ / ✓ / ✓ | – | ✓ | 5 hiba, fókusz: f-nev | ✓ |
| 390 | 0 | 0 px | ✓ / ✓ / ✓ | – | ✓ | 5 hiba, fókusz: f-nev | ✓ |
| 412 | 0 | 0 px | ✓ / ✓ / ✓ | – | ✓ | 5 hiba, fókusz: f-nev | ✓ |
| 430 | 0 | 0 px | ✓ / ✓ / ✓ | – | ✓ | 5 hiba, fókusz: f-nev | ✓ |
| 768 | 0 | 0 px | ✓ / ✓ / ✓ | – | ✓ | 5 hiba, fókusz: f-nev | ✓ |
| 1024 | 0 | 0 px | – | ✓ | ✓ | 5 hiba, fókusz: f-nev | ✓ |
| 1280 | 0 | 0 px | – | ✓ | ✓ | 5 hiba, fókusz: f-nev | ✓ |
| 1440 | 0 | 0 px | – | ✓ | ✓ | 5 hiba, fókusz: f-nev | ✓ |
| 1920 | 0 | 0 px | – | ✓ | ✓ | 5 hiba, fókusz: f-nev | ✓ |

## Kiegészítő audit
- Kontraszt (számított szöveg/háttér, WCAG AA): 390 px – 0 hiba; 1440 px – 0 hiba; mobilmenü – 0 hiba (minden GYIK-panel nyitva).
- Billentyűzet: az első 14 tabulátor-állomás mindegyikén 2 px-es folytonos fókuszkeret.
- prefers-reduced-motion: iratlapok átlátszósága 1, rejtett felúszó elem: 0.
- JavaScript nélkül: rajz látható (1), GYIK-válaszok nyitva: True, túlcsordulás 0 px, demó-jelzés: True.
- Hiányzó horgony: 0 · H1: 1 db · sütik: 0 · localStorage: 0.
- Betöltött betűk: Lora normal, Lora italic, Manrope normal. (2026.12.09-i betűcsere után újrafuttatva: 10 szélesség, 0 konzolhiba, 0 px túlcsordulás, 0 kontraszthiba.)
- Aloldalak (impresszum, adatkezelés, logók) 320 és 1440 px: HTTP 200, 0 konzolhiba, 0 px túlcsordulás, 0 hibás kép.
- Éles mód szimulálva (`demoMode: false`): bemutató sáv, jóváhagyásra váró szolgáltatások, e-mail/telefon/székhely, fejlesztői jelölések rejtve; GYIK online-válasza az általános szöveg.

## Teljesítmény (helyi mérés, CPU 4× lassítás, 150 ms késleltetés, 1,6 Mbit/s)

| | LCP | CLS | Leglassabb interakció (INP-közelítés) | Átvitt adat | Kérések |
|---|---|---|---|---|---|
| Mobil 390 | 1,87 s | 0,002 | 160 ms | 351 KB | 14 |
| Asztali 1440 | 1,68 s | 0,003 | 104 ms | 358 KB | 14 |

Nem terepi (CrUX) adat; éles tárhelyen (HTTP/2, gzip) újramérendő.

## Nem futtatott / nem ellenőrzött
- Valós eszközös (iOS Safari, Android Chrome) teszt – csak Chrome-motoros emuláció.
- Képernyőolvasós (NVDA/VoiceOver) végigjárás – csak szerkezeti ellenőrzés (címsorok, aria-attribútumok, fókusz).
- Konkurens oldalak képernyőképe – hálózati korlát miatt.
- A publikált GitHub Pages-változat ellenőrzése: lásd a zárójelentést.
