// Worker "caca-lembretes": inscrições e envio dos avisos (Web Push, RFC 8291/8292) sem dependências.
const te = new TextEncoder();
const de64 = (s) => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), (c) => c.charCodeAt(0));
const em64 = (b) => btoa(String.fromCharCode(...new Uint8Array(b))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const junta = (...a) => { const r = new Uint8Array(a.reduce((n, x) => n + x.length, 0)); let i = 0; for (const x of a) { r.set(x, i); i += x.length; } return r; };
const hkdf = async (salt, ikm, info, n) => new Uint8Array(await crypto.subtle.deriveBits({ name: 'HKDF', hash: 'SHA-256', salt, info }, await crypto.subtle.importKey('raw', ikm, 'HKDF', false, ['deriveBits']), n * 8));

export async function cifra(texto, p256dh, auth) {
  const ua = de64(p256dh), par = await crypto.subtle.generateKey({ name: 'ECDH', namedCurve: 'P-256' }, true, ['deriveBits']);
  const as = new Uint8Array(await crypto.subtle.exportKey('raw', par.publicKey));
  const pub = await crypto.subtle.importKey('raw', ua, { name: 'ECDH', namedCurve: 'P-256' }, false, []);
  const seg = new Uint8Array(await crypto.subtle.deriveBits({ name: 'ECDH', public: pub }, par.privateKey, 256));
  const ikm = await hkdf(de64(auth), seg, junta(te.encode('WebPush: info\0'), ua, as), 32), salt = crypto.getRandomValues(new Uint8Array(16));
  const cek = await hkdf(salt, ikm, te.encode('Content-Encoding: aes128gcm\0'), 16), iv = await hkdf(salt, ikm, te.encode('Content-Encoding: nonce\0'), 12);
  const k = await crypto.subtle.importKey('raw', cek, 'AES-GCM', false, ['encrypt']);
  const ct = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, k, junta(te.encode(texto), new Uint8Array([2]))));
  return junta(salt, new Uint8Array([0, 0, 16, 0, 65]), as, ct);
}
export async function vapid(endpoint, jwk, pub) {
  const k = await crypto.subtle.importKey('jwk', jwk, { name: 'ECDSA', namedCurve: 'P-256' }, false, ['sign']);
  const c = em64(te.encode(JSON.stringify({ typ: 'JWT', alg: 'ES256' }))) + '.' + em64(te.encode(JSON.stringify({ aud: new URL(endpoint).origin, exp: Math.floor(Date.now() / 1000) + 43200, sub: 'https://caca.marcondes.dev' })));
  return `vapid t=${c}.${em64(await crypto.subtle.sign({ name: 'ECDSA', hash: 'SHA-256' }, k, te.encode(c)))}, k=${pub}`;
}
const SERVICOS = [/^fcm\.googleapis\.com$/, /\.push\.apple\.com$/, /\.push\.services\.mozilla\.com$/, /\.notify\.windows\.com$/];
export const valida = (s) => { try { const u = new URL(s.endpoint); return u.protocol === 'https:' && !u.port && SERVICOS.some((r) => r.test(u.hostname)) && s.endpoint.length < 1000 && de64(s.keys.p256dh).length === 65 && de64(s.keys.auth).length === 16; } catch { return false; } };
export function mensagem(e, sorte = Math.random()) {
  const p = e?.proxima, n = e?.feitas || 0, min = p?.min;
  const L = p ? [
    [`${p.nome} em ${min} minutos`, 'O lápis já está no estojo. Falta só a primeira linha.'],
    ['Seu jardim tem espaço', `A próxima flor é ${p.nome}. Cabe em ${min} minutos.`],
    ['Só cinco minutos', 'Escolha uma ideia rápida e rabisque sem compromisso.'],
    ['Um desenho feio também conta', `${p.nome} espera por você, do jeito que sair.`],
    ...(n > 0 ? [[n === 1 ? 'Uma flor no jardim' : `${n} flores no jardim`, `Que tal ${p.nome} hoje?`]] : [['A primeira flor é a mais fácil', `${p.nome}: ${min} minutos e quase impossível de errar.`]]),
  ] : [['Refaça a primeira', 'Desenhe a lavanda de novo e compare com a antiga no caderno.'], ['Uma flor da sua cabeça', 'Sem aula hoje. Invente uma que não existe.']];
  const [titulo, texto] = L[Math.floor(sorte * L.length)];
  return { titulo, texto, url: p && !titulo.startsWith('Só cinco') ? `/aulas/${p.id}` : '/' };
}
const banco = async (env, acao, dados = {}) => { const r = await fetch(`${env.SUPABASE_URL}/rest/v1/rpc/caca_api`, { method: 'POST', headers: { apikey: env.SUPABASE_CHAVE, 'content-type': 'application/json' }, body: JSON.stringify({ segredo: env.SEGREDO, acao, dados }) }); if (!r.ok) throw new Error(`banco ${acao} ${r.status} ${(await r.text()).slice(0, 200)}`); return r.json(); };
async function envia(env, i, msg) {
  const r = await fetch(i.endpoint, { method: 'POST', headers: { 'content-encoding': 'aes128gcm', 'content-type': 'application/octet-stream', ttl: '14400', urgency: 'normal', authorization: await vapid(i.endpoint, JSON.parse(env.VAPID_PRIVADA), env.VAPID_PUBLICA) }, body: await cifra(JSON.stringify(msg), i.p256dh, i.auth) });
  if (r.status === 404 || r.status === 410) await banco(env, 'sair', { endpoint: i.endpoint });
  if (!r.ok) console.log(JSON.stringify({ evento: 'push_falhou', status: r.status, servico: new URL(i.endpoint).hostname }));
  return r.ok;
}
const limpaEstado = (e) => { const p = e?.proxima; return { proxima: p && /^[a-z-]{1,30}$/.test(p.id) ? { id: p.id, nome: String(p.nome).slice(0, 40), min: Math.min(180, +p.min || 10) } : null, feitas: Math.max(0, Math.min(99, +e?.feitas || 0)), ultima: /^\d{4}-\d\d-\d\d$/.test(e?.ultima) ? e.ultima : null }; };
export default {
  async fetch(req, env) {
    const o = req.headers.get('origin') || '', ok = /^https:\/\/(caca\.marcondes\.dev|([a-z0-9-]+\.)?caca-drawings\.pages\.dev)$/.test(o);
    const H = { 'access-control-allow-origin': ok ? o : 'https://caca.marcondes.dev', 'access-control-allow-headers': 'content-type', 'access-control-allow-methods': 'GET,POST', 'access-control-max-age': '86400', vary: 'origin' };
    const J = (d, status = 200) => Response.json(d, { status, headers: H }), rota = new URL(req.url).pathname;
    if (req.method === 'OPTIONS') return new Response(null, { headers: H });
    try {
      if (req.method === 'GET' && rota === '/chave') return J({ chave: env.VAPID_PUBLICA });
      if (req.method !== 'POST' || !ok) return J({ erro: 'não encontrado' }, 404);
      if (+req.headers.get('content-length') > 4000) return J({ erro: 'grande demais' }, 413);
      const b = await req.json().catch(() => null); if (!b) return J({ erro: 'json inválido' }, 400);
      if (rota === '/assinar') {
        const dias = Array.isArray(b.dias) ? [...new Set(b.dias.filter((d) => Number.isInteger(d) && d >= 0 && d < 7))] : [];
        if (!valida(b.sub) || !Number.isInteger(b.hora) || b.hora < 0 || b.hora > 23 || !dias.length) return J({ erro: 'dados inválidos' }, 400);
        return J(await banco(env, 'assinar', { endpoint: b.sub.endpoint, p256dh: b.sub.keys.p256dh, auth: b.sub.keys.auth, hora: b.hora, dias, fuso: String(b.fuso || '').slice(0, 60), estado: limpaEstado(b.estado) }));
      }
      if (typeof b.endpoint !== 'string') return J({ erro: 'dados inválidos' }, 400);
      if (rota === '/estado') return J(await banco(env, 'estado', { endpoint: b.endpoint, estado: limpaEstado(b.estado) }));
      if (rota === '/sair') return J(await banco(env, 'sair', { endpoint: b.endpoint }));
      if (rota === '/teste') { const i = await banco(env, 'teste', { endpoint: b.endpoint }); if (!i) return J({ erro: 'aguarde um pouco' }, 429); return (await envia(env, i, { titulo: 'Funcionou', texto: 'É assim que o Ateliê vai te chamar.', url: '/' })) ? J({ ok: true }) : J({ erro: 'envio falhou' }, 502); }
      return J({ erro: 'não encontrado' }, 404);
    } catch (e) { console.error(JSON.stringify({ evento: 'erro', rota, msg: String(e.message || e) })); return J({ erro: 'falha no servidor' }, 500); }
  },
  async scheduled(_, env) {
    const l = await banco(env, 'devidos'); const r = await Promise.allSettled(l.map((i) => envia(env, i, mensagem(i.estado))));
    console.log(JSON.stringify({ evento: 'lembretes', devidos: l.length, enviados: r.filter((x) => x.value === true).length }));
  },
};
