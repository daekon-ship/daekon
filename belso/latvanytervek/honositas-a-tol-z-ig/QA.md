# QA-jegyzet – HONOSÍTÁS A-tól Z-ig V1.0 (2026.12.07.)

Eszköz: Playwright (Python) + Google Chrome, helyi szerver. Szkriptek: `run.py` (11 szélesség, képernyőképek, túlcsordulás, konzol, külső kérések), `func.py` (93 működési ellenőrzés).

## 1. kör – funkcionális, tartalmi, technikai
Talált hibák: asztali menüben megjelenő mobil CTA (specifitás), az autó vonalrajza nem rajzolódott ki (Motion SVG-attribútum vs. inline stílus), „Vissza” gomb látszott az 1. lépésben (`hidden` felülírva), a magyar rendszám nem jelent meg (`none` transform-kulcskocka), a mobilmenü a fejléc backdrop-filtere miatt összecsuklott. Mind javítva.

## 2. kör – vizuális és UX
Javítva: zsúfolt 4 oszlopos űrlapsor → 2 oszlop; 7 narancs „Egyeztetés alatt” címke → egy kiemelt jelzés + halvány „Javasolt”; mobil demósáv rövidítve; mobilon a rendszámok és az illusztráció-felirat a rajz alá kerültek; lábléc-számok nem törnek; „meglepetések nélkül” ígéret törölve; bemutatkozó cím pontosítva; két gyenge kontrasztú felirat javítva.

## 3. kör – regresszió
11 szélesség: 0 hiba, 0 túlcsordulás, 0 külső kérés. 93/93 működési ellenőrzés OK. Reduced-motion OK. Kontraszt (WCAG): fő szövegpárok 5,2–17,2:1, legkisebb mért pár 5,17:1.
Teljesítmény (saját mérés): 257 KB / 9 kérés; mobil 4× CPU + lassú 4G: LCP ~1,2 s, CLS 0,003. Lighthouse nem futott (nincs telepítve, telepítésre nem volt hálózat).
