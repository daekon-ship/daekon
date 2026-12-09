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
    // Telefon (+36 20 384 0027): az ügyfél 2026.12.09-én megerősítette – közvetlenül a HTML-ben.
    // Nyilvános céges cím – melyik e-mail kerüljön az oldalra, még egyeztetendő.
    email: { value: 'gfactorkft@gmail.com', approved: false, note: 'Melyik e-mail-cím legyen az oldalon? – ügyfél-megerősítésre vár' },
    // Székhely: NEM ügyfélfogadási iroda, amíg erre nincs megerősítés.
    seat: { value: '2100 Gödöllő, Ligeti Juliska utca 19.', approved: false, note: 'Székhely – ügyfélfogadásra nem megerősített' }
  },

  /*
   * Szolgáltatások, célcsoportok, terület, online együttműködés, tapasztalat (20+ év),
   * felelősségbiztosítás: az ügyfél 2026.12.09-i e-mailje alapján igazolt – közvetlenül a HTML-ben.
   */

  about: {
    // Az ügyfél saját, hosszabb bemutatkozó szövege (ha küld). Üresen a HTML-szöveg marad.
    intro: ''
  }
};
