// Mapa-múndi em pontos: gera src/data/mapa.json
import fs from 'fs'; import { feature } from 'topojson-client';
const w = JSON.parse(fs.readFileSync('node_modules/world-atlas/land-110m.json')); const g = feature(w, w.objects.land).features;
const polys = g.flatMap((f) => (f.geometry.type === 'Polygon' ? [f.geometry.coordinates] : f.geometry.coordinates));
const inR = (x, y, r) => { let c = false; for (let i = 0, j = r.length - 1; i < r.length; j = i++) { const [a, b] = r[i], [d, e] = r[j]; if (b > y !== e > y && x < ((d - a) * (y - b)) / (e - b) + a) c = !c; } return c; };
const out = []; const P = 3.1;
for (let k = 0, lat = 76; lat > -56; lat -= P * 0.87, k++) for (let lon = -168 + (k % 2) * (P / 2); lon < 190; lon += P) { const L = lon > 180 ? lon - 360 : lon; if (polys.some((p) => inR(L, lat, p[0]) && !p.slice(1).some((h) => inR(L, lat, h)))) out.push([+(lon + 170).toFixed(1), +(78 - lat).toFixed(1)]); }
fs.writeFileSync('src/data/mapa.json', JSON.stringify(out)); console.log(out.length);
