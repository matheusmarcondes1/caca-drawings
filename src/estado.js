import { useEffect, useState } from 'preact/hooks';
import { AULAS } from './data/aulas.js';
const K = 'atelie-caca', INI = { feitas: {}, passo: {}, dias: [], favs: [], aberto: false, aviso: null, jogo: 0, dicaInstalar: 0 };
const ler = () => { try { return { ...INI, ...JSON.parse(localStorage.getItem(K) || '{}') }; } catch { return { ...INI }; } };
let S = ler(); const subs = new Set();
export const pega = () => S;
export function muda(f) { S = { ...S, ...(typeof f === 'function' ? f(S) : f) }; try { localStorage.setItem(K, JSON.stringify(S)); } catch {} subs.forEach((g) => g()); }
export function useEstado() { const [, r] = useState(0); useEffect(() => { const g = () => r((n) => n + 1); subs.add(g); return () => subs.delete(g); }, []); return S; }
export const hoje = (d = new Date()) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
export const marcaDia = () => { const h = hoje(); if (!S.dias.includes(h)) muda({ dias: [...S.dias, h].slice(-400) }); };
export function semana(dias) { const d = new Date(); d.setHours(12, 0, 0, 0); d.setDate(d.getDate() - ((d.getDay() + 6) % 7)); return Array.from({ length: 7 }, (_, i) => { const x = new Date(d); x.setDate(d.getDate() + i); return dias.includes(hoje(x)); }); }
export function proxima(s = S) {
  const faltam = AULAS.filter((a) => !s.feitas[a.id]); if (!faltam.length) return null;
  const come = faltam.find((a) => s.passo[a.id] > 0); if (come) return come;
  const n = Math.min(...faltam.map((a) => a.n)), nv = faltam.filter((a) => a.n === n);
  return nv.find((a) => s.favs.includes(a.mov)) || nv[0];
}
// ---- caderno (fotos só neste aparelho) ----
const db = () => new Promise((ok, no) => { const r = indexedDB.open('caderno-caca', 1); r.onupgradeneeded = () => r.result.createObjectStore('fotos', { keyPath: 'id' }); r.onsuccess = () => ok(r.result); r.onerror = () => no(r.error); });
const tx = async (m, f) => { const d = await db(); return new Promise((ok, no) => { const t = d.transaction('fotos', m), q = f(t.objectStore('fotos')); t.oncomplete = () => ok(q?.result); t.onerror = () => no(t.error); }); };
export const fotos = async () => (await tx('readonly', (s) => s.getAll())).sort((a, b) => b.id - a.id);
export const apagaFoto = (id) => tx('readwrite', (s) => s.delete(id));
export async function guardaFoto(arq, aula) {
  const b = await createImageBitmap(arq, { imageOrientation: 'from-image' }), k = Math.min(1, 1600 / Math.max(b.width, b.height));
  const c = document.createElement('canvas'); c.width = b.width * k; c.height = b.height * k; c.getContext('2d').drawImage(b, 0, 0, c.width, c.height);
  const blob = await new Promise((r) => c.toBlob(r, 'image/jpeg', 0.86)), buf = await blob.arrayBuffer();
  await tx('readwrite', (s) => s.put({ id: Date.now(), buf, aula: aula || null })); marcaDia(); navigator.storage?.persist?.().catch?.(() => {});
}
