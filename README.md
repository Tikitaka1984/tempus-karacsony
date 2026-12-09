# TEMPUS – Közép-Dunántúl: a hamis kalauz

Turisztikai nyomozós feladat 13. évfolyamos turisztikai technikus tanulóknak, a TEMPUS-motorra építve
(React + TypeScript + Vite, egyetlen HTML-fájlként is). Egy tanórára (45 perc) méretezve.
Forrás: „7. Közép-Dunántúl régió” tankönyvi fejezet (7.1–7.4. táblázat, keretes részek, a fejezet fotói).

- 1 helyszín (székesfehérvári Tourinform-iroda) + korrektúraterem a záró ügyhöz; 3 szereplő, 10 bizonyíték
- 6 feladvány + 1 záró ügy (130 pont): vaktérkép, **képfelismerés** (6 fotó), megyei besorolás, termékek párosítása,
  rendezvénynaptár, képes feleletválasztás („királynék városa”), záró ügy: a kalauz hamis bejegyzése
- vaktérkép a Natural Earth 1:10 m megye-, tó- és folyóadataiból (közkincs); a fotók a projektben vannak (Wikimedia Commons, szerzői jelöléssel)
- teljesítési igazolás ellenőrző kóddal (képként menthető, bejelentkezés nélkül), újrakezdés gyakorlásként
- diákváltozat tanári nézet és nyílt megoldókulcs nélkül; olvasássegítő (betűtípus, méret, felolvasás)

```
python3 scripts/content_src.py && node scripts/make_maps.mjs && python3 scripts/make_art.py
npm run build:html   # tanári változat → dist-single/index.html
npm run build:diak   # diákváltozat   → dist-diak/index.html
npx vitest run && npx playwright test && npx playwright test -c playwright.diak.config.ts
```
