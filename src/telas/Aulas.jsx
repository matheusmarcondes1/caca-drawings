import { useEffect, useRef, useState } from 'preact/hooks';
import { X, ArrowRight, ArrowLeft, Camera, Lightbulb, Check, ZoomIn } from 'lucide-preact';
import { A, Desenho, Lapis, Obra, Img, Topo, obra, vai, volta } from '../ui.jsx';
import { useEstado, muda, marcaDia, hoje, guardaFoto, proxima } from '../estado.js';
import { AULAS, NIVEIS, aula } from '../data/aulas.js';
import { mov } from '../data/movimentos.js';
export function Aulas() {
  const s = useEstado(), p = proxima(s);
  return <><Topo t="Aulas" x="Comece por qualquer uma. As de cima são as mais fáceis." /><div class="miolo">{NIVEIS.map((n) => <section class="nivel"><header><h2>{n.nome}</h2><p>{n.x}</p></header><div class="herbario">{AULAS.filter((a) => a.n === n.n).map((a) => { const f = s.feitas[a.id]; return <A href={`/aulas/${a.id}`} class={'planta ' + (f ? 'feita' : '') + (p?.id === a.id ? ' agora' : '')}><span class="planta-img"><img src={`/passos/${a.id}-5.webp`} alt="" width="900" height="900" loading="lazy" />{f && <img class="cor" src={`/jardim/${a.id}.webp`} alt="" loading="lazy" />}</span><b>{a.nome}</b><small>{f ? <><Check size={13} /> No jardim</> : s.passo[a.id] ? `Passo ${s.passo[a.id] + 1} de 5` : `${a.min} min`}</small></A>; })}</div></section>)}</div></>;
}
export function Aula({ id }) {
  const a = aula(id), s = useEstado(), [i, si] = useState(() => (s.feitas[id] ? -1 : s.passo[id] || -1)), [zoom, sz] = useState(false), [foto, sfo] = useState(''), arq = useRef(), x0 = useRef(null), alvo = useRef();
  useEffect(() => { let w; const f = () => navigator.wakeLock?.request('screen').then((r) => { w = r; }).catch(() => {}); f(); const v = () => document.visibilityState === 'visible' && f(); document.addEventListener('visibilitychange', v); return () => { document.removeEventListener('visibilitychange', v); w?.release(); }; }, []);
  useEffect(() => { if (a) for (let k = 1; k < 6; k++) new Image().src = `/passos/${id}-${k}.webp`; }, [id]);
  const ir = (n) => { if (n < -1 || n > 5) return; si(n); sz(false); scrollTo(0, 0); if (n >= 0 && n < 5 && !s.feitas[id]) muda((q) => ({ passo: { ...q.passo, [id]: n } })); if (n === 5) { muda((q) => { const { [id]: _, ...r } = q.passo; return { feitas: { ...q.feitas, [id]: q.feitas[id] || hoje() }, passo: r }; }); marcaDia(); } setTimeout(() => alvo.current?.focus({ preventScroll: true }), 30); };
  useEffect(() => { const k = (e) => { if (document.querySelector('dialog[open]')) return; if (e.key === 'ArrowRight') ir(i + 1); if (e.key === 'ArrowLeft') ir(i - 1); if (e.key === 'Escape') volta('/aulas'); }; addEventListener('keydown', k); return () => removeEventListener('keydown', k); });
  if (!a) return <div class="miolo vazio"><h1>Essa aula não existe</h1><A class="botao" href="/aulas">Ver todas as aulas</A></div>;
  const o = obra(a.obra) ? a.obra : null, m = mov(a.mov), px = proxima(s), passo = a.passos[i];
  const X0 = <button class="redondo" aria-label="Sair da aula" onClick={() => volta('/aulas')}><X size={20} /></button>;
  const levaFoto = async (e) => { const f = e.target.files[0]; if (!f) return; sfo('indo'); try { await guardaFoto(f, id); sfo('ok'); } catch { sfo('erro'); } };
  if (i === 5) return <main class="aula fim"><header>{X0}</header><div class="fim-flor"><img src={`/jardim/${id}.webp`} alt={`${a.nome} em flor`} width="520" height="520" /></div><h1 ref={alvo} tabIndex={-1}>{a.nome} floresceu</h1><p class="fim-x">Já está no seu jardim. O seu desenho não precisa ficar igual ao nosso.</p>
    <div class="linha centro"><button class="botao" onClick={() => arq.current.click()} disabled={foto === 'indo'}>{foto === 'ok' ? <><Check size={18} />Guardado no caderno</> : <><Camera size={18} />Guardar foto no caderno</>}</button><input ref={arq} type="file" accept="image/*" hidden onChange={levaFoto} /></div>{foto === 'erro' && <p role="alert" class="fim-x">Não consegui abrir essa foto. Tente tirar outra.</p>}
    <section class="ponte">{o && <Obra id={o}><Img id={o} grande /></Obra>}<div><p>{a.ponte}</p><A class="pilula escura" href={`/estilos/${a.mov}`}>{m.nome}</A></div></section>
    <div class="linha centro">{px ? <A class="botao vazado" href={`/aulas/${px.id}`}>Próxima: {px.nome}</A> : null}<A class="botao vazado" href="/">Ver o jardim</A></div></main>;
  return <main class="aula" onTouchStart={(e) => { x0.current = e.touches.length === 1 && !zoom ? [e.touches[0].clientX, e.touches[0].clientY] : null; }} onTouchEnd={(e) => { if (!x0.current) return; const t = e.changedTouches[0], d = t.clientX - x0.current[0], y = t.clientY - x0.current[1]; if (Math.abs(d) > 60 && Math.abs(y) < 50) ir(i + (d < 0 ? 1 : -1)); }}>
    <header>{X0}<div class="progresso" role="progressbar" aria-valuemin={0} aria-valuemax={5} aria-valuenow={Math.max(i + 1, 0)} aria-label="Passos da aula"><i style={{ width: `${(Math.max(i + 1, 0) / 5) * 100}%` }} /></div><span class="conta">{i < 0 ? `${a.min} min` : `${i + 1} de 5`}</span></header>
    <button class={'palco ' + (zoom ? 'zoom' : '')} onClick={() => sz(!zoom)} aria-label={zoom ? 'Afastar o desenho' : 'Aproximar o desenho'}><Desenho id={id} passo={i < 0 ? 5 : i + 1} alt={i < 0 ? `Desenho pronto: ${a.nome}` : `${a.nome}, passo ${i + 1}: ${passo[0]}`} />{!zoom && <ZoomIn class="lupa" size={18} />}</button>
    <div class="fala">{i < 0 ? <><h1 ref={alvo} tabIndex={-1}>{a.nome}</h1><p>{a.gancho}</p><div class="linha kit-linha">{a.kit.map((k) => <Lapis k={k} />)}</div></> : <><h1 ref={alvo} tabIndex={-1}>{passo[0]}</h1><p>{passo[1]}</p><Lapis k={passo[2]} />{i === 2 && <p class="truque"><Lightbulb size={18} />{a.truque}</p>}</>}</div>
    <footer>{i >= 0 && <button class="redondo grande" aria-label="Passo anterior" onClick={() => ir(i - 1)}><ArrowLeft size={20} /></button>}<button class="botao cheio" onClick={() => ir(i + 1)}>{i < 0 ? 'Peguei o estojo' : i === 4 ? 'Terminei' : 'Próximo passo'}<ArrowRight size={18} /></button></footer></main>;
}
