/* HONOSÍTÁS A-tól Z-ig – KÖZPONTI ÜGYFÉLADATOK
   Minden ügyféladat, szolgáltatás és elérhetőség itt módosítható.
   Ami null: még nincs megerősítve, az oldal "egyeztetés alatt" jelzést mutat.
   Ellenőrizve: 2026-12-07 (lásd RESEARCH.md). */
window.HAZ = {
  brand: "HONOSÍTÁS A-tól Z-ig",
  company: "HONOSÍTÁS A-tól Z-ig Szolgáltató és Kereskedelmi Kft.",
  companyShort: "HONOSÍTÁS A-tól Z-ig Kft.",
  contactPerson: "Kálóczi Tamás",
  contactRole: "ügyvezető",
  seat: "8315 Gyenesdiás, Móra Ferenc utca 15.",
  seatIsCustomerOffice: false, // csak az ügyfél megerősítése után legyen true
  taxNumber: "23069798-1-20",
  registryNumber: "20-09-071186",
  email: "tamas.kaloczi01@gmail.com",
  phone: null, // pl. "+36 30 000 0000" – bekérés alatt
  serviceArea: null, // pl. "Keszthely, Hévíz, Gyenesdiás és környéke" – megerősítendő
  servicesConfirmed: false, // true esetén eltűnnek az "egyeztetés alatt" jelölések

  services: [
    { id: "honositas", title: "Külföldi gépjárművek honosítása",
      text: "Az EU-ból behozott használt autó honosítási eljárásának előkészítése és végigkísérése, a külföldi okmányok átnézésétől kezdve." },
    { id: "forgalomba", title: "Magyarországi forgalomba helyezés",
      text: "A kormányablakos lépések előkészítése: forgalmi engedély, rendszám, törzskönyv – amikor minden feltétel teljesül." },
    { id: "regado", title: "Regisztrációs adó ügyintézése",
      text: "A NAV-eljárás előkészítése a jármű adatai alapján, hogy a forgalomba helyezés ne ezen akadjon el." },
    { id: "muszaki", title: "Műszaki vizsgával kapcsolatos ügyintézés",
      text: "Időpont, előkészítés és a vizsgához szükséges papírok – akkor is, ha a külföldi műszaki már lejárt." },
    { id: "eredetiseg", title: "Eredetiségvizsgálattal kapcsolatos ügyintézés",
      text: "Az előzetes eredetiségvizsgálat megszervezése, amely minden külföldről érkező használt járműnél kötelező lépés." },
    { id: "kormanyablak", title: "Kormányablakos ügyintézés",
      text: "Meghatalmazással intézhető okmányirodai ügyek, hogy ne Önnek kelljen sorban állnia." },
    { id: "kereskedelem", title: "Autóbehozatal és autókereskedelem",
      text: "A cég fő tevékenysége gépjármű-kereskedelem; a behozatal pontos tartalma egyeztetés alatt áll." }
  ]
};
