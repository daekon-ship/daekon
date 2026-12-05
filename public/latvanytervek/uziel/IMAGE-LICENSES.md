# UZIEL látványterv – képforrások és licencek

**Első ellenőrzés:** 2026-12-04  
**Újraellenőrzés:** 2026-12-05 (05:58 UTC, a szakmai audit után) és 2026-12-05 (09:52 UTC, végső ellenőrzés: licenc, szerző, problémás sablonok, valamint az oldalon szereplő 5 licenclink és 8 Commons-fájllink, mind HTTP 200)
**Ellenőrzés módja:** minden képnél a Wikimedia Commons fájloldalának licenc-metaadatai (`extmetadata`: LicenseShortName, LicenseUrl, Artist, Credit) a Commons API-n keresztül, majd a kép tartalmának szemrevételezése (nincs vízjel, nincs AI-generált tartalom, nincs olajipari vállalat által közölt fotó).

**Kiválasztási szabályok:**
- csak CC0, közkincs, CC BY vagy CC BY-SA licenc
- csak kereskedelmi célra is szabadon felhasználható, módosítható képek
- legalább 2000 px szélesség
- olajipari vállalat szerzőként vagy forrásként nem szerepelhet

**Unsplash / Pexels:** a fejlesztői környezetből API-kulcs nélkül nem érhetők el (az Unsplash belső keresője 401-es hibát adott), ezért minden kép a Wikimedia Commonsról származik.

A fotók **illusztrációk**: nem az UZIEL projektjeit, termékeit vagy telephelyeit ábrázolják, és az oldal ezt jelzi is.

**Módosítások:** átméretezés (768, 1280 és 1920 px), WebP- és AVIF-tömörítés, a weboldalon sötétkék színátmenetes takaróréteg és kivágás. A CC BY-SA licencű képek módosított fájljai (`img/photo/…`) ugyanazon CC BY-SA licenc alatt érhetők el.

| Fájl a projektben | Téma / helye | Eredeti forrásoldal | Szerző | Licenc | Szükséges forrásmegjelölés |
|---|---|---|---|---|---|
| `img/photo/hero-offshore-*.webp/.avif` | Tengeri olajplatform – hero 1 | https://commons.wikimedia.org/wiki/File:Oil_Platform_Crew_Transfer.jpg | GuavaTrain | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) | Nem kötelező; az oldalon feltüntetve: „GuavaTrain · CC0” |
| `img/photo/hero-onshore-*.webp/.avif` | Szárazföldi fúrótorony éjszaka – hero 2 | https://commons.wikimedia.org/wiki/File:Drilling_rig_NV_(35231574420).jpg | BLM Nevada (U.S. Bureau of Land Management) | Közkincs (amerikai szövetségi kormányzati mű) | Nem kötelező; feltüntetve: „BLM Nevada · Public domain” |
| `img/photo/hero-pumpjack-*.webp/.avif` | Himbás kutak naplementében (Lost Hills, Kalifornia) – hero 3 | https://commons.wikimedia.org/wiki/File:Pumpjacks.JPG | Arne Hückelheim | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) | **Kötelező:** „Arne Hückelheim · CC BY-SA 3.0” + licenclink + a módosítás jelzése |
| `img/photo/hero-fpso-*.webp/.avif` | SeaRose FPSO ellátóhajókkal – hero 4 és a „Fókuszunk” fotósáv | https://commons.wikimedia.org/wiki/File:SeaRose_FPSO_and_offshore_support_vessels.jpg | Berardo62 (Flickr) | [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/) | **Kötelező:** „Berardo62 · CC BY-SA 2.0” + licenclink + a módosítás jelzése |
| `img/photo/app-offshore-*.webp/.avif` | Északi-tengeri gázplatform (D15-A) – Alkalmazások és a Kapcsolat szekció halvány háttere | https://commons.wikimedia.org/wiki/File:North_Sea_Oil_Rig_(7573694644).jpg | Gary Bembridge | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) | **Kötelező:** „Gary Bembridge · CC BY 2.0” + licenclink |
| `img/photo/app-fpso-*.webp/.avif` | Kizomba A FPSO – Alkalmazások | https://commons.wikimedia.org/wiki/File:Kizomba_A.jpg | Depepel | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) | **Kötelező:** „Depepel · CC BY-SA 4.0” + licenclink + a módosítás jelzése |
| `img/photo/app-onshore-*.webp/.avif` | Szárazföldi fúrótorony, Cseleken-félsziget – Alkalmazások | https://commons.wikimedia.org/wiki/File:Oil_drilling_rig_on_the_Cheleken_Peninsula.jpg | Allan Mustard | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) | **Kötelező:** „Allan Mustard · CC BY-SA 4.0” + licenclink + a módosítás jelzése |
| `img/photo/app-hose-*.webp/.avif` | Tömlődobok egy tengeri üzemanyag-elosztó hajón – Alkalmazások | https://commons.wikimedia.org/wiki/File:US_Navy_090818-N-3392B-002_The_Military_Sealift_Command_offshore_petroleum_distribution_system_ship_MV_Vice_Adm._K.R._Wheeler_(foreground)_and_Military_Sealift_Command_tanker_USNS_Lawrence_H._Gianella_(background)_practice_runn.jpg | U.S. Navy, fotó: Edward Baxter | Közkincs (amerikai szövetségi kormányzati mű) | Nem kötelező; feltüntetve. A katonai fotó nem jelenti az amerikai haditengerészet támogatását vagy jóváhagyását. |

**Újraellenőrzés eredménye (2026-12-05):** a Commons API-ból mind a 8 fájlnál újra lekértük a licencet, a szerzőt, a méretet és a fájlhoz kapcsolt sablonokat (törlési javaslat, copyvio, hiányzó forrás vagy licenc, sikertelen Flickr-ellenőrzés).

| Fájl | Licenc (API) | Szerző (API) | Eredeti méret | Problémás sablon |
|---|---|---|---|---|
| Oil_Platform_Crew_Transfer.jpg | CC0 | GuavaTrain | 4000×3000 | nincs |
| Drilling_rig_NV_(35231574420).jpg | Public domain | BLM Nevada | 4032×3024 | nincs (Flickr-ellenőrzés sablon megvan) |
| Pumpjacks.JPG | CC BY-SA 3.0 | Arne Hückelheim | 3821×1777 | nincs |
| SeaRose_FPSO_and_offshore_support_vessels.jpg | CC BY-SA 2.0 | Berardo62 | 3008×2000 | nincs (Flickr-ellenőrzés sablon megvan) |
| North_Sea_Oil_Rig_(7573694644).jpg | CC BY 2.0 | Gary Bembridge | 4896×3672 | nincs (Flickr-ellenőrzés sablon megvan) |
| Kizomba_A.jpg | CC BY-SA 4.0 | Depepel | 2272×1704 | nincs |
| Oil_drilling_rig_on_the_Cheleken_Peninsula.jpg | CC BY-SA 4.0 | Allan Mustard | 4032×3024 | nincs |
| US_Navy_090818-N-3392B-002_….jpg | Public domain | U.S. Navy, Edward Baxter | 2496×1664 | nincs |

Az alternatív szövegek (EN és HU) mind a 8 képnél a kép valódi tartalmát írják le, és mindegyik jelzi, hogy illusztrációs fotóról van szó.

**Hol jelenik meg a forrásmegjelölés az oldalon:**
- **Hero:** a jobb felső sarokban az aktuális kép szerzője és licence (mobilon a hero alatt).
- **Alkalmazások:** minden fotó alatt.
- **„Fókuszunk” fotósáv:** a jobb alsó sarokban.
- **Lábléc:** „Photo sources and licences / Fotók forrása és licence” – teljes lista linkekkel és a módosítás jelzésével.

**Megjegyzések:**
- A fotók egyes iparági létesítményeket ábrázolnak (Holstein, SeaRose, Kizomba A). Ezek magánszemélyek által készített és szabad licenccel közzétett felvételek, nem a létesítmények üzemeltetőinek fotói. A létesítmények nevét az oldal nem emeli ki, és nem állít kapcsolatot az UZIEL és az üzemeltetők között.
- A fenti licencek nem érintik a fotókon esetleg látható védjegyeket. A képeken nincs kiemelt cégembléma.
- Az eredeti, nagy felbontású letöltések és a jelöltlista (107 kép, licencszűrés után) a `uziel-kepek` munkaágon készültek, az ideiglenes GitHub Actions munkafolyamattal. A végleges oldal csak az `img/photo/` alatti optimalizált fájlokat használja.
- **Élesítés előtt** javasolt az ügyfél saját fotóival vagy kifejezetten licencelt képekkel kiegészíteni vagy cserélni.
