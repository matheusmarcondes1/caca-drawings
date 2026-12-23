import { useEffect, useRef, useState } from 'preact/hooks';
import { Share, SquarePlus, EllipsisVertical, Ellipsis, BellRing, Check, Download, Upload, ArrowRight } from 'lucide-preact';
import { A, Img, Topo, todas } from '../ui.jsx';
import { useEstado, muda, pega } from '../estado.js';
import { aoInstalar, desligar, ehIOS, instalado, instalar, ligar, podeAvisar, temPedido, testar } from '../avisos.js';
import { MOVS } from '../data/movimentos.js';
import { capa } from './Estilos.jsx';
const DIAS = ['D', 'S', 'T', 'Q', 'Q', 'S', 'S'], NOMES = ['Domingo', 'Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta', 'Sábado'];
export function Instalar() {
  const [, r] = useState(0), [ios, si] = useState(ehIOS); useEffect(() => aoInstalar(() => r((n) => n + 1)), []);
  if (instalado()) return <p class="ok"><Check size={18} />O Ateliê já está instalado neste aparelho.</p>;
  const P = ios ? [[Share, 'Abra no Safari e toque em Compartilhar', 'O quadrado com uma seta para cima. Não achou? Toque em ••• primeiro.'], [SquarePlus, 'Escolha Adicionar à Tela de Início', 'Role a lista para baixo se ela não aparecer.'], [Check, 'Toque em Adicionar', 'Depois abra pelo ícone da flor. É por lá que os avisos funcionam.']]
    : [[EllipsisVertical, 'No Chrome, abra o menu de três pontos', 'Fica no alto, à direita.'], [SquarePlus, 'Toque em Instalar app', 'Em alguns celulares aparece Adicionar à tela inicial.'], [Check, 'Confirme em Instalar', 'A flor roxa aparece junto dos seus apps.']];
  return <div class="instalar"><div class="grupo" role="group" aria-label="Seu celular"><button aria-pressed={!ios} onClick={() => si(false)}>Android</button><button aria-pressed={ios} onClick={() => si(true)}>iPhone</button></div>{!ios && temPedido() && <button class="botao" onClick={instalar}><Download size={18} />Instalar agora</button>}<ol>{P.map(([I, t, x]) => <li><i><I size={24} strokeWidth={1.6} /></i><div><b>{t}</b><p>{x}</p></div></li>)}</ol></div>;
}
export function Avisos() {
  const s = useEstado(), a = s.aviso, [h, sh] = useState(a?.hora ?? 19), [d, sd] = useState(a?.dias ?? [1, 3, 6]), [m, sm] = useState(''), [ind, si] = useState(false);
  const faz = async (f, ok) => { si(true); sm(''); try { await f(); sm(ok); } catch (e) { sm(e.message === 'negado' ? 'Os avisos estão bloqueados. Libere nas configurações do celular, em Notificações, e tente de novo.' : 'Não deu certo agora. Confira a internet e tente de novo.'); } si(false); };
  if (ehIOS && !instalado()) return <p>No iPhone, os avisos só funcionam com o app instalado. Siga os passos acima, abra pelo ícone e volte aqui.</p>;
  if (!podeAvisar()) return <p>Este navegador não recebe avisos. No Android, use o Chrome.</p>;
  const mudou = a && (a.hora !== h || a.dias.join() !== d.join());
  return <div class="avisos"><p>Um convite curto, no horário que você escolher. Se já desenhou no dia, ele não chega.</p><div class="dias" role="group" aria-label="Dias">{DIAS.map((x, i) => <button aria-pressed={d.includes(i)} aria-label={NOMES[i]} onClick={() => sd(d.includes(i) ? d.filter((y) => y !== i) : [...d, i].sort())}>{x}</button>)}</div><label>Horário<select value={h} onChange={(e) => sh(+e.target.value)}>{Array.from({ length: 16 }, (_, i) => i + 7).map((x) => <option value={x}>{x}h</option>)}</select></label>
    <div class="linha">{(!a || mudou) && <button class="botao" disabled={ind || !d.length} onClick={() => faz(() => ligar(h, d), 'Avisos ligados.')}><BellRing size={18} />{a ? 'Salvar horário' : 'Ligar avisos'}</button>}{a && !mudou && <button class="botao" disabled={ind} onClick={() => faz(testar, 'Enviado. Deve chegar em alguns segundos.')}>Mandar um teste</button>}{a && <button class="botao vazado" disabled={ind} onClick={() => faz(desligar, 'Avisos desligados.')}>Desligar</button>}</div><p role="status">{m}</p></div>;
}
export function Ajustes() {
  const arq = useRef(), [m, sm] = useState(''); useEffect(() => { muda({ dicaInstalar: 1 }); }, []);
  const salva = () => { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify({ ...pega(), aviso: null })], { type: 'application/json' })); a.download = 'atelie-copia.json'; a.click(); };
  const poe = async (e) => { try { const d = JSON.parse(await e.target.files[0].text()); if (typeof d.feitas !== 'object' || !Array.isArray(d.dias) || !Array.isArray(d.favs)) throw 0; muda({ feitas: d.feitas, dias: d.dias, favs: d.favs, passo: d.passo || {}, jogo: +d.jogo || 0 }); sm('Jardim restaurado.'); } catch { sm('Esse arquivo não é uma cópia do Ateliê.'); } };
  return <><Topo t="Ajustes" /><div class="miolo ajustes"><section><h2>Na tela inicial</h2><Instalar /></section><section><h2>Avisos</h2><Avisos /></section><section><h2>Trocou de celular?</h2><p>Leve seu jardim junto. As fotos do caderno você baixa uma a uma.</p><div class="linha"><button class="pilula" onClick={salva}><Download size={14} />Salvar cópia</button><button class="pilula" onClick={() => arq.current.click()}><Upload size={14} />Restaurar</button><input ref={arq} type="file" accept=".json,application/json" hidden onChange={poe} /></div><p role="status">{m}</p></section><section><A href="/creditos" class="simples">Créditos das imagens</A></section></div></>;
}
export const Creditos = () => <><Topo t="Créditos" x="Obras em domínio público ou com licença livre, de museus e do Wikimedia Commons. Obras ainda protegidas aparecem só como link." /><div class="miolo"><ul class="creditos">{todas().map((o) => <li><a href={o.fonte} target="_blank" rel="noopener"><b>{o.titulo}</b>, {o.artista}</a><small>{o.credito} ({o.licenca}). Imagem redimensionada.</small></li>)}</ul></div></>;
export function Abertura() {
  const s = useEstado(), [e, se] = useState(0), t = useRef(), esc = ['pos', 'ukiyoe', 'impressionismo', 'nouveau', 'barroco', 'renascimento', 'egito', 'romantismo', 'expressionismo'].map((i) => MOVS.find((m) => m.id === i)).filter((m) => capa(m));
  const abre = () => { if (e) return; se(1); setTimeout(() => se(2), matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 1500); }; useEffect(() => { if (e > 1) t.current?.focus(); }, [e]);
  const pula = () => { muda({ aberto: true }); };
  if (e < 3) return <main class={'abertura e' + e}><div class="dentro"><img src="/jardim/capa.webp" alt="" width="900" height="900" /><h1 ref={t} tabIndex={-1}>Feliz Natal, Cacá</h1><p>Este ateliê veio junto com o estojo. São 21 flores, uma de cada vez.</p>{e === 2 && <button class="botao" onClick={() => se(3)}>Entrar</button>}</div>{e < 2 && <button class="tampa" onClick={abre} aria-label="Abrir o estojo"><i class="a" /><i class="b" /><span class="ziper" /><span class="puxa" /><em>Toque para abrir</em></button>}</main>;
  return <main class="escolha"><h1>O que prende seu olho?</h1><p>Escolha até três. Suas aulas começam por aí.</p><div class="mural fixo">{esc.map((m) => { const on = s.favs.includes(m.id); return <button class={'peca ' + (on ? 'on' : '')} aria-pressed={on} onClick={() => muda({ favs: on ? s.favs.filter((x) => x !== m.id) : [...s.favs, m.id].slice(-3) })}><Img id={capa(m)} loading="eager" /><span><b>{m.nome}</b></span>{on && <i><Check size={18} /></i>}</button>; })}</div><footer><button class="botao cheio" onClick={pula}>{s.favs.length ? 'Ver meu jardim' : 'Pular'}<ArrowRight size={18} /></button></footer></main>;
}
