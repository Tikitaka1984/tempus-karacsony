# TEMPUS – Karácsonyi különkiadás: a karácsony története

Nyomozós játék osztályfőnöki órára (bármely évfolyam), a TEMPUS-motorra építve (React + TypeScript + Vite, egyetlen HTML-fájlként is).
Egy tanórára (45 perc) méretezve. A tények ellenőrzött forrásokból: Britannica, Victoria and Albert Museum, UNESCO Ausztria,
National Army Museum, Imperial War Museum, a Coca-Cola Company történeti oldala, Bálint Sándor: Ünnepi kalendárium,
Lukács László: A karácsonyfa elterjedése (Agria 42, 2006), evangelisch.de.

- 1 helyszín (városi múzeum, „A karácsony története” kiállítás) + kurátori iroda a záró ügyhöz; 3 szereplő, 11 bizonyíték
- 6 feladvány + 1 záró ügy (130 pont): idővonal, **képfelismerés** (6 közkincs/CC kép), Európa-vaktérkép, ajándékhozók,
  tény vagy legenda, naptárak (miért január 7.?); záró ügy: a Coca-Cola-mítosz a piros ruhás Mikulásról
- a képek a projektben vannak (Wikimedia Commons, szerzői jelöléssel); vaktérkép a Natural Earth 1:50 m adataiból
- teljesítési igazolás ellenőrző kóddal (képként menthető, bejelentkezés nélkül), újrakezdés gyakorlásként
- diákváltozat tanári nézet és nyílt megoldókulcs nélkül; olvasássegítő

```
python3 scripts/content_src.py && node scripts/make_maps.mjs && python3 scripts/make_art.py
npm run build:html   # tanári változat → dist-single/index.html
npm run build:diak   # diákváltozat   → dist-diak/index.html
npx vitest run && npx playwright test && npx playwright test -c playwright.diak.config.ts
```
