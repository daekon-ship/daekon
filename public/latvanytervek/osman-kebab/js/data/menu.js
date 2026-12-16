/* Osman Kebab – étlap (forrás: az üzlet termék- és árlistája, _forras/termek-es-arlista.xlsx, 2026. december)
 * prices: { csirke, borju, mix } – a Mix fele csirke, fele borjú.
 * double: „dupla hús” felár (tál +1200 Ft, pita/tortilla +800 Ft). deposit: visszaváltási díj.
 */
window.OSMAN_MENU = {
  priceNote: '',
  deliveryFee: 300,
  categories: [
    { id: 'tal', name: 'Gyrostálak', short: 'Tál' },
    { id: 'pita', name: 'Piták', short: 'Pita' },
    { id: 'tortilla', name: 'Tortilla (dürüm)', short: 'Tortilla' },
    { id: 'koret', name: 'Köretek', short: 'Köret' },
    { id: 'desszert', name: 'Baklava', short: 'Baklava' },
    { id: 'ital', name: 'Italok', short: 'Ital' }
  ],
  options: {
    meat: { label: 'Hús', choices: [{ id: 'csirke', name: 'Csirke' }, { id: 'borju', name: 'Borjú' }, { id: 'mix', name: 'Mix (csirke + borjú)' }] },
    double: { label: 'Extra' }
  },
  items: [
    /* TAL */
    { id: 'tal-sima', cat: 'tal', name: 'Tál – Sima', prices: { csirke: 3290, borju: 3690, mix: 3590 }, opts: ['meat', 'double'], double: 1200,
      desc: 'Hús, sült krumpli, csípős és majonézes öntet, répa, káposzta, saláta, hagyma.' },
    { id: 'tal-feta', cat: 'tal', name: 'Tál – Feta', prices: { csirke: 3490, borju: 3890, mix: 3790 }, opts: ['meat', 'double'], double: 1200,
      desc: 'Hús, sült krumpli, csípős és majonézes öntet, répa, káposzta, saláta, hagyma, feta.' },
    { id: 'tal-istanbul', cat: 'tal', name: 'Tál – Istanbul', prices: { csirke: 3590, borju: 3990, mix: 3890 }, opts: ['meat', 'double'], double: 1200,
      desc: 'Hús, sült krumpli, csípős és majonézes öntet, répa, káposzta, saláta, hagyma, feta, paprika, kukorica.' },

    /* PITA */
    { id: 'pita-sima', cat: 'pita', name: 'Pita – Sima', prices: { csirke: 2490, borju: 2690, mix: 2590 }, opts: ['meat', 'double'], double: 800,
      desc: 'Pitában: hús, sült krumpli, csípős és majonézes öntet, répa, káposzta, saláta, hagyma.' },
    { id: 'pita-feta', cat: 'pita', name: 'Pita – Feta', prices: { csirke: 2590, borju: 2790, mix: 2690 }, opts: ['meat', 'double'], double: 800,
      desc: 'Pitában: hús, sült krumpli, csípős és majonézes öntet, répa, káposzta, saláta, hagyma, feta.' },
    { id: 'pita-istanbul', cat: 'pita', name: 'Pita – Istanbul', prices: { csirke: 2790, borju: 2990, mix: 2890 }, opts: ['meat', 'double'], double: 800,
      desc: 'Pitában: hús, sült krumpli, csípős és majonézes öntet, répa, káposzta, saláta, hagyma, feta, paprika, kukorica.' },

    /* TORTILLA */
    { id: 'tortilla-sima', cat: 'tortilla', name: 'Tortilla – Sima', prices: { csirke: 2390, borju: 2590, mix: 2490 }, opts: ['meat', 'double'], double: 800,
      desc: 'Tortillában: hús, sült krumpli, csípős és majonézes öntet, répa, káposzta, saláta, hagyma.' },
    { id: 'tortilla-feta', cat: 'tortilla', name: 'Tortilla – Feta', prices: { csirke: 2490, borju: 2690, mix: 2590 }, opts: ['meat', 'double'], double: 800,
      desc: 'Tortillában: hús, sült krumpli, csípős és majonézes öntet, répa, káposzta, saláta, hagyma, feta.' },
    { id: 'tortilla-istanbul', cat: 'tortilla', name: 'Tortilla – Istanbul', prices: { csirke: 2690, borju: 2890, mix: 2790 }, opts: ['meat', 'double'], double: 800,
      desc: 'Tortillában: hús, sült krumpli, csípős és majonézes öntet, répa, káposzta, saláta, hagyma, feta, paprika, kukorica.' },

    /* KÖRETEK */
    { id: 'koret-krumpli', cat: 'koret', name: 'Sült krumpli', price: 950, opts: [], desc: 'Ropogós hasábburgonya, külön adagban.' },
    { id: 'koret-pita', cat: 'koret', name: 'Pirított pita', price: 850, opts: [], desc: 'Melegen pirított pita.' },

    /* DESSZERTEK */
    { id: 'baklava-pisztacia', cat: 'desszert', name: 'Pisztáciás baklava', price: 1200, opts: [], desc: 'Ropogós tészta, gazdag pisztáciás töltelék, szirupban.' },
    { id: 'baklava-csoki', cat: 'desszert', name: 'Csokis baklava', price: 1000, opts: [], desc: 'A klasszikus baklava csokis változata.' },

    /* ITALOK – deposit: visszaváltási díj */
    { id: 'ital-xixo', cat: 'ital', name: 'XIXO', price: 400, deposit: 50, opts: [], desc: 'Üdítő, + 50 Ft visszaváltási díj.' },
    { id: 'ital-hell', cat: 'ital', name: 'HELL energiaital', price: 500, deposit: 50, opts: [], desc: 'Energiaital, + 50 Ft visszaváltási díj.' }
  ]
};
