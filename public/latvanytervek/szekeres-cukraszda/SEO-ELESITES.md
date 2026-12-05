# Szekeres Cukrászda – SEO-ellenőrzőlista élesítéshez

A látványterv most `noindex, nofollow, noarchive`. Élesítéskor:

1. A `robots` meta legyen `index, follow`, és a canonical mutasson a végleges domainre.
2. 301-es átirányítások a régi URL-ekről: `/tortenelem` → `/#tortenet`, `/cukraszat` → `/#kinalat`, `/kapcsolat` → `/#kapcsolat`, `/pályázat` → külön pályázati aloldal. A pályázati aloldal az EMVA-infoblokkal kötelező.
3. `sitemap.xml` és `robots.txt` kell. A Search Console-ban domain-ellenőrzés, majd a sitemap beküldése.
4. JSON-LD (`Bakery` + `CafeOrCoffeeShop` + `IceCreamShop`): a megerősített nyitvatartással `openingHoursSpecification` kerüljön bele. Ha lesz saját fotó, `image` is. `priceRange` csak az ügyfél megadása alapján.
5. Google Cégprofil: a név, a cím és a telefonszám mindenhol ugyanaz legyen. A nyitvatartás a cégprofilban és az oldalon egyezzen. Kategóriák: Cukrászda, Fagylaltozó, Kávézó.
6. Open Graph-kép 1200×630 px méretben, a saját fotóból. YouTube-borítóképet nem használunk.
7. Kulcsszavak a szövegben: cukrászda Mohács (title, description), fagylalt/fagyizó Mohács (kínálat), sütemény Mohács, Szekeres Cukrászda, tortarendelés Mohács (az „Alkalmi torta, rendezvény” blokk; rendelést a források szerint vállalnak).
8. Képek: WebP vagy AVIF, `srcset`, leíró alt szöveg, `loading="lazy"` a hajtás alatt.
9. Élesítés után Lighthouse-mérés a végleges domainen, terepi adatok (CrUX) 28 nap után.
10. A Facebook-vélemények kiválasztására az ügyfél jóváhagyásával kerüljön sor. Ha nem lesz jóváhagyás, maradjon a hivatkozás.
