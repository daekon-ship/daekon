/*
 * FOG-ALOM – tartalmi beállítások (DAEKON tölti fel, admin nincs).
 *
 * MUNKÁIM – alapértelmezetten REJTETT. Csak akkor jelenik meg (menüponttal együtt),
 * ha MUNKAIM_LATHATO = true ÉS van legalább egy munka. Üres galéria soha nem látszik.
 * Kizárólag saját, jogszerűen felhasználható, szükség esetén anonimizált fotó kerülhet ide
 * (a páciens nem azonosítható; a fogorvos partner hozzájárulása rögzítve).
 *
 * Minta egy munkára (képek: img/munkak/ mappába, 1600 px széles WebP ajánlott):
 * {
 *   cim: 'Teleszkópos fogpótlás, felső állcsont',
 *   leiras: 'Rövid szakmai leírás 1–2 mondatban.',
 *   kepek: [
 *     { src: 'img/munkak/teleszkop-01.webp', alt: 'Teleszkópos fogpótlás primer koronákkal, modellen' },
 *     { src: 'img/munkak/teleszkop-02.webp', alt: 'A kész kivehető rész szekunder koronákkal' }
 *   ]
 * }
 */
window.FOGALOM = {
  MUNKAIM_LATHATO: false,
  MUNKAK: []
};
