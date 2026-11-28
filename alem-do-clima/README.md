# Além do Clima

Plataforma de educação climática e prevenção de desastres.

## Ver no computador
Precisa do Node.js instalado (nodejs.org). No terminal, dentro desta pasta:

    npm run dev

Abra http://localhost:3000

## Publicar na Vercel
1. Envie esta pasta para um repositório no GitHub.
2. Em vercel.com, clique em **Add New → Project** e escolha o repositório.
3. Não mude nada: o arquivo `vercel.json` já configura tudo. Clique em **Deploy**.

## Onde mexer
| Quero mudar... | Arquivo |
|---|---|
| Cores e tamanhos | `public/assets/css/tokens.css` |
| Menu e dados gerais do site | `src/data/site.json` |
| Categorias de desastre | `src/data/categorias.json` |
| Cabeçalho e rodapé | `src/partials/layout.html` |
| Uma página | `src/pages/...` |

Depois de editar, rode `npm run build` (a Vercel faz isso sozinha).
Decisões do projeto: `docs/DECISOES-E-DUVIDAS.md`.
