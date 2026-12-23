import test from 'node:test'; import assert from 'node:assert/strict'; import crypto from 'node:crypto';
import { cifra, vapid, valida, mensagem } from '../worker/lembretes.js';
import { AULAS } from '../src/data/aulas.js'; import { MOVS } from '../src/data/movimentos.js'; import { KIT } from '../src/data/kit.js'; import { TEMPO, REGIOES } from '../src/data/tempo.js'; import fs from 'node:fs';
const b = (x) => Buffer.from(x).toString('base64url');
test('cifra abre com a chave do navegador (RFC 8291)', async () => {
  const e = crypto.createECDH('prime256v1'); e.generateKeys(); const auth = crypto.randomBytes(16), msg = 'Olá, 🌸 flor';
  const c = Buffer.from(await cifra(msg, b(e.getPublicKey()), b(auth))), salt = c.subarray(0, 16), as = c.subarray(21, 86), h = (s, k, i, n) => Buffer.from(crypto.hkdfSync('sha256', k, s, i, n));
  const ikm = h(auth, e.computeSecret(as), Buffer.concat([Buffer.from('WebPush: info\0'), e.getPublicKey(), as]), 32), d = crypto.createDecipheriv('aes-128-gcm', h(salt, ikm, 'Content-Encoding: aes128gcm\0', 16), h(salt, ikm, 'Content-Encoding: nonce\0', 12));
  d.setAuthTag(c.subarray(-16)); const p = Buffer.concat([d.update(c.subarray(86, -16)), d.final()]); assert.equal(p.at(-1), 2); assert.equal(p.subarray(0, -1).toString(), msg);
});
test('assinatura VAPID confere', async () => {
  const k = await crypto.subtle.generateKey({ name: 'ECDSA', namedCurve: 'P-256' }, true, ['sign', 'verify']);
  const [, t] = (await vapid('https://fcm.googleapis.com/x', await crypto.subtle.exportKey('jwk', k.privateKey), 'P')).match(/t=([^,]+), k=P/), p = t.split('.');
  assert.ok(await crypto.subtle.verify({ name: 'ECDSA', hash: 'SHA-256' }, k.publicKey, Buffer.from(p[2], 'base64url'), Buffer.from(p[0] + '.' + p[1]))); assert.equal(JSON.parse(Buffer.from(p[1], 'base64url')).aud, 'https://fcm.googleapis.com');
});
test('só aceita serviços de push conhecidos', () => {
  const keys = { p256dh: b(Buffer.alloc(65)), auth: b(Buffer.alloc(16)) };
  assert.ok(valida({ endpoint: 'https://web.push.apple.com/abc', keys })); for (const endpoint of ['https://exemplo.com', 'http://fcm.googleapis.com/a', 'https://fcm.googleapis.com.mal.com/a']) assert.ok(!valida({ endpoint, keys }));
});
test('mensagens sem buracos', () => { for (const e of [null, { proxima: { id: 'rosa', nome: 'Rosa', min: 45 }, feitas: 3 }, { proxima: { id: 'rosa', nome: 'Rosa', min: 45 }, feitas: 0 }]) for (let s = 0; s < 1; s += 0.1) { const m = mensagem(e, s); assert.ok(!/undefined|null/.test(JSON.stringify(m))); } });
test('conteúdo íntegro', () => {
  const J = (f) => JSON.parse(fs.readFileSync(`src/data/${f}.json`)), O = { ...J('obras'), ...J('museus') }, M = new Set(MOVS.map((m) => m.id)), A = new Set(AULAS.map((a) => a.id)); const falta = [];
  for (const a of AULAS) { assert.equal(a.passos.length, 5, a.id); assert.ok(M.has(a.mov), a.id); a.kit.forEach((k) => assert.ok(KIT[k], a.id + k)); a.passos.forEach((p) => assert.ok(KIT[p[2]], a.id + p[2])); if (!O[a.obra]) falta.push(a.obra); for (let i = 1; i < 6; i++) assert.ok(fs.existsSync(`public/passos/${a.id}-${i}.webp`), a.id + i); assert.ok(fs.existsSync(`public/jardim/${a.id}.webp`), a.id); }
  for (const m of MOVS) { assert.ok(A.has(m.aula), m.id); assert.ok(m.q.o[m.q.c]); }
  for (const t of TEMPO) for (const e of t.e) { assert.ok(REGIOES[e[0]]); if (e[3] && !O[e[3]]) falta.push(e[3]); }
  for (const [k, o] of Object.entries(O)) { assert.ok(M.has(o.mov) || o.mov === 'oceania' || o.mov === 'americas', k); assert.ok(fs.existsSync(`public/obras/${k}.webp`)); assert.ok(o.licenca, k); }
  assert.deepEqual([...new Set(falta)], [], 'obras citadas sem imagem');
});
test('nenhuma rota encobre pasta de arquivos', () => {
  const R = fs.readFileSync('public/_redirects', 'utf8').split('\n').map((l) => l.split(' ')[0].replace('/*', '')).filter(Boolean), P = [...fs.readdirSync('public', { withFileTypes: true }).filter((d) => d.isDirectory()).map((d) => '/' + d.name), '/assets'];
  assert.deepEqual(P.filter((p) => R.includes(p)), []);
});
