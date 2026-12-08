/* HONOSÍTÁS A-tól Z-ig – KÖZPONTI ÜGYFÉLADATOK
   Minden ügyféladat, szolgáltatás és elérhetőség itt módosítható.
   Ami null: még nincs megerősítve, az oldal "egyeztetés alatt" jelzést mutat.
   Ellenőrizve: 2026-12-08 (lásd RESEARCH.md). */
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
  phone: "06 30 309 8301", // az ügyfél adta meg levélben (2026-12-08)
  serviceArea: null, // pl. "Keszthely, Hévíz, Gyenesdiás és környéke" – megerősítendő
  servicesConfirmed: true, // a szolgáltatási kört az ügyfél levélben megadta

  /* A szolgáltatási kör Kálóczi Tamás levele alapján (2026.12.08.). Az első tétel kiemelt. */
  services: [
    { id: "teljes", lead: true, title: "Külföldi gépjárművek teljes körű ügyintézése",
      text: "A külföldről hozott autó minden lépése egy kézben: a papírok átnézése, a honosítás, szükség esetén a vámolás és az időszakos műszaki vizsgálat, az eredetiségvizsgálat, a regisztrációs adó, végül a forgalomba helyezés.",
      tags: ["honosítás", "vámolás, ha szükséges", "regisztrációs adó", "eredetiségvizsgálat", "forgalomba helyezés"] },
    { id: "forgalomba", title: "Magyarországi forgalomba helyezés",
      text: "A forgalmi engedély, a törzskönyv és a magyar rendszám kiadásához szükséges ügyintézés, amikor minden feltétel teljesül." },
    { id: "vamolas", title: "Vámolás",
      text: "Ha a jármű behozatalához vámkezelés szükséges – jellemzően az Európai Unión kívülről, például Svájcból vagy az Egyesült Államokból érkező autónál –, a vámkezelést is intézzük." },
    { id: "eredetiseg", title: "Eredetiségvizsgálat",
      text: "Az eredetiségvizsgálat megszervezése és az ahhoz szükséges papírok előkészítése, amennyiben az adott ügyben szükséges." },
    { id: "atiras", title: "Átírás",
      text: "Magyar rendszámos autó tulajdonosváltásának ügyintézése adásvétel, öröklés vagy ajándékozás után." },
    { id: "rendszam", title: "Rendszámpótlás és rendszámcsere",
      text: "Új rendszámtábla elveszett, ellopott vagy megrongálódott tábla helyett, illetve rendszámcsere ügyintézése." }
  ]
};
