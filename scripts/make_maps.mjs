// Vaktérkép Európáról és a Közel-Keletről a karácsonyi TEMPUS-hoz, és a térképes feladvány pontjainak (x, y %)
// kiszámítása a tartalomfájlban. Futtatás: node scripts/make_maps.mjs
// Adatok: Natural Earth 1:50 m országhatárai (közkincs) a world-atlas csomagból. A pontok valós koordinátákon állnak.
import fs from 'node:fs';
import { geoMercator, geoPath, geoGraticule10 } from 'd3-geo';
import { feature, mesh } from 'topojson-client';

const world = JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-50m.json', 'utf8'));
const land = feature(world, world.objects.land ?? world.objects.countries);
const borders = mesh(world, world.objects.countries, (a, b) => a !== b);

const W = 1600, H = 1000;
const MAP = { file: 'src/assets/maps/europa.svg', lon: [-11, 39], lat: [29.5, 60.5] };
const box = { type: 'Feature', geometry: { type: 'Polygon', coordinates: [[[MAP.lon[0], MAP.lat[0]], [MAP.lon[0], MAP.lat[1]], [MAP.lon[1], MAP.lat[1]], [MAP.lon[1], MAP.lat[0]], [MAP.lon[0], MAP.lat[0]]]] } };
const proj = geoMercator().fitExtent([[0, 0], [W, H]], box);
proj.clipExtent([[-5, -5], [W + 5, H + 5]]);
const path = geoPath(proj).digits(1);

const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" role="img" aria-label="Európa és a Közel-Kelet vaktérképe országhatárokkal, helynevek nélkül">
<title>Európa és a Közel-Kelet – vaktérkép</title>
<defs>
  <radialGradient id="sea" cx="50%" cy="45%" r="75%"><stop offset="0" stop-color="#c9dbe0"/><stop offset="1" stop-color="#9fbcc6"/></radialGradient>
  <filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="5"/><feColorMatrix values="0 0 0 0 0.3  0 0 0 0 0.25  0 0 0 0 0.2  0 0 0 0.07 0"/></filter>
</defs>
<rect width="${W}" height="${H}" fill="url(#sea)"/>
<path d="${path(geoGraticule10())}" fill="none" stroke="#ffffff" stroke-width="1" opacity="0.35"/>
<path d="${path(land)}" fill="#f1e8cf" stroke="#5a4a32" stroke-width="1.8" stroke-linejoin="round"/>
<path d="${path(borders)}" fill="none" stroke="#9b7d4c" stroke-width="1.3" stroke-dasharray="6 4"/>
<rect width="${W}" height="${H}" filter="url(#grain)"/>
<rect x="10" y="10" width="${W - 20}" height="${H - 20}" fill="none" stroke="#5a1f24" stroke-width="5"/>
<rect x="20" y="20" width="${W - 40}" height="${H - 40}" fill="none" stroke="#5a1f24" stroke-width="1.5"/>
<g transform="translate(${W - 90},${H - 110})"><circle r="42" fill="#f4ead4" stroke="#5a3e1e" stroke-width="2" opacity="0.95"/><path d="M0 -34 L9 0 L0 34 L-9 0Z" fill="#5a3e1e"/><path d="M0 -34 L9 0 L-9 0Z" fill="#9b2d24"/><text y="-48" text-anchor="middle" font-family="Georgia, serif" font-size="20" fill="#4a3216">É</text></g>
</svg>`;
fs.mkdirSync('src/assets/maps', { recursive: true });
fs.writeFileSync(MAP.file, svg);
console.log('térkép:', MAP.file, Math.round(svg.length / 1024), 'KB');

const file = 'content/karacsony/karacsony.json';
if (fs.existsSync(file)) {
  const pack = JSON.parse(fs.readFileSync(file, 'utf8'));
  let changed = 0;
  for (const p of pack.puzzles.filter(p => p.type === 'map')) {
    for (const mk of p.markers) {
      const [x, y] = proj([mk.lon, mk.lat]);
      mk.x = Math.round((x / W) * 1000) / 10;
      mk.y = Math.round((y / H) * 1000) / 10;
      changed++;
    }
  }
  fs.writeFileSync(file, JSON.stringify(pack, null, 2) + '\n');
  console.log(file, changed, 'pont frissítve');
}
