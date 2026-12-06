## Mit ellenőriznek a tesztek

A reformkori játékút teszt szándékosan hibázik (rossz válasz az örökváltság sorsáról, rossz bizonyítékpár, rossz bizonyíték a lezárásban), tippet kér, majd ellenőrzi a pontszámot: 121/145, 8/19 megoldott feladat. Ellenőrzi a JSON-eredményexport letöltését is.

Az 1848–49-es játékút teszt mind a tíz feladványt végigjátssza (időrend, választás, besorolás, párosítás, vaktérkép 12 ponttal) egy szándékos időrendi hibával, majd lezárja a hamis bejegyzés ügyét: 185/190 pont.

A tartalmi egységtesztek ellenőrzik a hivatkozásokat, az érettségi minimum topográfiájának és fő fogalmainak jelenlétét, a válaszlehetőségek kiegyensúlyozott hosszát (a leghosszabb ne árulja el a helyes választ), és hogy a vaktérkép pontjai ne fedjék egymást.

## Javított hibák a tesztelés során

- Két feladványnál (R01-3, F04-1) a helyes válasz feltűnően hosszabb volt a többinél; a válaszlehetőségek kiegyensúlyozva.
- A vaktérképen Pest-Buda–Isaszeg és Arad–Világos pontja túl közel esett; a térkép nagyobb méretben jelenik meg (a pontok valós helyükön maradtak).
- A mentési kulcs külön lett választva az ókori TEMPUS-tól, hogy ugyanazon a címen futva ne írják felül egymást.
