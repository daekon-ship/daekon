# QA-jegyzet – HONOSÍTÁS A-tól Z-ig V1.0 (2026.12.07.)

Eszköz: Playwright (Python) + Google Chrome, helyi szerver. Szkriptek: `run.py` (11 szélesség, képernyőképek, túlcsordulás, konzol, külső kérések), `func.py` (93 működési ellenőrzés).

## 1. kör – funkcionális, tartalmi, technikai
Talált hibák: asztali menüben megjelenő mobil CTA (specifitás), az autó vonalrajza nem rajzolódott ki (Motion SVG-attribútum vs. inline stílus), „Vissza” gomb látszott az 1. lépésben (`hidden` felülírva), a magyar rendszám nem jelent meg (`none` transform-kulcskocka), a mobilmenü a fejléc backdrop-filtere miatt összecsuklott. Mind javítva.

## 2. kör – vizuális és UX
Javítva: zsúfolt 4 oszlopos űrlapsor → 2 oszlop; 7 narancs „Egyeztetés alatt” címke → egy kiemelt jelzés + halvány „Javasolt”; mobil demósáv rövidítve; mobilon a rendszámok és az illusztráció-felirat a rajz alá kerültek; lábléc-számok nem törnek; „meglepetések nélkül” ígéret törölve; bemutatkozó cím pontosítva; két gyenge kontrasztú felirat javítva.

## 3. kör – regresszió
11 szélesség: 0 hiba, 0 túlcsordulás, 0 külső kérés. 93/93 működési ellenőrzés OK. Reduced-motion OK. Kontraszt (WCAG): fő szövegpárok 5,2–17,2:1, legkisebb mért pár 5,17:1.
Teljesítmény (saját mérés): 257 KB / 9 kérés; mobil 4× CPU + lassú 4G: LCP ~1,2 s, CLS 0,003. Lighthouse nem futott (nincs telepítve, telepítésre nem volt hálózat).


---

# V1.1 – 2026. 12. 08.

Szkriptek: `run.py` (11 szélesség), `func2.py` (282 ellenőrzés), `perf.py` (teljesítmény), `srv.py` (helyi szerver). Böngésző: Google Chrome (Playwright). WebKit/Safari nem volt telepítve – iOS Safari nem tesztelt.

## 1. kör – jogi, tartalmi, funkcionális
Jogszabályi szövegek javítva (RESEARCH.md 2.). Hiba: a `.qf fieldset` flex-szabálya a zároló fieldsetre is hatott, ezért a lépésnavigáció és a folyamatsáv összeesett – javítva. 270/273 → a 3 „hiba” a saját 404-tesztem konzolüzenete volt, a teszt átszervezve.

## 2. kör – vizuális és UX
Mobilon a visszahíváskérő az ajánlatkérő elé került – a fő űrlap most előbb jön (grid-területek). Asztalin túl nagy rés a bal oszlopban – javítva. Hero: az autó és a rendszám az első képkockán teljes (200 ms-os képernyőkép ellenőrizve).

## 3. kör – regresszió
- 11 szélesség (320–1920): 0 konzolhiba, 0 túlcsordulás, 0 külső kérés.
- 282/282 működési ellenőrzés OK: 390 px, 1440 px és Samsung Galaxy S26 Ultra méretosztály (412×891, DPR 3,5, mobil UA, érintés) – menü, minden menüpont és CTA, mobil sáv, kategóriafüggő mezők, évjárat/kW szélső értékek, kizáró választások, visszalépés, összegzés, HTML-befecskendezés, csak telefon / csak e-mail, küldéskor nincs kérés és URL-változás, nincs tárolás, visszahívás, jogi oldalak, belső .md fájlok 404; JS nélkül (mezők tiltva, nincs kérés, nincs URL-paraméter); JS-hiba szimulációval (mezők zárolva, kényszerített submit-ot a CSP blokkolja); reduced-motion; billentyűzet.
- Kontraszt: minden mért szövegpár ≥ 5,17:1.
- Teljesítmény (3-3 mérés): S26-osztály 4× CPU + lassú 4G: LCP 1,34–1,42 s, CLS 0; 390 px ugyanígy: LCP 1,30–1,43 s, CLS 0; asztali: LCP 0,15–0,21 s. 278 KB, 10 kérés.
- **Lighthouse nem futott**: nincs telepítve, a környezetben csomagtelepítés tiltott. Pontszámot nem közlünk.
