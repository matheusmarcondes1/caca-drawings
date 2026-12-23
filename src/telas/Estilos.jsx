import { useMemo, useRef, useState, useEffect } from 'preact/hooks';
import { Heart, X, ExternalLink, Flower2, Check, ArrowRight, Globe2 } from 'lucide-preact';
import { A, Img, Obra, Topo, obrasDe, todas, volta } from '../ui.jsx';
import { useEstado, muda } from '../estado.js';
import { MOVS, mov } from '../data/movimentos.js';
import { aula } from '../data/aulas.js';
import { noTempo } from './Tempo.jsx';
const curte = (id) => muda((s) => ({ favs: s.favs.includes(id) ? s.favs.filter((x) => x !== id) : [...s.favs, id] }));
export const CAPA = { rupestre: 'lascaux', egito: 'nefertiti', classico: 'samotracia', medieval: 'teodora', renascimento: 'venus', barroco: 'perola', barrocobr: 'ouropreto', neoclassico: 'marat', romantismo: 'viajante', ukiyoe: 'onda', realismo: 'respigadoras', impressionismo: 'nascente', pos: 'girassois', nouveau: 'beijo', expressionismo: 'grito', cubismo: 'gris', abstracao: 'composicao8', china: 'fankuan', africa: 'idia', islamica: 'alhambra', india: 'akbar', modernismo: 'nery', dada: 'fonte' };
export const capa = (m) => { const o = obrasDe(m.id); return (o.find((x) => x.id === CAPA[m.id]) || o[0])?.id; };
const Fundo = ({ m, grande }) => { const c = capa(m); return c ? <Img id={c} grande={grande} /> : <span class="chapado" style={{ background: `conic-gradient(from 40deg at 62% 40%, ${m.pal[0]} 0 25%, ${m.pal[1]} 0 50%, ${m.pal[2]} 0 75%, ${m.pal[3]} 0)` }} />; };
const Curtir = ({ id, s }) => <button class={'redondo curte ' + (s.favs.includes(id) ? 'sim' : '')} aria-pressed={s.favs.includes(id)} aria-label={`Marcar ${mov(id).nome} como favorito`} onClick={(e) => { e.preventDefault(); e.stopPropagation(); curte(id); }}><Heart size={18} fill={s.favs.includes(id) ? 'currentColor' : 'none'} /></button>;
export function Estilos() {
  const s = useEstado(), [so, ss] = useState(false), l = [...MOVS].sort((a, b) => a.ano - b.ano).filter((m) => !so || s.favs.includes(m.id));
  return <><Topo t="Estilos" x="Marque os que você gosta. Eles mudam suas próximas aulas.">{s.favs.length > 0 && <button class={'pilula ' + (so ? 'escura' : '')} aria-pressed={so} onClick={() => ss(!so)}><Heart size={14} fill="currentColor" />{s.favs.length}</button>}</Topo>
    <div class="miolo"><div class="mural">{l.map((m) => <div class="peca"><A href={`/estilos/${m.id}`}><Fundo m={m} grande /><span><b>{m.nome}</b>{m.quando}</span></A><Curtir id={m.id} s={s} /></div>)}</div>{!l.length && <p class="vazio">Nenhum favorito ainda. Toque no coração de um estilo.</p>}</div></>;
}
function Pergunta({ q, fim }) {
  const [r, sr] = useState(null);
  return <div class="pergunta"><p>{q.p}</p>{q.o.map((o, i) => <button key={i} disabled={r !== null} class={r === null ? '' : i === q.c ? 'certa' : i === r ? 'errada' : 'apaga'} onClick={() => { sr(i); fim?.(i === q.c); }}>{o}{r !== null && i === q.c && <Check size={18} />}</button>)}<p class="porque" aria-live="polite">{r !== null && <><b>{r === q.c ? 'Isso.' : 'Quase.'}</b> {q.r}</>}</p></div>;
}
export function Estilo({ id }) {
  const s = useEstado(), m = mov(id), q = useMemo(() => m && embaralha(m.q), [id]); if (!m) return <Estilos />;
  const os = obrasDe(id).filter((o) => o.id !== capa(m)), a = aula(m.aula);
  return <article class="estilo"><div class="cartaz"><Fundo m={m} grande /><button class="redondo volta" aria-label="Voltar" onClick={() => volta('/estilos')}><X size={20} /></button><Curtir id={id} s={s} /><div><h1>{m.nome}</h1><p>{m.quando}, {m.onde}</p></div></div>
    <div class="miolo"><p class="abre">{m.x}</p>
      <section class="sinais"><h2>Como reconhecer</h2><ul>{m.sinais.map((x) => <li>{x}</li>)}</ul><div class="paleta" aria-hidden="true">{m.pal.map((c) => <i style={{ background: c }} />)}</div></section>
      {(os.length > 0 || m.links) && <section><h2>Obras para guardar</h2><div class="galeria">{capa(m) && <Obra id={capa(m)}><Img id={capa(m)} /><Leg id={capa(m)} /></Obra>}{os.map((o) => <Obra id={o.id}><Img id={o.id} /><Leg id={o.id} /></Obra>)}{m.links?.map(([t, d, u]) => <a class="obra fora" href={u} target="_blank" rel="noopener" style={{ '--a': m.pal[0], '--b': m.pal[3] }}><b>{t}</b><span>{d}</span><em>Ver a obra <ExternalLink size={14} /></em></a>)}</div></section>}
      <p class="florepoca clara"><Flower2 size={22} />{m.flor}</p>
      <section class="desenhe"><A href={`/aulas/${a.id}`}><img src={`/passos/${a.id}-5.webp`} alt="" width="900" height="900" loading="lazy" /><span><b>Desenhe nesse clima</b>{a.nome}, {a.min} min</span><ArrowRight size={20} /></A><A href={`/tempo?i=${noTempo(id)}`}><Globe2 size={28} strokeWidth={1.4} /><span><b>E no resto do mundo?</b>Veja a mesma época no mapa</span><ArrowRight size={20} /></A></section>
      <section><h2>Cai no vestibular</h2><Pergunta key={id} q={q} /></section></div></article>;
}
const Leg = ({ id }) => { const o = todas().find((x) => x.id === id); return <span class="leg"><b>{o.titulo}</b>{o.artista}</span>; };
const mist = (l) => { const a = [...l]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const embaralha = (q) => { const o = mist(q.o.map((t, i) => [t, i === q.c])); return { ...q, o: o.map((x) => x[0]), c: o.findIndex((x) => x[1]) }; };
export function rodada() {
  const obs = mist(todas().filter((o) => mov(o.mov))), usados = new Set(), im = [];
  for (const o of obs) { if (im.length === 5) break; if (usados.has(o.mov)) continue; usados.add(o.mov); const m = mov(o.mov), ops = mist([m, ...mist(MOVS.filter((x) => x.id !== o.mov)).slice(0, 3)]); im.push({ img: o.id, p: 'De que estilo é esta obra?', o: ops.map((x) => x.nome), c: ops.indexOf(m), r: `${o.titulo}, ${o.artista}. ${m.nome}: ${m.sinais.join(', ').toLowerCase()}.` }); }
  const tx = mist(MOVS).slice(0, 3).map((m) => embaralha(m.q));
  return mist([...im, ...tx]);
}
export function Jogo() {
  const s = useEstado(), [qs, sq] = useState(rodada), [i, si] = useState(0), [ac, sa] = useState(0), [resp, sr] = useState(false), q = qs[i];
  const prox = () => { si(i + 1); sr(false); scrollTo(0, 0); }; useEffect(() => { if (i === 8) muda({ jogo: Math.max(s.jogo, ac) }); }, [i]);
  const X0 = <header><button class="redondo" aria-label="Sair do jogo" onClick={() => volta('/')}><X size={20} /></button><div class="progresso"><i style={{ width: `${(i / 8) * 100}%` }} /></div><span class="conta">{Math.min(i + 1, 8)} de 8</span></header>;
  if (i === 8) return <main class="aula jogo fim">{X0}<div class="fim-flor"><img src="/jardim/flor.webp" alt="" width="420" height="420" /></div><h1>{ac} de 8</h1><p class="fim-x">{ac >= 7 ? 'Olho treinado. Você já reconhece de longe.' : ac >= 4 ? 'Metade do caminho é ver muitas vezes. Outra rodada?' : 'Todo mundo começa confundindo. Olhe os sinais de cada estilo e volte.'}</p><div class="linha centro"><button class="botao" onClick={() => { sq(rodada()); si(0); sa(0); }}>Jogar de novo</button><A class="botao vazado" href="/estilos">Ver os estilos</A></div></main>;
  return <main class="aula jogo">{X0}{q.img && <div class="jogo-img"><Img key={q.img} id={q.img} grande loading="eager" alt="Obra a identificar" /></div>}<Pergunta key={i} q={q} fim={(ok) => { sr(true); ok && sa(ac + 1); }} /><footer>{resp && <button class="botao cheio" onClick={prox}>{i === 7 ? 'Ver resultado' : 'Próxima'}<ArrowRight size={18} /></button>}</footer></main>;
}
