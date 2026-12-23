import { useEffect, useRef, useState } from 'preact/hooks';
import COMMONS from './data/obras.json';
import MUSEUS from './data/museus.json';
import { KIT } from './data/kit.js';
import { mov } from './data/movimentos.js';
import { X, ExternalLink } from 'lucide-preact';
const OBRAS = { ...COMMONS, ...MUSEUS };
// ---- rotas ----
const ouv = new Set();
export function vai(u, troca) { if (u === location.pathname + location.search) return; const f = () => { history[troca ? 'replaceState' : 'pushState']({}, '', u); ouv.forEach((g) => g()); scrollTo(0, 0); }; f(); }
export function useRota() { const [r, s] = useState(location.pathname + location.search); useEffect(() => { const g = () => s(location.pathname + location.search); ouv.add(g); addEventListener('popstate', g); return () => { ouv.delete(g); removeEventListener('popstate', g); }; }, []); return new URL(r, location.origin); }
export const volta = (p = '/') => (history.state && history.length > 1 ? history.back() : vai(p, true));
export const A = ({ href, children, ...p }) => <a href={href} onClick={(e) => { if (e.metaKey || e.ctrlKey || e.shiftKey) return; e.preventDefault(); vai(href); }} {...p}>{children}</a>;
// ---- obras ----
export const obra = (id) => (OBRAS[id] ? { id, ...OBRAS[id] } : null);
export const obrasDe = (m) => Object.keys(OBRAS).filter((k) => OBRAS[k].mov === m).map(obra);
export const todas = () => Object.keys(OBRAS).map(obra);
export function Img({ id, grande, cl = '', ...p }) { const o = obra(id); if (!o) return null; return <img class={cl} src={`/obras/${id}${grande ? '' : '-p'}.webp`} width={o.w} height={o.h} style={{ backgroundColor: o.cor }} alt={`${o.titulo}, ${o.artista}`} loading="lazy" decoding="async" {...p} />; }
export function Quadro({ id, fecha }) {
  const d = useRef(); const o = obra(id);
  useEffect(() => { d.current?.showModal(); }, []);
  if (!o) return null; const m = mov(o.mov);
  return <dialog ref={d} class="quadro" onClose={fecha} onClick={(e) => e.target === d.current && d.current.close()}>
    <button class="redondo fechar" aria-label="Fechar" onClick={() => d.current.close()}><X /></button>
    <figure><div class="quadro-img"><Img id={id} grande loading="eager" /></div>
      <figcaption><h2>{o.titulo}</h2><p>{o.artista}, {o.ano}</p>
        <div class="linha">{m && <A class="pilula" href={`/estilos/${m.id}`} onClickCapture={() => d.current.close()}>{m.nome}</A>}<a class="pilula vaz" href={o.fonte} target="_blank" rel="noopener">Ver em alta <ExternalLink size={14} /></a></div>
        <small>{o.credito ? `Imagem: ${o.credito}. ` : ''}{o.licenca}, via {o.via || 'Wikimedia Commons'}.</small></figcaption></figure></dialog>;
}
export function Obra({ id, cl = '', children }) { const [v, s] = useState(false); if (!obra(id)) return null; return <><button class={'obra ' + cl} onClick={() => s(true)}>{children || <Img id={id} />}</button>{v && <Quadro id={id} fecha={() => s(false)} />}</>; }
// ---- peças ----
export function Lapis({ k, som }) { const t = KIT[k]; if (!t) return null; return <span class="ferramenta"><svg viewBox="0 0 44 14" width="44" height="14" aria-hidden="true"><path d="M44 1H14L1 7l13 6h30z" fill="#e9c9a0" /><path d="M7 4.2 1 7l6 2.8z" fill={t.cor} /><path d="M14 1c2 2-1.5 3.5 0 6s-2 4 0 6h30V1z" fill="#3b1a5c" /><path d="M36 1h4v12h-4z" fill="#d9ae4c" /></svg>{som ? t.curto : t.nome}</span>; }
export function Desenho({ id, passo = 5, alt, anima = true }) {
  const [par, s] = useState([passo, null]);
  useEffect(() => { s(([a]) => (a === passo ? [a, null] : [passo, a])); }, [passo, id]);
  const [at, ant] = par;
  return <div class="folha">{ant && <img src={`/passos/${id}-${ant}.webp`} alt="" width="900" height="900" />}<img key={id + at} class={anima ? 'risca' : ''} src={`/passos/${id}-${at}.webp`} alt={alt || ''} width="900" height="900" /></div>;
}
export function Petalas({ dias, tam = 92 }) { const n = dias.filter(Boolean).length; const L = ['S', 'T', 'Q', 'Q', 'S', 'S', 'D']; return <svg class="petalas" viewBox="-50 -50 100 100" width={tam} height={tam} role="img" aria-label={`Você desenhou em ${n} de 7 dias desta semana`}>{dias.map((d, i) => <g transform={`rotate(${(i * 360) / 7})`}><path d="M0-10C-15-22-13-46 0-47 13-46 15-22 0-10z" class={d ? 'cheia' : ''} /><text transform={`translate(0 -31) rotate(${(-i * 360) / 7})`} class={d ? 'cheia' : ''}>{L[i]}</text></g>)}<circle r="9.5" /></svg>; }
export const Topo = ({ t, x, children }) => <header class="topo"><div><h1>{t}</h1>{x && <p>{x}</p>}</div>{children}</header>;
