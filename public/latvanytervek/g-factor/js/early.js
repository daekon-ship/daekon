/* Korai jelzés: van JS, így a belépő animáció kezdőállapota villanás nélkül állítható.
   Biztonsági háló: ha a Motion nem töltődik be, 2,5 s után minden látható. */
(function (d) {
  d.classList.add('js');
  setTimeout(function () { d.classList.add('motion-done'); }, 2500);
})(document.documentElement);
