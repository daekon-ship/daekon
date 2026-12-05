# UZIEL – tényellenőrző táblázat (BELSŐ, nem publikus)

Állapot: 2026-12-05, V4.4 (végső kör: a tömlőbontás és a vizsgálatok mindenhol „support / támogatás”; „design circumstances” → „definition of test conditions”, D14 szándéka szerint). Forrás: „Uziel Ltd – Flexible hose engineering” prezentáció (16 dia, 2026-07-08), valamint a cégadatok (névjegy: 16. dia).
Jelölés: **D#** = a prezentáció diája · **Cég** = cégadat · **Lev.** = a diákból levezetett megfogalmazás (ügyféllel jóváhagyatandó) · **Szerk.** = szerkesztői keretszöveg, nem szakmai állítás.

## Cégadatok
| Állítás az oldalon | Forrás | Megjegyzés |
|---|---|---|
| Uziel Ltd. / UZIEL Kft., Jozsef David / Dávid József | D16 | A „Engineering Consultant / Mérnöki tanácsadó” beosztás a brief alapján. |
| 6791 Szeged, Majális utca 15. | D16 | „Address / Cím” (nem „Office/Iroda”). |
| +36 30 399 7873, kft.uziel@gmail.com | D16 | tel: és mailto: link. |
| „bridging the gap between qualification testing and real service conditions” | D16 | about.statement, hero/band szlogen. |
| JSON-LD | D16 | Név, cím, telefon, e-mail; `availableLanguage` törölve. |

## Hero, rólunk, fókusz
| Kulcs | Állítás | Forrás |
|---|---|---|
| hero.title | Engineering Beyond Qualification. | Szerk. (D5 „Engineering implication” alapján) |
| hero.sub | flexible hose engineering … oil & gas, offshore and industrial | D1, D7 (Lev.: „offshore”) |
| hero.refs | API 7K · 16C · 17K · Marine & Industrial Systems | D1 |
| about.p1 | Standard qualification demonstrates compliance; elevated temperature, hot fluids, pulsation, combined loading | D5 |
| about.p2b | engineering support for API 7K/16C/17K; qualification programmes, performance evaluation; discrepancies, materials and construction | D2 |
| gap táblázat | Elevated temperature → relaxation, reduced stiffness; high-temperature fluid → ageing → lifetime estimation; pulsation → cyclic stress concentration; combined loading → non-linear response | D5 |
| gap.note | calculations, testing, hose dissection, field experience studies | D3, D6 |
| band.quote | Standard qualification demonstrates compliance. Field conditions may introduce additional performance mechanisms. | D5 |
| fact.focus | rubber and thermoplastic composite hoses, high-pressure flexible systems | D6 |
| fact.scope | design, calculations, end terminations, testing and qualification support, failure investigation, quality systems | D6, D8, D9, D11, D13, D14 |

## Szolgáltatások (8 lenyíló)
| Kulcs | Forrás |
|---|---|
| s1 Flexible Hose Design & Development: design studies & calculation methodologies; smooth bore liner helix-reinforced; rough bore stainless steel carcass; prototype; third-party design verification | D10, D6 |
| s2 Structural & Mechanical: termination zone deformation; residual stress; load redistribution; non-linear combined loading; FEA support (hose body and end terminations) | D4, D5, D8 |
| s3 Materials: temperature/fluid effects; relaxation; ageing & lifetime; fluid compatibility & permeability testing support; material specifications | D3, D5, D8, D9, D14 |
| s4 Failure Investigation: dissection, analysis, evaluation; field experience studies; qualification vs field discrepancies | D2, D3, D6, D8 |
| s5 Testing & Qualification Support: FAT & type testing; API 7K/16C/17K programmes incl. API RP 17B-related support; material qualification (design circumstances, sample preparation, evaluation); fatigue & S-N; lifetime | D14 (a dián „(17B)”, az oldalon „API RP 17B”) |
| s6 Quality & Process Development: QMS aligned with ISO 9001 and API Spec Q1; manufacturing and qualification procedures; engineering methodologies and calculation frameworks | D9, D8 — „aligned with”, nem tanúsítvány |
| s7 Advanced Engineering Calculations: burst, stiffness, MBR, utilisation, tolerances, helix geometry, collapse, heat tracing, buoyancy | D11, D12 |
| s8 End Termination Engineering: epoxy-bonded (factory, retrospectively applied); swaged; mechanical loading; pressure/temperature; cyclic | D13, D3 |

## Üzemi viselkedés, keresztmetszet, számítások
| Kulcs | Forrás |
|---|---|
| field.p, field.a–c (A, B, C) | D4 |
| xsec sima/nem sima belső felület, rétegnevek | D10 (Lev.: rétegek egyszerűsítve; ábrafelirat: „Simplified engineering schematic for illustration only…”) |
| calc.c1–c6 | D11 |
| calc.s1–s4 (incl. electrical and thermal parameter evaluation) | D12 |

## Alkalmazások
| Kulcs | Állítás | Forrás |
|---|---|---|
| app.offshore / app.onshore | Offshore / Onshore Oil & Gas | **Lev.** az API 7K/16C/17K hatókörből (D1, D7) — kérdés a CLIENT-QUESTIONS-ban |
| app.fpso | Offshore Hose Systems: experience with offshore hose systems | D15 |
| app.marine | Design, manufacturing and qualification support for marine hoses to the GMPHOM 2009 industry guidance | D7, D15 — GMPHOM = OCIMF iránymutatás |
| app.bunker | Bunkering hose assemblies: design and development, manufacturing and qualification support | D15 — **szabványszám szándékosan elhagyva** (EN 1756/1765 tisztázandó) |
| app.swi | Seawater intake hoses, including experience with API 17K-certified hoses | D7, D15 — külön a GMPHOM-tól; nem állítja, hogy az Uziel tanúsít |
| app.float | Self-floating hose systems; buoyancy calculations | D7, D12 |
| app.drag | Drag-chain operations | D7 |
| app.heat | Heat tracing, electrical and thermal parameter evaluation | D7, D12 |
| app.hpi | API 7K/16C/17K high-pressure applications | D7 |

## Vizsgálat és minősítés
| Kulcs | Forrás |
|---|---|
| flow.1–6 | D10, D11, D14 — **szemléltető áttekintés** (flow.note), nem kötelező cégeljárás |
| test.p1–p4 | D14, D6 |
| test.m1–m8 (H2S, RGD, fluid compatibility, permeability, accelerated ageing, S-N, dynamic fatigue, lifetime) | D14 — mindenhol „support”, saját labor nincs állítva |

## Ellenőrzött szabványnevek (2026-12-05, webes ellenőrzés)
- API Spec 7K: Drilling and Well Servicing Equipment · API Spec 16C: Choke and Kill Equipment · API Spec 17K: Bonded Flexible Pipe · API RP 17B: Recommended Practice for Flexible Pipe · API Spec Q1 · ISO 9001.
- GMPHOM 2009: OCIMF „Guide to Manufacturing and Purchasing Hoses for Offshore Moorings” – iparági iránymutatás, nem szabvány.
- EN 1765: gumitömlő-szerelvények olaj szívásához és szállításához. EN 1756 ebben a tárgykörben nem azonosítható → az oldalról törölve.

## Szándékosan NEM szerepel az oldalon
- Tanúsítvány birtoklása, akkreditáció, saját laboratórium, ügyfélnevek, projektnevek, számadatok, évszámok, statisztikák.
- „layer-by-layer”, „most often”, „interlocked carcass”, „steel helix”, megismételhetőségi ígéret — az audit szerint eltávolítva.
