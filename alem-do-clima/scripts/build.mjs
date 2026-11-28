// Gerador de páginas do Além do Clima.
// Junta o layout (cabeçalho/rodapé) com cada página e grava o resultado em "dist/".
// Não usa nenhuma biblioteca externa: só precisa do Node.js.
// Uso:  node scripts/build.mjs

import { readFileSync, writeFileSync, mkdirSync, cpSync, rmSync, readdirSync, statSync, existsSync } from "node:fs";
import { join, relative, dirname, sep } from "node:path";
import { fileURLToPath } from "node:url";

const raiz = join(dirname(fileURLToPath(import.meta.url)), "..");
const src = join(raiz, "src");
const dist = join(raiz, "dist");

const site = JSON.parse(readFileSync(join(src, "data/site.json"), "utf8"));
const emBreve = JSON.parse(readFileSync(join(src, "data/em-breve.json"), "utf8"));
const categorias = JSON.parse(readFileSync(join(src, "data/categorias.json"), "utf8"));
const layout = readFileSync(join(src, "partials/layout.html"), "utf8");

const CORES_TEMA = { marca: "#0b1f33", educativo: "#0a5aa8", emergencial: "#b3261e" };

// ---------- Ícones (SVG simples, sem biblioteca) ----------
const traco = 'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"';
export const ICONES = {
  agua: `<svg viewBox="0 0 24 24" ${traco}><path d="M12 3s6 6.2 6 10.5A6 6 0 0 1 6 13.5C6 9.200 12 3 12 3z"/></svg>`,
  montanha: `<svg viewBox="0 0 24 24" ${traco}><path d="M3 20l6.500-11 4 6.500L16 12l5 8z"/></svg>`,
  raio: `<svg viewBox="0 0 24 24" ${traco}><path d="M13 2L4 14h7l-1 8 9-12h-7z"/></svg>`,
  sol: `<svg viewBox="0 0 24 24" ${traco}><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.900 4.900l1.400 1.400M17.700 17.700l1.400 1.400M2 12h2M20 12h2M4.900 19.100l1.400-1.400M17.700 6.300l1.400-1.400"/></svg>`,
  termometro: `<svg viewBox="0 0 24 24" ${traco}><path d="M14 14.800V5a2 2 0 0 0-4 0v9.800a4 4 0 1 0 4 0z"/></svg>`,
  floco: `<svg viewBox="0 0 24 24" ${traco}><path d="M12 2v20M4 7l16 10M20 7L4 17"/></svg>`,
  livro: `<svg viewBox="0 0 24 24" ${traco}><path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2zM4 19V5"/></svg>`,
  mapa: `<svg viewBox="0 0 24 24" ${traco}><path d="M9 4L3 6v14l6-2 6 2 6-2V4l-6 2zM9 4v14M15 6v14"/></svg>`,
  quiz: `<svg viewBox="0 0 24 24" ${traco}><circle cx="12" cy="12" r="10"/><path d="M9.100 9a3 3 0 0 1 5.800 1c0 2-3 3-3 3M12 17h.010"/></svg>`,
  telefone: `<svg viewBox="0 0 24 24" ${traco}><path d="M22 16.920v3a2 2 0 0 1-2.180 2 19.790 19.790 0 0 1-8.630-3.070 19.500 19.500 0 0 1-6-6A19.790 19.790 0 0 1 2.120 4.180 2 2 0 0 1 4.110 2h3a2 2 0 0 1 2 1.720c.130.960.360 1.900.700 2.810a2 2 0 0 1-.450 2.110L8.090 9.910a16 16 0 0 0 6 6l1.270-1.270a2 2 0 0 1 2.110-.450c.910.340 1.850.570 2.810.700A2 2 0 0 1 22 16.920z"/></svg>`,
  guia: `<svg viewBox="0 0 24 24" ${traco}><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8zM14 2v6h6M12 12v6M9 15l3 3 3-3"/></svg>`,
  relogio: `<svg viewBox="0 0 24 24" ${traco}><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>`,
  onda: `<svg viewBox="0 0 24 24" ${traco}><path d="M2 8c3-3 5-3 8 0s5 3 8 0l4-2M2 15c3-3 5-3 8 0s5 3 8 0l4-2"/></svg>`
};

// ---------- Utilidades ----------
const urlDe = (caminho) => (caminho === "" ? "/" : `/${caminho.replace(/^\/|\/$/g, "")}/`);

function preencher(modelo, dados) {
  return modelo.replace(/\{\{(\w+)\}\}/g, (_, k) => {
    if (!(k in dados)) throw new Error(`Variável não definida no modelo: {{${k}}}`);
    return dados[k];
  });
}

function menu(urlAtual) {
  return site.nav
    .map((i) => {
      const ativo = i.href === "/" ? urlAtual === "/" : urlAtual.startsWith(i.href);
      return `<li><a href="${i.href}"${ativo ? ' aria-current="page"' : ""}>${i.rotulo}</a></li>`;
    })
    .join("");
}

const paginasGeradas = [];

function gravar(caminho, meta, conteudo) {
  const url = urlDe(caminho);
  const tema = meta.tema || "marca";
  const titulo = meta.titulo === site.nome ? `${site.nome} — ${site.slogan}` : `${meta.titulo} | ${site.nome}`;
  const html = preencher(layout, {
    tema,
    corTema: CORES_TEMA[tema],
    titulo,
    descricao: (meta.descricao || site.descricao).replace(/"/g, "&quot;"),
    urlCompleta: site.url + url,
    siteUrl: site.url,
    siteNome: site.nome,
    siteSlogan: site.slogan,
    siteAtualizacao: site.ultimaAtualizacao,
    navItens: menu(url),
    conteudo
  });
  const destino = caminho === "" ? join(dist, "index.html") : join(dist, caminho, "index.html");
  mkdirSync(dirname(destino), { recursive: true });
  writeFileSync(destino, html);
  if (!meta.semIndice) paginasGeradas.push(url);
}

// ---------- Modelos das páginas automáticas ----------
function paginaEmBreve(p) {
  return `
<section class="heroi heroi--compacto fundo-escuro">
  <div class="container">
    <span class="rotulo">Em desenvolvimento · ${p.etapa}</span>
    <h1>${p.titulo}</h1>
    <p class="lead">${p.descricao}</p>
  </div>
</section>
<section class="secao">
  <div class="container">
    <div class="aviso aviso--rascunho" role="note">
      <div><strong>Esta página ainda está sendo construída.</strong>
      O conteúdo será publicado na ${p.etapa} do projeto.</div>
    </div>
    <p style="margin-top:1.5rem"><a class="botao botao--primario" href="/">Voltar ao início</a>
    <a class="botao botao--contorno" href="/ajuda/">Precisa de ajuda?</a></p>
  </div>
</section>`;
}

function paginaCategoria(c) {
  const blocos = [
    ["O que é", "Explicação simples do que é este evento climático e por que ele acontece."],
    ["Como identificar sinais de perigo", "Lista dos sinais que indicam que o risco está próximo."],
    ["Como agir antes", "Preparação: o que deixar pronto e o que verificar com antecedência."],
    ["Como agir durante", "O que fazer, passo a passo, enquanto o evento acontece."],
    ["Como agir depois", "Cuidados com a saúde, a casa e a volta para o local."],
    ["Quando procurar abrigo", "Situações em que é preciso sair de casa e para onde ir."],
    ["Quando acionar a Defesa Civil", "Quando ligar para o 199 e quais informações informar."],
    ["Links para orientações oficiais", "Páginas da Defesa Civil Nacional, da Defesa Civil de Santa Catarina e de outros órgãos."],
    ["Imagens e ilustrações", "Ilustrações explicativas e fotografias de eventos reais."]
  ];
  return `
<section class="heroi heroi--compacto fundo-escuro">
  <div class="container">
    <p><a href="/emergencial/" style="color:#fff">← Todas as categorias</a></p>
    <span class="rotulo">Área emergencial</span>
    <h1>${c.titulo}</h1>
    <p class="lead">${c.resumo}</p>
    <div class="heroi__acoes">
      <a class="botao botao--claro botao--grande" href="tel:199">Ligar para a Defesa Civil · 199</a>
      <a class="botao botao--contorno botao--grande" style="color:#fff" href="/ajuda/">Outros telefones</a>
    </div>
  </div>
</section>
<section class="secao">
  <div class="container">
    <div class="aviso aviso--rascunho" role="note" style="margin-bottom:2rem">
      <div><strong>Conteúdo em preparação.</strong> Os textos desta página serão enviados e revisados com base nas orientações oficiais. A estrutura abaixo já segue os itens obrigatórios do projeto.</div>
    </div>
    <div class="grade grade--2">
      ${blocos
        .map(
          ([t, d]) => `<article class="cartao"><h2 style="font-size:1.25rem">${t}</h2><p>${d}</p></article>`
        )
        .join("\n      ")}
    </div>
    <dl class="fonte-info" aria-label="Fonte da informação">
      <div><dt>Fonte oficial</dt><dd>A definir (Defesa Civil Nacional / Defesa Civil de SC)</dd></div>
      <div><dt>Data de atualização</dt><dd>—</dd></div>
      <div><dt>Validade</dt><dd>—</dd></div>
    </dl>
  </div>
</section>`;
}

// ---------- Build ----------
rmSync(dist, { recursive: true, force: true });
mkdirSync(dist, { recursive: true });
if (existsSync(join(raiz, "public"))) cpSync(join(raiz, "public"), dist, { recursive: true });

// 1) páginas escritas à mão em src/pages
function listar(dir) {
  return readdirSync(dir).flatMap((n) => {
    const p = join(dir, n);
    return statSync(p).isDirectory() ? listar(p) : [p];
  });
}
const manuais = new Set();
for (const arq of listar(join(src, "pages"))) {
  if (!arq.endsWith(".html")) continue;
  let texto = readFileSync(arq, "utf8");
  const m = texto.match(/^<!--(\{[\s\S]*?\})-->\s*/);
  if (!m) throw new Error(`Falta o bloco de informações no topo de ${arq}`);
  const meta = JSON.parse(m[1]);
  texto = texto.slice(m[0].length);
  let rel = relative(join(src, "pages"), arq).split(sep).join("/").replace(/\.html$/, "");
  rel = rel === "index" ? "" : rel.replace(/\/index$/, "");
  if (rel === "404") {
    meta.semIndice = true;
    const html = preencher(layout, {
      tema: "marca", corTema: CORES_TEMA.marca,
      titulo: `${meta.titulo} | ${site.nome}`, descricao: meta.descricao,
      urlCompleta: site.url + "/", siteUrl: site.url, siteNome: site.nome,
      siteSlogan: site.slogan, siteAtualizacao: site.ultimaAtualizacao,
      navItens: menu("/404"), conteudo: texto
    }).replace("</title>", "</title>\n  <meta name=\"robots\" content=\"noindex\">");
    writeFileSync(join(dist, "404.html"), html);
    continue;
  }
  manuais.add(rel);
  // Cartões de categoria são inseridos onde a página tiver o marcador
  if (texto.includes("<!--CATEGORIAS-->")) {
    const cartoes = categorias
      .map(
        (c) => `<a class="cartao" href="/emergencial/${c.slug}/">
        <span class="cartao__icone">${ICONES[c.icone]}</span>
        <h3>${c.titulo}</h3><p>${c.resumo}</p>
        <span class="cartao__seta">Ver orientações →</span></a>`
      )
      .join("\n      ");
    texto = texto.replace("<!--CATEGORIAS-->", cartoes);
  }
  // {{icone:nome}} vira o desenho do ícone
  texto = texto.replace(/\{\{icone:(\w+)\}\}/g, (_, n) => ICONES[n] || "");
  gravar(rel, meta, texto);
}

// 2) páginas "em breve"
for (const p of emBreve) {
  if (manuais.has(p.caminho)) continue;
  gravar(p.caminho, { titulo: p.titulo, tema: p.tema, descricao: p.descricao }, paginaEmBreve(p));
}

// 3) uma página por categoria de desastre
for (const c of categorias) {
  gravar(`emergencial/${c.slug}`, { titulo: c.titulo, tema: "emergencial", descricao: `${c.resumo} Saiba como identificar sinais de perigo e como agir antes, durante e depois.` }, paginaCategoria(c));
}

// 4) sitemap e robots
const lista = [...new Set(paginasGeradas)].sort();
writeFileSync(
  join(dist, "sitemap.xml"),
  `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${lista
    .map((u) => `  <url><loc>${site.url}${u}</loc></url>`)
    .join("\n")}\n</urlset>\n`
);
writeFileSync(join(dist, "robots.txt"), `User-agent: *\nAllow: /\n\nSitemap: ${site.url}/sitemap.xml\n`);

console.log(`✔ ${lista.length} páginas geradas em dist/`);
