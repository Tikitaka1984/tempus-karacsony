# TEMPUS – Trianontól a jobbratolódásig (1920–1939)

Történelmi nyomozó kalandjáték 11. évfolyamosoknak, a TEMPUS-motorra építve (React + TypeScript + Vite, egyetlen HTML-fájlként is).
Források: Történelem 11. tankönyv (Oktatási Hivatal, OH-TOR11TA) 15., 20–22. és 25. lecke; Bagyinszky Marianna érettségi tételvázlatai.

- 2 ügy (Talpra állás 1920–1931; Jobbratolódás 1931–1939), 6 helyszín, 18 tanú, 23 bizonyíték, 18 feladvány + 2 záró ügy (350 pont)
- vaktérkép valós koordinátákkal; a trianoni határ a Natural Earth 1:10 m adatai alapján
- **olvasássegítő (diszlexia)**: OpenDyslexic / Atkinson Hyperlegible Next / Lexend betűtípus (beépítve, offline), 3 betűméret,
  tágabb térköz, krém/sárga/kék olvasóháttér, sorvezető, felolvasás (Web Speech API, magyar hang a készüléken)
- teljesítési igazolás ellenőrző kóddal (képként menthető, bejelentkezés nélkül), újrakezdés gyakorlásként
- diákváltozat tanári nézet és nyílt megoldókulcs nélkül

```
python3 scripts/content_src.py && node scripts/make_maps.mjs && python3 scripts/make_art.py
npm run build:html   # tanári változat → dist-single/index.html
npm run build:diak   # diákváltozat   → dist-diak/index.html
npx vitest run && npx playwright test && npx playwright test -c playwright.diak.config.ts
```
