/*
 * G-Factor – látványterv konfiguráció (fejlesztői)
 * ------------------------------------------------
 * Itt van minden olyan adat, amely ügyféljóváhagyásra vár.
 *
 *  approved: true  → igazolt, élesben megjelenhet
 *  approved: false → jóváhagyásra vár; csak bemutató módban látszik
 *                    (jelölve), élesben (demoMode: false) rejtve marad.
 *
 * Élesítés előtt: demoMode = false, és minden approved mezőt
 * az ügyfél válasza alapján kell beállítani. Lásd: ATADAS.md
 */
window.GF_CONFIG = {
  demoMode: true,

  contact: {
    // Nyilvános céges e-mail (nyilvános cégadat) – a megjelenítést az ügyfél hagyja jóvá.
    email: { value: 'gfactorkft@gmail.com', approved: false, note: 'Nyilvános céges cím – megjelenítés ügyfél-megerősítésre vár' },
    // Nyilvános adatbázisban szereplő szám – ügyfél-megerősítés nélkül élesben nem jelenik meg.
    phone: { value: '+36 20 384 0027', href: 'tel:+36203840027', approved: false, note: 'Ügyfél-megerősítésre vár' },
    // Székhely: NEM ügyfélfogadási iroda, amíg erre nincs megerősítés.
    seat: { value: '2100 Gödöllő, Ligeti Juliska utca 19.', approved: false, note: 'Székhely – ügyfélfogadásra nem megerősített' },
    clientReception: { approved: false, note: 'Van-e személyes ügyfélfogadás, és ha igen, hol?' }
  },

  // Csak a könyvelés igazolt (2026.12.08-i e-mail). A többi kategória jóváhagyásig nem igazolt szolgáltatás.
  services: [
    { id: 'vallalkozasok', title: 'Vállalkozások könyvelése', text: 'Kft.-k, bt.-k és más gazdasági társaságok folyamatos könyvelése.', approved: false },
    { id: 'ev', title: 'Egyéni vállalkozók könyvelése', text: 'Egyéni vállalkozások nyilvántartásainak vezetése.', approved: false },
    { id: 'ber', title: 'Bérszámfejtés', text: 'Munkavállalók bérének és járulékainak számfejtése.', approved: false },
    { id: 'bevallas', title: 'Adóbevallások', text: 'A vállalkozás működéséhez kapcsolódó bevallások elkészítése.', approved: false },
    { id: 'beszamolo', title: 'Éves beszámolók', text: 'Az üzleti év lezárása és az éves beszámoló összeállítása.', approved: false },
    { id: 'egyeztetes', title: 'Könyveléssel kapcsolatos egyeztetés', text: 'Kérdések átbeszélése a vállalkozás könyvelési ügyeiről.', approved: false }
  ],

  // Online együttműködés – csak ügyfél-megerősítés után kommunikálható (SEO-téma is).
  online: { approved: false },

  // Ügyfélspecifikus GYIK-válaszok. Az általános válaszok a HTML-ben vannak.
  faq: {
    online: {
      approved: false,
      answer: 'Az online együttműködés lehetőségeit (például a bizonylatok elektronikus átadását) az ügyféllel egyeztetjük; a végleges válasz az ő megerősítése után kerül ide.'
    }
  },

  about: {
    // Az ügyfél saját portréja: pl. { avif: 'img/gaal-eva.avif', webp: 'img/gaal-eva.webp', jpg: 'img/gaal-eva.jpg', alt: 'Gaál Éva Nikoletta' }
    portrait: null,
    // Az ügyfél saját bemutatkozó szövege (jóváhagyás után). Üresen a helyőrző látszik.
    intro: ''
  }
};
