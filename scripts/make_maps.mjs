// Vaktérkép a Közép-Dunántúl régióhoz (Fejér, Komárom-Esztergom, Veszprém megye), és a térképes feladvány
// pontjainak (x, y %) kiszámítása a tartalomfájlban. Futtatás: node scripts/make_maps.mjs
// Adatok: Natural Earth 1:10 m (közkincs) – megyehatárok (admin-1), a Balaton körvonala, a Duna és a Sió
// középvonala (scripts/data/kdt_geo.json). A Velencei-tó és a hegyvidékek jelölése vázlatos, kézzel megadott.
// A települések pontjai valós koordinátákon állnak.
import fs from 'node:fs';
import { geoMercator, geoPath } from 'd3-geo';
import { topology } from 'topojson-server';
import { merge, mesh } from 'topojson-client';

const geo = JSON.parse(fs.readFileSync('scripts/data/kdt_geo.json', 'utf8'));
// a megyei jogú városok külön sokszögként szerepelnek: a megyéjükhöz soroljuk őket
const COUNTY_OF = {
  'Sopron': 'Gyor-Moson-Sopron', 'Gyôr': 'Gyor-Moson-Sopron', 'Szeged': 'Csongrád', 'Hódmezôvásárhely': 'Csongrád', 'Salgótarján': 'Nógrád',
  'Szolnok': 'Jász-Nagykun-Szolnok', 'Érd': 'Pest', 'Eger': 'Heves', 'Miskolc': 'Borsod-Abaúj-Zemplén', 'Dunaújváros': 'Fejér', 'Székesfehérvár': 'Fejér',
  'Kecskemét': 'Bács-Kiskun', 'Tatabánya': 'Komárom-Esztergom', 'Szombathely': 'Vas', 'Zalaegerszeg': 'Zala', 'Nagykanizsa': 'Zala', 'Kaposvár': 'Somogy',
  'Pécs': 'Baranya', 'Szekszárd': 'Tolna', 'Békéscsaba': 'Békés', 'Debrecen': 'Hajdú-Bihar', 'Nyíregyháza': 'Szabolcs-Szatmár-Bereg'
};
const REGION = ['Fejér', 'Komárom-Esztergom', 'Veszprém'];
for (const f of geo.counties.features) {
  const p = f.properties;
  p.county = p.type === 'Urban county' ? (COUNTY_OF[p.name] ?? p.name) : p.name;
}
const topo = topology({ c: geo.counties });
const geoms = topo.objects.c.geometries;
const countyNames = [...new Set(geoms.map(g => g.properties.county))];
const counties = countyNames.map(n => ({ name: n, feature: merge(topo, geoms.filter(g => g.properties.county === n)) }));
const regionShape = merge(topo, geoms.filter(g => REGION.includes(g.properties.county)));
const hungary = merge(topo, geoms);
const countyBorders = mesh(topo, topo.objects.c, (a, b) => a !== b && a.properties.county !== b.properties.county);
const regionInner = mesh(topo, topo.objects.c, (a, b) => a !== b && a.properties.county !== b.properties.county && REGION.includes(a.properties.county) && REGION.includes(b.properties.county));

const W = 1600, H = 1000;
const MAP = { file: 'src/assets/maps/kozepdunantul.svg', lon: [16.55, 19.55], lat: [46.55, 48.05] };
const box = { type: 'Feature', geometry: { type: 'Polygon', coordinates: [[[MAP.lon[0], MAP.lat[0]], [MAP.lon[0], MAP.lat[1]], [MAP.lon[1], MAP.lat[1]], [MAP.lon[1], MAP.lat[0]], [MAP.lon[0], MAP.lat[0]]]] } };
const proj = geoMercator().fitSize([W, H], box);
const path = geoPath(proj);
const P = ([lon, lat]) => proj([lon, lat]).map(v => Math.round(v * 10) / 10);

function ellipsePath(c, a, b, rot) {
  const pts = [];
  for (let k = 0; k < 36; k++) {
    const t = (k / 36) * Math.PI * 2, r = (rot * Math.PI) / 180;
    const x = a * Math.cos(t), y = b * Math.sin(t);
    pts.push(P([c[0] + x * Math.cos(r) - y * Math.sin(r), c[1] + x * Math.sin(r) + y * Math.cos(r)]));
  }
  return 'M' + pts.map(p => p.join(' ')).join(' L') + 'Z';
}
// hegyvidékek: [középpont, fél-tengely (fok), fél-tengely (fok)]
const MOUNTAINS = [
  [[17.78, 47.27], 0.30, 0.10], [[17.62, 47.12], 0.14, 0.06], [[18.30, 47.36], 0.13, 0.06], [[18.55, 47.66], 0.15, 0.06],
  [[18.65, 47.24], 0.06, 0.025], [[17.37, 47.145], 0.025, 0.015], [[18.85, 47.70], 0.10, 0.05]
];
function hachure([[lon, lat], a, b], seed) {
  let s = seed * 9301 + 49297; const rnd = () => ((s = (s * 9301 + 49297) % 233280) / 233280);
  const out = [];
  for (let k = 0; k < Math.round(a * b * 2600 + 6); k++) {
    const t = rnd() * Math.PI * 2, rr = Math.sqrt(rnd());
    const [x, y] = P([lon + a * rr * Math.cos(t), lat + b * rr * Math.sin(t)]);
    out.push(`M${(x - 8).toFixed(0)} ${(y + 6).toFixed(0)} L${x.toFixed(0)} ${(y - 7).toFixed(0)} L${(x + 8).toFixed(0)} ${(y + 6).toFixed(0)}`);
  }
  return out.join(' ');
}

const others = counties.filter(c => !REGION.includes(c.name)).map(c => `<path d="${path(c.feature)}" fill="#ebe2c9"/>`).join('');
const region = counties.filter(c => REGION.includes(c.name)).map(c => `<path d="${path(c.feature)}" fill="#f8f1dd"/>`).join('');
// a Duna szlovák–magyar határszakasza a Natural Earth középvonal-rétegéből hiányzik: kézzel pótoljuk
geo.rivers.features.push({ type: 'Feature', properties: { name: 'Duna' }, geometry: { type: 'LineString', coordinates: [
  [16.95, 48.10], [17.10, 48.05], [17.30, 47.96], [17.47, 47.88], [17.63, 47.775], [17.80, 47.755], [17.95, 47.76], [18.12, 47.765], [18.30, 47.765],
  [18.45, 47.775], [18.60, 47.79], [18.74, 47.805], [18.86, 47.82], [18.92, 47.81]] } });
const rivers = geo.rivers.features.map(f => {
  const d = path(f); const w = f.properties.name === 'Sio' ? 3 : 7;
  return `<path d="${d}" fill="none" stroke="#f4ecd8" stroke-width="${w + 4}" stroke-linecap="round" opacity="0.8"/><path d="${d}" fill="none" stroke="#4f86a3" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
}).join('');
const lakes = geo.lakes.features.map(f => `<path d="${path(f)}" fill="#7fb0c8" stroke="#2f5f78" stroke-width="2"/>`).join('')
  + `<path d="${ellipsePath([18.60, 47.215], 0.075, 0.022, -12)}" fill="#7fb0c8" stroke="#2f5f78" stroke-width="2"/>`;
const mountains = MOUNTAINS.map((m, i) => `<path d="${hachure(m, i + 3)}" fill="none" stroke="#8a6a3a" stroke-width="2" stroke-linejoin="round" opacity="0.55"/>`).join('');

const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" role="img" aria-label="A Közép-Dunántúl régió vaktérképe megyehatárokkal, a Dunával, a Balatonnal és a Velencei-tóval, helynevek nélkül">
<title>Közép-Dunántúl – vaktérkép</title>
<defs>
  <radialGradient id="paper" cx="50%" cy="45%" r="75%"><stop offset="0" stop-color="#efe6cf"/><stop offset="1" stop-color="#d9c8a0"/></radialGradient>
  <filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="7"/><feColorMatrix values="0 0 0 0 0.4  0 0 0 0 0.28  0 0 0 0 0.15  0 0 0 0.08 0"/></filter>
  <pattern id="abroad" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="14" stroke="#b9a678" stroke-width="2" opacity="0.5"/></pattern>
</defs>
<rect width="${W}" height="${H}" fill="url(#paper)"/>
<rect width="${W}" height="${H}" fill="url(#abroad)"/>
${others}
${region}
<path d="${path(countyBorders)}" fill="none" stroke="#9b7d4c" stroke-width="1.6" stroke-dasharray="7 5"/>
${mountains}
${rivers}
${lakes}
<path d="${path(regionInner)}" fill="none" stroke="#7a1f18" stroke-width="2.6" stroke-dasharray="10 6"/>
<path d="${path(regionShape)}" fill="none" stroke="#7a1f18" stroke-width="5" stroke-linejoin="round"/>
<path d="${path(hungary)}" fill="none" stroke="#3b2a1a" stroke-width="3" stroke-linejoin="round"/>
<rect width="${W}" height="${H}" filter="url(#grain)"/>
<rect x="10" y="10" width="${W - 20}" height="${H - 20}" fill="none" stroke="#5a3e1e" stroke-width="5"/>
<rect x="20" y="20" width="${W - 40}" height="${H - 40}" fill="none" stroke="#5a3e1e" stroke-width="1.5"/>
<g transform="translate(${W - 100},${H - 120})"><circle r="44" fill="#f4ead4" stroke="#5a3e1e" stroke-width="2" opacity="0.95"/><path d="M0 -36 L9 0 L0 36 L-9 0Z" fill="#5a3e1e"/><path d="M0 -36 L9 0 L-9 0Z" fill="#9b2d24"/><text y="-50" text-anchor="middle" font-family="Georgia, serif" font-size="20" fill="#4a3216">É</text></g>
<g><rect x="40" y="${H - 74}" width="760" height="46" fill="#f4ead4" stroke="#5a3e1e" stroke-width="2"/><line x1="58" y1="${H - 51}" x2="118" y2="${H - 51}" stroke="#7a1f18" stroke-width="5"/><text x="132" y="${H - 44}" font-family="Georgia, serif" font-size="19" fill="#3b2a1a" letter-spacing="0.5">a régió határa • szaggatott: megyehatár • folyók, tavak, hegyvidékek</text></g>
</svg>`;
fs.mkdirSync('src/assets/maps', { recursive: true });
fs.writeFileSync(MAP.file, svg);
console.log('térkép:', MAP.file, Math.round(svg.length / 1024), 'KB');

const file = 'content/regio/regio.json';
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
