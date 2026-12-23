// Depois do build: grava dist/sw.js com a lista de arquivos e uma versão pelo conteúdo.
import fs from 'fs'; import crypto from 'crypto';
const a = fs.readdirSync('dist/assets').filter((f) => /\.(js|css)$|latin-(wght|400)-normal.*woff2$/.test(f) && !/(cyrillic|vietnamese|ext)/.test(f)).map((f) => '/assets/' + f);
const lista = ['/', '/manifest.webmanifest', '/icones/icone-192.png', '/jardim/capa.webp', '/estojo.webp', ...a];
const v = crypto.createHash('sha256').update(fs.readFileSync('dist/index.html') + lista.join() + fs.readFileSync('src/sw.js')).digest('hex').slice(0, 10);
fs.writeFileSync('dist/sw.js', fs.readFileSync('src/sw.js', 'utf8').replace('__V__', v).replace('__LISTA__', JSON.stringify(lista)));
console.log('sw', v, lista.length);
