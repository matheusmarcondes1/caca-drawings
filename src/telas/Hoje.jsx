import { useMemo, useState } from 'preact/hooks';
import { Settings2, RefreshCw, Check, Play } from 'lucide-preact';
import { A, Desenho, Img, Obra, Petalas, todas, vai, obra } from '../ui.jsx';
import { useEstado, proxima, semana, marcaDia, hoje } from '../estado.js';
import { instalado } from '../avisos.js';
import { AULAS } from '../data/aulas.js';
import { FAISCAS } from '../data/kit.js';
export function Jardim({ s }) {
  const f = AULAS.filter((a) => s.feitas[a.id]);
  if (!f.length) return <img class="capa" src="/jardim/capa.webp" alt="Buquê de flores em roxo, lilás e dourado" width="900" height="900" />;
  return <div class={'canteiro ' + (f.length < 5 ? 'poucas' : '')} tabIndex={0} role="group" aria-label={`Seu jardim: ${f.length} de ${AULAS.length} flores`}>{f.map((a, i) => <A href={`/aulas/${a.id}`} style={{ '--i': i, '--h': [0, -26, -8, -38, -16][i % 5] + 'px' }}><img src={`/jardim/${a.id}.webp`} alt={a.nome} width="520" height="520" /></A>)}{Array.from({ length: Math.min(3, AULAS.length - f.length) }, () => <svg class="broto" viewBox="0 0 40 60" aria-hidden="true"><path d="M20 60V26M20 38C8 38 5 28 5 22c10 0 15 6 15 16zM20 32c12 0 15-10 15-16-10 0-15 6-15 16z" /></svg>)}</div>;
}
export function Hoje() {
  const s = useEstado(), p = proxima(s), n = Object.keys(s.feitas).length, h = new Date().getHours(), dia = Math.floor(Date.now() / 864e5);
  const [fx, sf] = useState(dia % FAISCAS.length), od = useMemo(() => { const flor = todas(); return flor[(dia * 7) % flor.length]; }, []);
  const sem = semana(s.dias), feito = s.dias.includes(hoje());
  return <>
    <section class="jardim"><div class="jardim-txt"><p>{h < 5 ? 'Boa madrugada' : h < 12 ? 'Bom dia' : h < 18 ? 'Boa tarde' : 'Boa noite'}, Cacá</p>
      <h1>{n === 0 ? 'Um jardim inteiro espera por você.' : n === AULAS.length ? 'Seu jardim floresceu inteiro.' : `${n} ${n === 1 ? 'flor' : 'flores'} no seu jardim.`}</h1></div>
      <A href="/ajustes" class="redondo claro" aria-label="Instalar, avisos e ajustes"><Settings2 size={20} /></A><Jardim s={s} /></section>
    <div class="miolo">
      {!instalado() && s.dicaInstalar < 1 && <A href="/ajustes" class="faixa"><img src="/icones/icone-192.png" alt="" width="44" height="44" /><span><b>Coloque o Ateliê na tela inicial</b>Leva um minuto. Abre como app e funciona sem internet.</span></A>}
      {p ? <section class="proxima"><A href={`/aulas/${p.id}`} class="proxima-img" aria-label={`Abrir aula ${p.nome}`}><Desenho id={p.id} alt={`Desenho pronto: ${p.nome}`} /></A><div><h2>{p.nome}</h2><p>{p.gancho}</p><button class="botao" onClick={() => vai(`/aulas/${p.id}`)}><Play size={18} fill="currentColor" />{s.passo[p.id] ? 'Continuar' : 'Desenhar'}, {p.min} min</button></div></section>
        : <section class="proxima"><A href="/caderno" class="proxima-img"><Desenho id="buque" alt="Buquê desenhado a grafite" /></A><div><h2>Você fez todas</h2><p>Refaça a primeira e compare as duas no caderno.</p><button class="botao" onClick={() => vai('/caderno')}>Abrir o caderno</button></div></section>}
      <section class="dupla">
        <div class="faisca"><h2>Só tenho 5 minutos</h2><p>{FAISCAS[fx]}</p><div class="linha"><button class="botao peq" onClick={marcaDia} disabled={feito}>{feito ? <><Check size={16} />Desenhei hoje</> : 'Já desenhei'}</button><button class="redondo" aria-label="Outra ideia" onClick={() => sf((fx + 1) % FAISCAS.length)}><RefreshCw size={18} /></button></div></div>
        <div class="ritmo"><Petalas dias={sem} tam={128} /><p>{sem.some(Boolean) ? 'Uma pétala para cada dia em que você desenhou.' : 'Desenhe hoje e a primeira pétala abre.'}</p></div></section>
      <section class="dodia"><Obra id={od.id} cl="cheia"><Img id={od.id} grande /><span class="legenda"><b>{od.titulo}</b>{od.artista}, {od.ano}</span></Obra></section>
      <section class="atalhos"><A href="/estojo"><img src="/estojo.webp" alt="" loading="lazy" width="1120" height="813" /><b>Seu estojo</b><span>Para que serve cada coisa</span></A><A href="/jogo">{obra('noite') && <Img id="noite" />}<b>De quem é?</b><span>8 perguntas, estilo vestibular</span></A><A href="/olho"><img src="/passos/mestre-1.webp" alt="" loading="lazy" width="900" height="900" onError={(e) => { e.target.src = '/passos/rosa-2.webp'; }} /><b>Olho mágico</b><span>Transforme foto em guia de desenho</span></A></section>
    </div></>;
}
