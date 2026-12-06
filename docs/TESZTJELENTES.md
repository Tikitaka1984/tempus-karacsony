# Tesztjelentés – TEMPUS: A szabadság évei 0.1 (1830–1849)

Dátum: 2026. november 27. · Környezet: Linux, Node v22.23.5, Google Chrome for Testing 153 (Playwright-emuláció).

## Összesítés

| Ellenőrzés | Eredmény |
|---|---|
| TypeScript-típusellenőrzés + éles build (`npm run build`) | sikeres |
| Egységtesztek (Vitest) | 47 / 47 sikeres |
| Végponttól végpontig tesztek (Playwright, 5 nézet) | 48 / 48 sikeres (2 csak telefonos teszt asztali nézetben kihagyva) |
| Konzolhibák a teljes játékút alatt | nincs (a teszt ellenőrzi) |
| Vízszintes görgetés mind az öt nézetben | nincs (a teszt ellenőrzi) |

## Egységtesztek

**app.test.tsx**

- ✅ felület › eligazítással indul, majd a reformkori kapu a pozsonyi országgyűlésbe visz
- ✅ felület › a tanú meghallgatása után a bizonyíték a tárba kerül
- ✅ felület › a „Következő lépés” jelzi a hiányzó nyomot, majd a megnyílt feladványokhoz vezet
- ✅ felület › a szabadságharc kapuja március 15-ére, a nyomdába visz

**content.test.ts**

- ✅ tartalomcsomag › nincs hibás hivatkozás
- ✅ tartalomcsomag › terjedelem: reformkor (2 helyszín, 7 feladvány) és 1848–49 (4 helyszín, 10 feladvány), térképpel
- ✅ tartalomcsomag › az érettségi minimumkövetelmény topográfiája és évszámai szerepelnek
- ✅ tartalomcsomag › minden tanúnak és jelenetnek van képfájlja a projektben
- ✅ tartalomcsomag › minden feladványnak van tankönyvi hivatkozása és két tippje
- ✅ tartalomcsomag › a fiktív és a tankönyvi elemek meg vannak különböztetve
- ✅ tartalomcsomag › a válaszlehetőségek hossza kiegyensúlyozott (a leghosszabb legfeljebb kétszerese a legrövidebbnek)
- ✅ tartalomcsomag › a validátor jelzi a hibás hivatkozást
- ✅ térképek › minden pont a térképen belül van, és a pontok nem fedik egymást (920 px széles térképen ≥ 29 px)

**export.test.ts**

- ✅ eredmény-export › Claude-artifactban a downloads képességgel ment, JSON tartalommal
- ✅ eredmény-export › ha a néző elutasítja a mentést: „declined”
- ✅ eredmény-export › önálló HTML-fájlban sima böngészős letöltés

**persistence.test.ts**

- ✅ mentés › üres tárolónál üres eredmény
- ✅ mentés › mentés és visszatöltés
- ✅ mentés › sérült mentés: biztonságos újrakezdés tájékoztatással
- ✅ mentés › hiányos szerkezetű mentés elutasítva
- ✅ mentés › korábbi verziójú mentés: új játék, verzióra utaló üzenettel
- ✅ mentés › törlés

**rules.test.ts**

- ✅ pontozás › fejezetenkénti és teljes maximum
- ✅ pontozás › első próbálkozás teljes, második fele, utána 0
- ✅ pontozás › hibátlan reformkori végigjátszás: 145 pont, a fejezet lezárva, a játék még nem
- ✅ pontozás › hibátlan 1848–49-es végigjátszás: 190 pont
- ✅ pontozás › mindkét fejezet: 335 pont, a játék befejezve
- ✅ pontozás › tippenként 2 pont levonás (legfeljebb 2 tipp), és csökken az önállóság
- ✅ pontozás › hibás döntés után célzott visszajelzés, csökkentett pont
- ✅ pontozás › két kötelező bizonyítéknál egy is kevés
- ✅ pontozás › megoldott ügy ismétlése nem növeli a pontot (nem farmolható)
- ✅ pontozás › nem birtokolt bizonyíték nem csatolható
- ✅ zárolás és állapotátmenetek › feladvány bizonyíték nélkül zárolt, és zárolt feladványra nem lehet dönteni
- ✅ zárolás és állapotátmenetek › a tér négy tanújának közös vallomása csak mind a négy meghallgatása után jár
- ✅ zárolás és állapotátmenetek › zárolt → elérhető → folyamatban → megoldva
- ✅ zárolás és állapotátmenetek › mindkét időkapu nyitva az elején, a további helyszínek feltételhez kötöttek
- ✅ zárolás és állapotátmenetek › a fejezet lezárása csak a fejezet összes feladványa után nyílik meg
- ✅ zárolás és állapotátmenetek › újrakezdés: tiszta állapot, a mozgásbeállítás megmarad
- ✅ döntésellenőrzés › párosítás: hiányos vagy elterelő válasz nem fogadható el
- ✅ döntésellenőrzés › időrend: csak a pontos sorrend fogadható el
- ✅ döntésellenőrzés › két bizonyítékos feladvány: pontosan a kettő kötelező, félrevezető nem jó
- ✅ döntésellenőrzés › térkép: minden helynévhez a helyes pont, egy pont csak egyszer
- ✅ döntésellenőrzés › besorolás: minden elemnek a helyes kategóriában kell lennie
- ✅ döntésellenőrzés › reformkori záró bizonyítékok: a törvényjavaslat és a tudósítás
- ✅ döntésellenőrzés › 1848–49-es záró bizonyítékok: a képviselő feljegyzése és a nyilatkozat
- ✅ játékidő-mérés › ügyenkénti idő a megnyitástól a megoldásig
- ✅ játékidő-mérés › zárolt feladvány megnyitása nem indítja az órát

## Végponttól végpontig tesztek

| Teszt | 360×800 | 390×844 | 844×390 fekvő | 768×1024 | 1366×768 |
|---|---|---|---|---|---|
| reformkor: teljes játékút hibás válaszokkal, segítséggel és lezárással | ✅ | ✅ | ✅ | ✅ | ✅ |
| 1848–49: március 15-étől a debreceni függetlenségig, térképpel és lezárással | ✅ | ✅ | ✅ | ✅ | ✅ |
| a mentés frissítés után helyreáll | ✅ | ✅ | ✅ | ✅ | ✅ |
| megoldott ügy újranyitáskor megtekinthető, nem játszható újra | ✅ | ✅ | ✅ | ✅ | ✅ |
| sérült mentés: tájékoztatás és biztonságos újrakezdés | ✅ | ✅ | ✅ | ✅ | ✅ |
| billentyűzettel kezelhető hotspot és modális ablak | ✅ | ✅ | ✅ | ✅ | ✅ |
| csökkentett mozgás kapcsoló | ✅ | ✅ | ✅ | ✅ | ✅ |
| zárolt helyszín és feladvány nem érhető el idő előtt | ✅ | ✅ | ✅ | ✅ | ✅ |
| tanári nézet: megoldókulcs tankönyvi hivatkozásokkal | ✅ | ✅ | ✅ | ✅ | ✅ |
| telefonon a vizsgálat felcsúszó panelben nyílik, a jelenet látható marad | ✅ | ✅ | ✅ | – | – |
## Mit ellenőriznek a tesztek

A reformkori játékút teszt szándékosan hibázik (rossz válasz az örökváltság sorsáról, rossz bizonyítékpár, rossz bizonyíték a lezárásban), tippet kér, majd ellenőrzi a pontszámot: 121/145, 8/19 megoldott feladat. Ellenőrzi a JSON-eredményexport letöltését is.

Az 1848–49-es játékút teszt mind a tíz feladványt végigjátssza (időrend, választás, besorolás, párosítás, vaktérkép 12 ponttal) egy szándékos időrendi hibával, majd lezárja a hamis bejegyzés ügyét: 185/190 pont.

A tartalmi egységtesztek ellenőrzik a hivatkozásokat, az érettségi minimum topográfiájának és fő fogalmainak jelenlétét, a válaszlehetőségek kiegyensúlyozott hosszát (a leghosszabb ne árulja el a helyes választ), és hogy a vaktérkép pontjai ne fedjék egymást.

## Javított hibák a tesztelés során

- Két feladványnál (R01-3, F04-1) a helyes válasz feltűnően hosszabb volt a többinél; a válaszlehetőségek kiegyensúlyozva.
- A vaktérképen Pest-Buda–Isaszeg és Arad–Világos pontja túl közel esett; a térkép nagyobb méretben jelenik meg (a pontok valós helyükön maradtak).
- A mentési kulcs külön lett választva az ókori TEMPUS-tól, hogy ugyanazon a címen futva ne írják felül egymást.
