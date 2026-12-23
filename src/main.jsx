import '@fontsource/yeseva-one/400.css';
import '@fontsource-variable/albert-sans/wght.css';
import './estilo.css';
import { render } from 'preact';
import { useEffect } from 'preact/hooks';
import { Flower2, House, Globe2, Palette, BookImage } from 'lucide-preact';
import { A, useRota } from './ui.jsx';
import { useEstado } from './estado.js';
import { sincroniza } from './avisos.js';
import { Hoje } from './telas/Hoje.jsx';
import { Aulas, Aula } from './telas/Aulas.jsx';
import { Tempo } from './telas/Tempo.jsx';
import { Estilos, Estilo, Jogo } from './telas/Estilos.jsx';
import { Caderno, Estojo, Olho } from './telas/Caderno.jsx';
import { Ajustes, Creditos, Abertura } from './telas/Ajustes.jsx';
const MENU = [['/', 'Hoje', House], ['/aulas', 'Aulas', Flower2], ['/tempo', 'Tempo', Globe2], ['/estilos', 'Estilos', Palette], ['/caderno', 'Caderno', BookImage]];
function App() {
  const u = useRota(), s = useEstado(), [, a, b] = u.pathname.split('/');
  useEffect(() => { sincroniza(); }, [s.feitas, s.dias, s.passo]);
  if (!s.aberto) return <Abertura />;
  if (a === 'aulas' && b) return <Aula id={b} key={b} />;
  if (a === 'jogo') return <Jogo />;
  const T = { '': Hoje, aulas: Aulas, tempo: Tempo, estilos: b ? Estilo : Estilos, caderno: Caderno, estojo: Estojo, olho: Olho, ajustes: Ajustes, creditos: Creditos }[a] || Hoje;
  return <div class={'casca t-' + (a || 'hoje')}>
    <nav class="menu" aria-label="Principal"><A href="/" class="marca"><img src="/jardim/flor.webp" alt="" width="40" height="40" /><span>Ateliê da Cacá</span></A>
      {MENU.map(([h, n, I]) => <A href={h} aria-current={(h === '/' ? !a : '/' + a === h) ? 'page' : undefined}><I size={22} strokeWidth={1.7} />{n}</A>)}</nav>
    <main key={u.pathname}><T id={b} u={u} /></main></div>;
}
render(<App />, document.getElementById('app'));
if ('serviceWorker' in navigator && import.meta.env.PROD) navigator.serviceWorker.register('/sw.js');
