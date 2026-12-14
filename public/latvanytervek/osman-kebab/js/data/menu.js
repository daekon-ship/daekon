/* Osman Kebab – étlap-konfiguráció (látványterv V1)
 * Minden termék, ár és opció itt szerkeszthető; a felület ebből épül fel.
 *
 * ÁRAK: az ügyféltől kapott étlapfotó (_forras/osman-etlap.jpg) két oszlopa
 *   (csirke | borjú). A fotó dátuma nem ismert → aktualitásuk egyeztetendő.
 * status:   'etlap'        – szerepel a kapott étlapfotón
 *           'igazolt'      – friss (2026) saját Facebook-bejegyzés említi
 *           'egyeztetendo' – korábbi forrás említi, jelenlegi elérhetősége nem igazolt
 * price:    null = ár egyeztetés alatt (a végösszegbe nem számít bele)
 * demo:     true = bemutató opció, nem igazolt éttermi kínálat
 */
window.OSMAN_MENU = {
  priceNote: 'Árak az ügyféltől kapott étlapfotó alapján – aktualitásuk egyeztetés alatt.',
  categories: [
    { id: 'pita', name: 'Piták', illu: 'spit' },
    { id: 'tortilla', name: 'Dürüm / tortilla', illu: 'wrap' },
    { id: 'tal', name: 'Gyros- és kebabtálak', illu: 'tal', photo: 'tal-terasz' },
    { id: 'koret', name: 'Köretek', illu: 'fries' },
    { id: 'desszert', name: 'Desszertek', illu: 'baklava' },
    { id: 'ital', name: 'Italok', illu: 'glass' }
  ],

  /* Közös opciók. verified:false → a felületen „demó” jelölést kap. */
  options: {
    meat: {
      label: 'Hús', verified: true, source: 'étlapfotó: csirke és borjú oszlop',
      choices: [{ id: 'csirke', name: 'Csirke' }, { id: 'borju', name: 'Borjú' }]
    },
    side: {
      label: 'Köret a tálhoz', verified: false,
      note: 'A hasábburgonya a saját ételfotókon látszik, a bulgurt egy 2021-es interjú említi – a választhatóság egyeztetendő.',
      choices: [{ id: 'hasab', name: 'Hasábburgonya' }, { id: 'bulgur', name: 'Bulgur' }]
    },
    sauce: {
      label: 'Szósz', verified: false,
      note: 'Bemutató lista – a valódi szószkínálat egyeztetendő.',
      choices: [{ id: 'feher', name: 'Fehér szósz' }, { id: 'csipos', name: 'Csípős szósz' }, { id: 'mindketto', name: 'Mindkettő' }, { id: 'nelkul', name: 'Szósz nélkül' }]
    },
    extras: {
      label: 'Extra feltét', verified: false,
      note: 'Bemutató feltétek demóárral – a valódi feltétek és áraik egyeztetendők.',
      choices: [{ id: 'xhus', name: 'Extra hús', price: 900 }, { id: 'xfeta', name: 'Extra feta', price: 350 }, { id: 'xhagyma', name: 'Extra lilahagyma', price: 150 }]
    }
  },

  items: [
    /* PITA */
    { id: 'pita-sima', cat: 'pita', name: 'Pita – Sima', status: 'etlap', prices: { csirke: 2490, borju: 2690 }, opts: ['meat', 'sauce', 'extras'],
      desc: 'Az alapváltozat: friss pitában, csirke- vagy borjúhússal.' },
    { id: 'pita-feta', cat: 'pita', name: 'Pita – Feta', status: 'etlap', prices: { csirke: 2590, borju: 2790 }, opts: ['meat', 'sauce', 'extras'],
      desc: 'Fetával kiegészített pita, csirke- vagy borjúhússal.' },
    { id: 'pita-istanbul', cat: 'pita', name: 'Pita – Istanbul', status: 'etlap', prices: { csirke: 2790, borju: 2990 }, opts: ['meat', 'sauce', 'extras'],
      desc: 'A ház Istanbul-változata. Pontos összetétele egyeztetendő.' },
    { id: 'pita-mix', cat: 'pita', name: 'Pita – Mix', status: 'etlap', prices: { csirke: 2590, borju: 2590 }, opts: ['meat', 'sauce', 'extras'],
      desc: 'Mix-változat egységes áron. Pontos összetétele egyeztetendő.' },

    /* TORTILLA / DÜRÜM */
    { id: 'tortilla-sima', cat: 'tortilla', name: 'Tortilla – Sima', status: 'etlap', prices: { csirke: 2390, borju: 2590 }, opts: ['meat', 'sauce', 'extras'],
      desc: 'Tortillába tekerve, útközbe is kézbe illik.' },
    { id: 'tortilla-feta', cat: 'tortilla', name: 'Tortilla – Feta', status: 'etlap', prices: { csirke: 2490, borju: 2690 }, opts: ['meat', 'sauce', 'extras'],
      desc: 'Fetás tortilla, csirke- vagy borjúhússal.' },
    { id: 'tortilla-istanbul', cat: 'tortilla', name: 'Tortilla – Istanbul', status: 'etlap', prices: { csirke: 2690, borju: 2890 }, opts: ['meat', 'sauce', 'extras'],
      desc: 'A ház Istanbul-változata tortillában. Összetétele egyeztetendő.' },
    { id: 'tortilla-mix', cat: 'tortilla', name: 'Tortilla – Mix', status: 'etlap', prices: { csirke: 2490, borju: 2490 }, opts: ['meat', 'sauce', 'extras'],
      desc: 'Mix-változat egységes áron. Összetétele egyeztetendő.' },

    /* TÁLAK */
    { id: 'tal-sima', cat: 'tal', name: 'Tál – Sima', status: 'etlap', photo: 'tal-sotet', prices: { csirke: 3290, borju: 3690 }, opts: ['meat', 'side', 'sauce', 'extras'],
      desc: 'Egy dobozban hús, hasábburgonya, friss zöldség és szósz – ilyen tálak láthatók a saját fotóikon. Pontos összetétel egyeztetendő.' },
    { id: 'tal-feta', cat: 'tal', name: 'Tál – Feta', status: 'etlap', photo: 'tal-terasz', prices: { csirke: 3490, borju: 3890 }, opts: ['meat', 'side', 'sauce', 'extras'],
      desc: 'A tál fetával kiegészítve.' },
    { id: 'tal-istanbul', cat: 'tal', name: 'Tál – Istanbul', status: 'etlap', prices: { csirke: 3590, borju: 3990 }, opts: ['meat', 'side', 'sauce', 'extras'],
      desc: 'A ház Istanbul-tála. Pontos összetétele egyeztetendő.' },
    { id: 'tal-mix', cat: 'tal', name: 'Tál – Mix', status: 'etlap', prices: { csirke: 3590, borju: 3590 }, opts: ['meat', 'side', 'sauce', 'extras'],
      desc: 'Mix-tál egységes áron. Összetétele egyeztetendő.' },

    /* KÖRETEK */
    { id: 'koret-hasab', cat: 'koret', name: 'Hasábburgonya', status: 'egyeztetendo', price: null, opts: [],
      desc: 'A tálak mellett a fotókon is ott van. Külön rendelhetősége és ára egyeztetendő.' },
    { id: 'koret-bulgur', cat: 'koret', name: 'Bulgur', status: 'egyeztetendo', price: null, opts: [],
      desc: 'Egy 2021-es helyi interjú köretként említi. Jelenlegi elérhetősége egyeztetendő.' },

    /* DESSZERTEK – 2026. júniusi saját bejegyzés: pisztáciás, csokis, diós baklava */
    { id: 'baklava-pisztacia', cat: 'desszert', name: 'Pisztáciás baklava', status: 'igazolt', price: null, opts: [], tone: 'pistachio',
      desc: 'Az egyik a három baklava közül, amit az Osman 2026 nyarán újra kínált.' },
    { id: 'baklava-dio', cat: 'desszert', name: 'Diós baklava', status: 'igazolt', price: null, opts: [], tone: 'walnut',
      desc: 'Diós töltelékkel. Napi elérhetőségéről érdemes telefonon érdeklődni.' },
    { id: 'baklava-csoki', cat: 'desszert', name: 'Csokis baklava', status: 'igazolt', price: null, opts: [], tone: 'choco',
      desc: 'Csokis változat azoknak, akik a klasszikus mellé mást is kipróbálnának.' }

    /* ITALOK – nincs igazolt adat, a kategória üres állapotot mutat. */
  ]
};
