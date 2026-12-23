import { AULAS } from './data/aulas.js';
import { muda, pega, proxima } from './estado.js';
const API = import.meta.env.VITE_API || 'https://caca-lembretes.marcondes-team.workers.dev';
export const ehIOS = /iphone|ipad|ipod/i.test(navigator.userAgent) || (/mac/i.test(navigator.userAgent) && navigator.maxTouchPoints > 1);
export const instalado = () => matchMedia('(display-mode: standalone)').matches || navigator.standalone === true;
export const podeAvisar = () => 'serviceWorker' in navigator && 'PushManager' in window && 'Notification' in window;
const manda = async (r, corpo) => { const x = await fetch(API + r, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(corpo) }); if (!x.ok) throw new Error('servidor ' + x.status); return x.json(); };
const b64 = (s) => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), (c) => c.charCodeAt(0));
const resumo = () => { const s = pega(), p = proxima(s); return { proxima: p ? { id: p.id, nome: p.nome, min: p.min } : null, feitas: Object.keys(s.feitas).length, total: AULAS.length, ultima: s.dias.at(-1) || null }; };
export async function ligar(hora, dias) {
  if ((await Notification.requestPermission()) !== 'granted') throw new Error('negado');
  const reg = await navigator.serviceWorker.ready, { chave } = await (await fetch(API + '/chave')).json();
  const sub = (await reg.pushManager.getSubscription()) || (await reg.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: b64(chave) }));
  await manda('/assinar', { sub: sub.toJSON(), hora, dias, fuso: Intl.DateTimeFormat().resolvedOptions().timeZone, estado: resumo() });
  muda({ aviso: { hora, dias } });
}
const minha = async () => (await (await navigator.serviceWorker.ready).pushManager.getSubscription());
export async function desligar() { const s = await minha(); if (s) { await manda('/sair', { endpoint: s.endpoint }).catch(() => {}); await s.unsubscribe(); } muda({ aviso: null }); }
export async function testar() { const s = await minha(); if (!s) throw new Error('sem assinatura'); return manda('/teste', { endpoint: s.endpoint }); }
let t; export function sincroniza() { if (!pega().aviso || !podeAvisar()) return; clearTimeout(t); t = setTimeout(async () => { try { const s = await minha(); if (s) await manda('/estado', { endpoint: s.endpoint, estado: resumo() }); else if (Notification.permission === 'granted') await ligar(pega().aviso.hora, pega().aviso.dias); else muda({ aviso: null }); } catch {} }, 1500); }
// instalação no Android / desktop
let pedido = null; const ouv = new Set();
addEventListener('beforeinstallprompt', (e) => { e.preventDefault(); pedido = e; ouv.forEach((f) => f()); });
addEventListener('appinstalled', () => { pedido = null; ouv.forEach((f) => f()); });
export const aoInstalar = (f) => { ouv.add(f); return () => ouv.delete(f); };
export const temPedido = () => !!pedido;
export async function instalar() { if (!pedido) return false; pedido.prompt(); const r = await pedido.userChoice; pedido = null; ouv.forEach((f) => f()); return r.outcome === 'accepted'; }
