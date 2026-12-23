import { useEffect, useRef, useState } from 'preact/hooks';
import { ChevronLeft, ChevronRight, Flower2 } from 'lucide-preact';
import { A, Img, Obra, obra, vai } from '../ui.jsx';
import { TEMPO, REGIOES } from '../data/tempo.js';
import { MOVS, mov } from '../data/movimentos.js';
import { useEstado } from '../estado.js';
import MAPA from '../data/mapa.json';
const XY = (r) => [REGIOES[r].lon + 170, 78 - REGIOES[r].lat];
const POEM = { rupestre: 0, egito: 2, classico: 3, medieval: 5, marajoara: 6, china: 6, india: 9, africa: 7, islamica: 7, renascimento: 8, barroco: 10, barrocobr: 12, neoclassico: 12, romantismo: 13, ukiyoe: 13, realismo: 14, impressionismo: 14, pos: 15, nouveau: 16, expressionismo: 16, cubismo: 16, abstracao: 17, modernismo: 17, dada: 18, contemporanea: 19 };
export const noTempo = (m) => POEM[m] ?? 0;
export function Tempo({ u }) {
  const s = useEstado(), q = +u.searchParams.get('i'), [i, si] = useState(u.searchParams.has('i') && q >= 0 && q < TEMPO.length ? q : 8), [r, sr] = useState(0), faixa = useRef(), regua = useRef(), t = TEMPO[i], solta = useRef();
  const vou = (n) => { const k = Math.max(0, Math.min(TEMPO.length - 1, n)); si(k); sr(0); faixa.current?.scrollTo({ left: 0 }); history.replaceState(history.state, '', `/tempo?i=${k}`); };
  useEffect(() => { const b = regua.current?.children[i]; if (b) regua.current.scrollTo({ left: b.offsetLeft - regua.current.clientWidth / 2 + b.offsetWidth / 2, behavior: 'smooth' }); }, [i]);
  const foca = (k) => { sr(k); const c = faixa.current?.children[k]; if (c) faixa.current.scrollTo({ left: c.offsetLeft - 20, behavior: 'smooth' }); };
  const rola = () => { clearTimeout(solta.current); solta.current = setTimeout(() => { const f = faixa.current; if (!f) return; const fim = f.scrollLeft + f.clientWidth >= f.scrollWidth - 4; let m = 0, d = 1e9; [...f.children].forEach((c, k) => { const x = Math.abs(c.offsetLeft - 20 - f.scrollLeft); if (x < d) { d = x; m = k; } }); if (f.scrollWidth > f.clientWidth + 4) sr(fim ? f.children.length - 1 : m); }, 90); };
  const favs = MOVS.filter((m) => s.favs.includes(m.id));
  return <div class="tempo">
    <header><div aria-live="polite"><p class="ano">{t.a}</p><h1>{t.t}</h1></div><div class="linha"><button class="redondo claro" aria-label="Época anterior" disabled={!i} onClick={() => vou(i - 1)}><ChevronLeft /></button><button class="redondo claro" aria-label="Próxima época" disabled={i === TEMPO.length - 1} onClick={() => vou(i + 1)}><ChevronRight /></button></div></header>
    <div class="regua" ref={regua}>{TEMPO.map((x, k) => <button aria-current={k === i ? 'true' : undefined} onClick={() => vou(k)}><i />{x.a.replace('c. ', '')}</button>)}</div>
    <div class="mapa"><svg viewBox="0 0 360 134" aria-hidden="true">{MAPA.map(([x, y]) => <circle cx={x} cy={y} r=".95" />)}</svg>{t.e.map((e, k) => { const [x, y] = XY(e[0]); return <button key={i + e[0]} class={'pino ' + (k === r ? 'ativo' : '')} style={{ left: `${(x / 360) * 100}%`, top: `${(y / 134) * 100}%`, '--i': k }} onClick={() => foca(k)} aria-label={`${REGIOES[e[0]].nome}: ${e[1]}`}>{e[3] && obra(e[3]) ? <Img id={e[3]} /> : <span />}</button>; })}</div>
    <div class="acontece" ref={faixa} onScroll={rola}>{t.e.map((e, k) => <article key={i + e[0]} class={k === r ? 'ativo' : ''}>{e[3] && obra(e[3]) ? <Obra id={e[3]} /> : null}<div><small>{REGIOES[e[0]].nome}</small><h2>{e[1]}</h2><p>{e[2]}</p></div></article>)}</div>
    <p class="florepoca"><Flower2 size={22} />{t.flor}</p>
    {favs.length > 0 && <div class="linha favs"><span>Seus estilos:</span>{favs.map((m) => <button class="pilula escura" onClick={() => { vou(noTempo(m.id)); scrollTo({ top: 0, behavior: 'smooth' }); }}>{m.nome}</button>)}</div>}
  </div>;
}
