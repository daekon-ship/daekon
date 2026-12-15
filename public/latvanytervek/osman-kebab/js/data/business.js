/* Osman Kebab – vállalkozási adatok és működési beállítások (látványterv V1)
 * Később adminfelületről szerkeszthető struktúra. Minden, ami nincs megerősítve,
 * confirmed:false / null értéket kap, és a felület „egyeztetés alatt” jelzést mutat.
 */
window.OSMAN_BUSINESS = {
  name: 'Osman Kebab',
  founded: 2020,
  address: { street: 'Rákos utca 1.', zip: '2119', city: 'Pécel' },
  phone: { display: '+36 30 095 3880', href: 'tel:+36300953880' },
  links: {
    maps: 'https://www.google.com/maps/dir/?api=1&destination=Osman%20Kebab%2C%202119%20P%C3%A9cel%2C%20R%C3%A1kos%20utca%201.',
    facebook: 'https://www.facebook.com/profile.php?id=100063631058041',
    instagram: 'https://www.instagram.com/osmankebabpecel/'
  },

  /* Értékelések – platformonként külön, soha nem összevonva. */
  ratings: [
    { platform: 'Facebook', value: '94%', label: 'ajánlja', count: 54, countLabel: 'vélemény alapján · 1,6 E követő', checked: 'Facebook-oldal, 2026. december 15.' },
    { platform: 'Google', value: '4,5 / 5', label: 'átlag', count: null, countLabel: 'kb. 130–140 értékelés (külső összesítés)', checked: 'külső összesítésből – a pontos szám élesítés előtt ellenőrizendő' }
  ],

  /* Nyitvatartás. confirmed:false → nem jelenítünk meg nyitva/zárva állapotot. */
  hours: {
    confirmed: false,
    timezone: 'Europe/Budapest',
    /* Javasolt heti rend (a legfrissebb saját bejegyzés szerint) – megerősítendő. 0=vasárnap */
    weekly: {
      1: [['11:00', '20:00']], 2: [['11:00', '20:00']], 3: [['11:00', '20:00']],
      4: [['11:00', '20:00']], 5: [['11:00', '20:00']], 6: [['11:00', '17:00']], 0: []
    },
    sources: [
      { label: 'Saját Facebook-bejegyzés (megújult üzlet, 2026)', text: 'H–P 11:00–20:00 · Szo 11:00–17:00' },
      { label: 'Egy későbbi napi bejegyzés', text: 'aznap 11:00–19:00 – lehet napi eltérés' },
      { label: 'Címtár (FoodYas)', text: 'H–P 11:00–19:00' },
      { label: 'Vasárnap', text: 'zárva – megerősítendő' }
    ],
    holidays: [ /* { date: '2026-12-24', ranges: [['11:00','14:00']], note: 'Szenteste' } */ ],
    closures: [ /* { from: '2027-01-01', to: '2027-01-03', note: 'Évkezdő szünet' } */ ],
    orderWindow: null, /* pl. { lastOrderBeforeClose: 30 } – egyeztetendő */
    announcement: null /* pl. { text: 'Kedden karbantartás miatt zárva.', until: '2026-07-08' } */
  },

  /* Házhozszállítás – semmit nem találunk ki, minden egyeztetendő. */
  delivery: {
    phoneOrder: true,
    zones: [{ name: 'Pécel egész területe', since: '2026-02-18', fee: null, minOrder: null, eta: null }],
    fee: null,
    minOrder: null,
    eta: null,
    note: 'Terület az Osman Facebook-bejegyzése szerint (2026. február). Díj, minimális rendelési érték és idő egyeztetés alatt.'
  }
};
