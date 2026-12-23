# Ateliê da Cacá

Aulas curtas de desenho com flores, usando o que tem no estojo, e a história da arte por trás delas. Site: https://caca-drawings.pages.dev

- **Publicação:** cada merge em `main` publica sozinho no Cloudflare Pages (`npm ci && npm run build`, saída em `dist`).
- **Rodar aqui:** `npm install && npm run dev`. Testes: `npm test`.

| Onde | O quê |
| --- | --- |
| `src/data/aulas.js` | As 21 aulas: passos, truques, material e obra ligada |
| `src/data/movimentos.js`, `tempo.js` | Estilos, perguntas e linha do tempo |
| `src/telas/Ajustes.jsx` (`Abertura`) | A mensagem de Natal da primeira abertura |
| `scripts/desenhos.py`, `marca.py` | Geram os desenhos das aulas, as flores do jardim e os ícones |
| `scripts/obras.py`, `museus.py` | Baixam as obras com licença livre e registram os créditos |
| `worker/lembretes.js` | Worker `caca-lembretes`: avisos por push, de hora em hora |
| `supabase/caca.sql` | Schema isolado `caca` dos avisos |

O progresso e as fotos ficam só no aparelho. O servidor guarda apenas a inscrição de avisos, a próxima aula, o número de flores e o último dia de desenho.
