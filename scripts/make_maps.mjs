// Vaktérkép a Horthy-kori topográfiához (Kárpát-medence, 1920–1939), és a térképes feladványok pontjainak
// (x, y %) kiszámítása a tartalomfájlokban. Futtatás: node scripts/make_maps.mjs
// A trianoni határ vonala a mai országhatár (Natural Earth 1:10 m, world-atlas) alapján készül: a két vonal
// csak néhány kisebb (1947-es) módosításban tér el. A folyók fontosabb pontjait kézzel adtuk meg (földrajzi fokokban).
// A városok pontjai valós koordinátákon állnak.
import fs from 'node:fs';
import { createRequire } from 'node:module';
import { geoMercator, geoPath, geoGraticule } from 'd3-geo';
import { feature } from 'topojson-client';

const require = createRequire(import.meta.url);
const world = require('world-atlas/countries-10m.json');
const hungary = feature(world, world.objects.countries).features.find(f => f.properties.name === 'Hungary');

const W = 1600, H = 1000;
const MAP = { file: 'src/assets/maps/kozepeuropa1938.svg', lon: [15.9, 24.6], lat: [44.95, 49.45] };
const box = { type: 'Feature', geometry: { type: 'Polygon', coordinates: [[[MAP.lon[0], MAP.lat[0]], [MAP.lon[0], MAP.lat[1]], [MAP.lon[1], MAP.lat[1]], [MAP.lon[1], MAP.lat[0]], [MAP.lon[0], MAP.lat[0]]]] } };
const proj = geoMercator().fitSize([W, H], box);
const path = geoPath(proj);
const P = ([lon, lat]) => proj([lon, lat]).map(v => Math.round(v * 10) / 10);

const RIVERS = {
  Duna: { w: 7, pts: [[15.8, 48.3], [16.37, 48.21], [16.9, 48.15], [17.11, 48.14], [17.4, 47.98], [17.63, 47.72], [17.9, 47.76], [18.12, 47.76], [18.5, 47.8], [18.74, 47.8], [18.97, 47.79], [19.1, 47.72], [19.07, 47.6], [19.05, 47.5], [19.0, 47.3], [18.94, 46.96], [18.93, 46.75], [18.86, 46.62], [18.93, 46.35], [18.95, 46.18], [18.68, 45.99], [18.9, 45.72], [18.93, 45.55], [19.0, 45.35], [19.4, 45.24], [19.85, 45.25], [20.27, 45.15], [20.46, 44.82]], label: [18.72, 46.45, -80] },
  Tisza: { w: 5.5, pts: [[24.3, 48.1], [23.86, 47.98], [23.58, 47.99], [23.3, 48.15], [23.03, 48.12], [22.83, 48.09], [22.6, 48.1], [22.31, 48.13], [22.1, 48.25], [21.9, 48.3], [21.62, 48.2], [21.41, 48.12], [21.1, 47.95], [20.9, 47.75], [20.76, 47.62], [20.5, 47.4], [20.19, 47.17], [20.18, 46.95], [20.1, 46.71], [20.15, 46.25], [20.1, 45.95], [20.12, 45.6], [20.2, 45.4], [20.27, 45.15]], label: [20.32, 46.98, -82] },
  Maros: { w: 4.5, pts: [[24.4, 46.2], [23.9, 46.07], [23.6, 46.05], [23.2, 46.0], [22.9, 45.88], [22.5, 45.95], [22.1, 46.0], [21.69, 46.08], [21.31, 46.18], [20.9, 46.15], [20.48, 46.21], [20.15, 46.25]], label: [22.5, 46.03, 0] },
  Dráva: { w: 4.5, pts: [[15.8, 46.42], [16.35, 46.31], [16.75, 46.38], [16.98, 46.5], [17.15, 46.3], [17.46, 45.96], [17.8, 45.86], [18.21, 45.8], [18.5, 45.7], [18.69, 45.56], [18.93, 45.53]], label: [17.62, 45.84, 20] },
  Mura: { w: 3, pts: [[15.9, 46.72], [16.2, 46.62], [16.45, 46.5], [16.7, 46.45], [16.98, 46.5]], label: null },
  Száva: { w: 4.5, pts: [[15.8, 45.55], [16.37, 45.48], [16.9, 45.3], [17.5, 45.15], [18.0, 45.15], [18.7, 45.05], [19.3, 44.9]], label: [17.4, 45.1, 5] },
  Körös: { w: 3.5, pts: [[22.4, 46.95], [21.93, 46.67], [21.5, 46.72], [21.1, 46.78], [20.6, 46.85], [20.1, 46.71]], label: [21.25, 46.85, 0] },
  Rába: { w: 3.5, pts: [[16.1, 46.95], [16.7, 47.0], [17.0, 47.1], [17.3, 47.4], [17.63, 47.7]], label: [17.0, 47.17, -40] },
  Szamos: { w: 3.5, pts: [[23.4, 46.62], [23.59, 46.77], [23.8, 47.02], [23.87, 47.14], [23.6, 47.22], [23.27, 47.26], [23.0, 47.5], [22.88, 47.79], [22.6, 47.95], [22.31, 48.13]], label: [23.05, 47.42, -55] },
  Vág: { w: 3.5, pts: [[19.6, 49.08], [18.95, 49.1], [18.74, 49.22], [18.4, 49.05], [18.04, 48.89], [17.84, 48.59], [17.94, 48.43], [17.86, 48.15], [17.99, 47.85], [18.12, 47.76]], label: [17.72, 48.62, -70] },
  Nyitra: { w: 2.5, pts: [[18.35, 48.85], [18.2, 48.6], [18.09, 48.31], [18.15, 48.05], [18.08, 47.88]], label: null },
  Hernád: { w: 3, pts: [[20.5, 48.95], [20.95, 48.85], [21.25, 48.72], [21.3, 48.45], [21.15, 48.2], [20.98, 47.98]], label: [21.45, 48.5, -75] },
  Sajó: { w: 2.5, pts: [[20.2, 48.62], [20.45, 48.3], [20.78, 48.12], [21.0, 47.97]], label: null },
  Ung: { w: 2.5, pts: [[22.62, 48.95], [22.42, 48.75], [22.3, 48.62], [22.15, 48.47], [21.98, 48.4]], label: null },
  Latorca: { w: 2.5, pts: [[23.05, 48.75], [22.88, 48.55], [22.72, 48.44], [22.4, 48.38], [21.98, 48.4], [21.7, 48.3], [21.41, 48.12]], label: null },
  Béga: { w: 2.5, pts: [[22.0, 45.75], [21.6, 45.76], [21.23, 45.76], [20.85, 45.58], [20.5, 45.4], [20.25, 45.25]], label: null },
};
const LAKES = { Balaton: { c: [17.72, 46.86], a: 0.5, b: 0.05, rot: -22 }, Velencei: { c: [18.6, 47.215], a: 0.07, b: 0.025, rot: -10 }, Ferto: { c: [16.74, 47.72], a: 0.12, b: 0.1, rot: 0 } };
const MOUNTAINS = [
  [[19.9, 47.87], 0.22, 0.07], [[20.45, 48.06], 0.22, 0.08], [[18.95, 47.93], 0.13, 0.06], [[21.4, 48.35], 0.18, 0.1],
  [[17.75, 47.22], 0.28, 0.08], [[18.25, 46.15], 0.17, 0.05], [[19.4, 48.9], 0.6, 0.18], [[20.6, 49.05], 0.5, 0.15], [[18.6, 48.7], 0.35, 0.15],
  [[22.65, 46.6], 0.35, 0.28], [[22.9, 45.45], 0.4, 0.15], [[21.95, 45.1], 0.3, 0.15], [[23.0, 48.85], 0.45, 0.2], [[24.0, 48.5], 0.4, 0.2], [[24.2, 47.3], 0.3, 0.3]
];

function lakePath({ c, a, b, rot }) {
  const pts = [];
  for (let k = 0; k < 36; k++) {
    const t = (k / 36) * Math.PI * 2, r = (rot * Math.PI) / 180;
    const x = a * Math.cos(t), y = b * Math.sin(t);
    pts.push(P([c[0] + x * Math.cos(r) - y * Math.sin(r), c[1] + x * Math.sin(r) + y * Math.cos(r)]));
  }
  return 'M' + pts.map(p => p.join(' ')).join(' L') + 'Z';
}
function riverPath(pts) {
  const xy = pts.map(P);
  let d = `M${xy[0][0]} ${xy[0][1]}`;
  for (let i = 1; i < xy.length; i++) {
    const [x0, y0] = xy[i - 1], [x1, y1] = xy[i];
    d += ` Q${x0} ${y0} ${(x0 + x1) / 2} ${(y0 + y1) / 2}`;
  }
  const last = xy[xy.length - 1];
  return d + ` L${last[0]} ${last[1]}`;
}
function hachure([[lon, lat], a, b], seed) {
  let s = seed * 9301 + 49297; const rnd = () => ((s = (s * 9301 + 49297) % 233280) / 233280);
  const out = [];
  for (let k = 0; k < Math.round(30 * a * b * 40 + 8); k++) {
    const t = rnd() * Math.PI * 2, rr = Math.sqrt(rnd());
    const [x, y] = P([lon + a * rr * Math.cos(t), lat + b * rr * Math.sin(t)]);
    out.push(`M${(x - 7).toFixed(0)} ${(y + 5).toFixed(0)} L${x.toFixed(0)} ${(y - 6).toFixed(0)} L${(x + 7).toFixed(0)} ${(y + 5).toFixed(0)}`);
  }
  return out.join(' ');
}

const grat = geoGraticule().step([1, 1]).extent([[MAP.lon[0] - 1, MAP.lat[0] - 1], [MAP.lon[1] + 1, MAP.lat[1] + 1]]);
const huPath = path(hungary);
const rivers = Object.entries(RIVERS).map(([name, r]) => {
  const d = riverPath(r.pts);
  let lab = '';
  if (r.label) {
    const [lx, ly] = P([r.label[0], r.label[1]]);
    lab = `<text x="${lx}" y="${ly}" transform="rotate(${r.label[2]} ${lx} ${ly})" font-family="Georgia, serif" font-style="italic" font-size="21" fill="#2f5f78" text-anchor="middle" letter-spacing="2">${name}</text>`;
  }
  return `<path d="${d}" fill="none" stroke="#f4ecd8" stroke-width="${r.w + 4}" stroke-linecap="round" stroke-linejoin="round" opacity="0.8"/>`
    + `<path d="${d}" fill="none" stroke="#4f86a3" stroke-width="${r.w}" stroke-linecap="round" stroke-linejoin="round"/>` + lab;
}).join('\n');
const lakes = Object.values(LAKES).map(l => `<path d="${lakePath(l)}" fill="#7fb0c8" stroke="#2f5f78" stroke-width="2"/>`).join('');
const mountains = MOUNTAINS.map((m, i) => `<path d="${hachure(m, i + 3)}" fill="none" stroke="#8a6a3a" stroke-width="2" stroke-linejoin="round" opacity="0.5"/>`).join('');

const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" role="img" aria-label="A Kárpát-medence 1920 és 1939 között – vaktérkép a trianoni határral és folyókkal, helynevek nélkül">
<title>A Kárpát-medence 1920–1939 – vaktérkép a trianoni határral</title>
<defs>
  <radialGradient id="paper" cx="50%" cy="45%" r="75%"><stop offset="0" stop-color="#efe6cf"/><stop offset="1" stop-color="#d9c8a0"/></radialGradient>
  <filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="7"/><feColorMatrix values="0 0 0 0 0.4  0 0 0 0 0.28  0 0 0 0 0.15  0 0 0 0.08 0"/></filter>
</defs>
<rect width="${W}" height="${H}" fill="url(#paper)"/>
<path d="${huPath}" fill="#f6efdc" stroke="none"/>
<path d="${path(grat())}" fill="none" stroke="#9b7d4c" stroke-width="1" stroke-opacity="0.3" stroke-dasharray="6 6"/>
${mountains}
${rivers}
${lakes}
<path d="${huPath}" fill="none" stroke="#f6efdc" stroke-width="10" stroke-linejoin="round" opacity="0.7"/>
<path d="${huPath}" fill="none" stroke="#7a1f18" stroke-width="5" stroke-linejoin="round"/>
<rect width="${W}" height="${H}" filter="url(#grain)"/>
<rect x="10" y="10" width="${W - 20}" height="${H - 20}" fill="none" stroke="#5a3e1e" stroke-width="5"/>
<rect x="20" y="20" width="${W - 40}" height="${H - 40}" fill="none" stroke="#5a3e1e" stroke-width="1.5"/>
<g transform="translate(${W - 100},${H - 120})"><circle r="44" fill="#f4ead4" stroke="#5a3e1e" stroke-width="2" opacity="0.95"/><path d="M0 -36 L9 0 L0 36 L-9 0Z" fill="#5a3e1e"/><path d="M0 -36 L9 0 L-9 0Z" fill="#9b2d24"/><text y="-50" text-anchor="middle" font-family="Georgia, serif" font-size="20" fill="#4a3216">É</text></g>
<g><rect x="40" y="${H - 74}" width="560" height="46" fill="#f4ead4" stroke="#5a3e1e" stroke-width="2"/><line x1="58" y1="${H - 51}" x2="118" y2="${H - 51}" stroke="#7a1f18" stroke-width="5"/><text x="132" y="${H - 44}" font-family="Georgia, serif" font-size="19" fill="#3b2a1a" letter-spacing="0.5">a trianoni határ (1920) • folyók, tavak, hegyvidékek</text></g>
</svg>`;
fs.mkdirSync('src/assets/maps', { recursive: true });
fs.writeFileSync(MAP.file, svg);
console.log('térkép:', MAP.file, Math.round(svg.length / 1024), 'KB');

for (const file of ['content/talpra/talpra.json', 'content/jobbra/jobbra.json']) {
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
