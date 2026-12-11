#!/usr/bin/env python3
"""Gera public/index.html e as páginas provisórias de public/pages/ com cabeçalho/rodapé idênticos.
Uso (na raiz do projeto): python3 ferramentas/gerar-paginas.py
Ferramenta opcional: o site publicado é só HTML/CSS/JS estático em public/."""
import pathlib, json, html
from datetime import date
P = pathlib.Path(__file__).resolve().parent.parent / "public"
NAV = [("index","Início","i-home"),("aprenda","Aprenda","i-book"),("agir","Saiba como agir","i-shield"),("mapa","Mapa","i-pin"),("fontes","Fontes","i-doc")]
def ic(r,i,c="icon"): return f'<svg class="{c}" aria-hidden="true" focusable="false"><use href="{r}assets/icons/sprite.svg#{i}"/></svg>'
def url(r,s): return f"{r}index.html" if s=="index" else (f"{r}pages/{s}.html" if r=="" else f"{s}.html")
def shell(slug,title,desc,body,root,css="",js=""):
    nav="".join(f'<a href="{url(root,s)}"{" aria-current=\"page\"" if s==slug else ""}>{ic(root,i)}{t}</a>' for s,t,i in NAV)
    emerg=f'<a class="btn btn--emerg" href="{url(root,"contatos")}"{" aria-current=\"page\"" if slug=="contatos" else ""}>{ic(root,"i-alert")}Central Emergencial</a>'
    return f'''<!DOCTYPE html>
<html lang="pt-BR" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#073B4C">
<link rel="icon" href="{root}assets/icons/logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}css/tokens.css">
<link rel="stylesheet" href="{root}css/base.css">
<link rel="stylesheet" href="{root}css/components.css">{css and f'<link rel="stylesheet" href="{root}css/{css}.css">'}
<script src="{root}js/main.js" defer></script>{"".join(f'<script src="{root}js/{j}.js" defer></script>' for j in js.split(",") if j)}
</head>
<body>
<a class="skip" href="#conteudo">Ir para o conteúdo</a>
<header class="header"><div class="wrap header__in">
<a class="brand" href="{url(root,"index")}" aria-label="Além do Clima — página inicial"><img src="{root}assets/icons/logo.svg" alt="" width="56" height="56"><span>Além do <b>Clima</b></span></a>
<nav class="nav" id="nav" aria-label="Principal">{nav}</nav>
<div class="header__act">{emerg}<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" aria-label="Abrir menu"><svg class="icon i-open" aria-hidden="true" focusable="false"><use href="{root}assets/icons/sprite.svg#i-menu"/></svg><svg class="icon i-close" aria-hidden="true" focusable="false"><use href="{root}assets/icons/sprite.svg#i-close"/></svg></button></div>
</div></header>
<main id="conteudo" tabindex="-1">
{body}
</main>
<footer class="footer"><div class="wrap">
<p><strong>Além do Clima</strong> — projeto estudantil do Instituto Elements (Yasmin e Yago). Não é serviço oficial nem substitui Defesa Civil, Corpo de Bombeiros, SAMU, INPE, INMET ou Cemaden.</p>
<p>Em emergência, ligue 199 (Defesa Civil), 193 (Bombeiros) ou 192 (SAMU). <a href="{url(root,"contatos")}">Central Emergencial</a></p>
<p>Versão de desenvolvimento (I03): conteúdo ainda não revisado editorialmente.</p>
</div></footer>
</body>
</html>
'''
def link(root,s,label,cls): return f'<a class="btn {cls}" href="{url(root,s)}">{label}{ic(root,"i-arrow")}</a>'
def home():
    r=""
    tools=[("mapa","Mapa Interativo","i-pin"),("checklist","Checklist Preventivo","i-clip"),("quiz","Quiz de Prevenção","i-game"),("guia","Guia Offline","i-doc"),("faq","Perguntas Frequentes","i-chat")]
    tl="".join(f'<li><a href="{url(r,s)}">{ic(r,i)}<span>{t}</span></a></li>' for s,t,i in tools)
    return f'''<div class="hero"><img class="hero__bg" src="assets/images/hero.svg" alt="" width="1600" height="700"><div class="hero__veil"></div>
<div class="hero__txt"><h1>Além do Clima</h1><p class="hero__sub">Entenda o clima. Prepare-se para os impactos.</p>
<p class="hero__lead"><strong>Informação</strong> confiável e orientações práticas para você e sua comunidade.</p>
{link(r,"aprenda","Conheça o El Niño","btn--prim")}</div></div>
<div class="wrap">
<section class="journeys" aria-label="Jornadas">
<article class="card card--edu"><div><h2>Jornada Educacional</h2><p>Conheça o El Niño e seus impactos.</p>{link(r,"aprenda","Explorar conteúdos","btn--out")}</div><img class="card__img" src="assets/images/jornada-educacional.svg" alt="Globo terrestre sobre uma pilha de livros" width="220" height="200"></article>
<article class="card card--emerg"><div><h2>Jornada Emergencial</h2><p>Saiba como agir em situações de risco.</p>{link(r,"agir","Acessar orientações","btn--out-r")}</div><img class="card__img" src="assets/images/jornada-emergencial.svg" alt="Escudo com sinal de confirmação, maleta de primeiros socorros e lanterna" width="220" height="200"></article>
</section>
<section class="tools" aria-labelledby="t-explore"><div class="tools__intro">{ic(r,"i-compass")}<div><h2 id="t-explore">Explore e descubra</h2><p>Ferramentas e recursos para se preparar melhor.</p></div></div><ul>{tl}</ul></section>
<section class="mapcard" aria-labelledby="t-mapa"><div><h2 id="t-mapa">Mapa Interativo do Brasil</h2><p>Escolha uma região e veja impactos possíveis e cuidados preventivos, com fontes e datas. É um mapa educativo, não uma previsão ou alerta.</p>{link(r,"mapa","Acessar o mapa","btn--white")}</div><img src="assets/images/mapa-teaser.svg" alt="" width="240" height="250"></section>
<div class="src"><a href="{url(r,"fontes")}">{ic(r,"i-book")}Fontes e Referências</a><span>Instituições oficiais e materiais consultados</span><span class="note">{ic(r,"i-cal")}<a href="{url(r,"aprenda")}#situacao">Situação atual: boletim NOAA/CPC de 12/11/2026</a></span></div>
</div>
<div class="wave" aria-hidden="true"><svg viewBox="0 0 1440 56" preserveAspectRatio="none"><path d="M0 28c160-34 320-34 480 0s320 34 480 0 320-34 480 0v28H0z" fill="#007C83"/><path d="M0 40c200-26 400-26 600 0s440 26 840-6v22H0z" fill="#073B4C"/></svg></div>'''
PROV={"checklist":("Checklist preventivo","Recomendações orientativas sem nota de risco e sem armazenar respostas.","I05"),
"faq":("Perguntas frequentes","Respostas curtas em linguagem simples.","I06"),
"guia":("Guia offline (PDF)","Guia datado e versionado para download e consulta offline.","I07"),
}
def prov(slug):
    t,d,inc=PROV[slug]
    b=f'''<div class="wrap page"><h1>{t}</h1><div class="prov" role="note"><p><strong>Página provisória.</strong> Este destino será implementado no incremento {inc}. Ainda não há conteúdo final, dados ou funcionalidade aqui.</p></div><p>{d}</p>
<p style="margin-top:24px">Se precisa de ajuda agora, use a <a href="contatos.html">Central Emergencial</a>. <a href="../index.html">Voltar ao início</a></p></div>'''
    return shell(slug,f"{t} (provisória) — Além do Clima",d,b,"../")
def contatos():
    r="../"; C=D["central"]
    def fs(ids): return "".join(f'<a class="fref" href="fontes.html#{i}" aria-label="Fonte {i}">{i}</a>' for i in ids or [])
    def li(it): return f'<li>{E_(it["t"])}{fs(it.get("f"))}</li>'
    SV={x["n"]:x for x in C["servicos"]}
    def tel(n,cls="cc-tel"): return f'<a class="{cls}" href="tel:{n}" aria-label="Ligar para {SV[n]["nome"]}, {n}">{ic(r,"i-phone")}<b>{n}</b><span><strong>{SV[n]["nome"]}</strong>{SV[n]["para"]}</span></a>'
    tels="".join(tel(x["n"]) for x in C["servicos"])
    cards="".join(f'<li><a class="cs-card" href="#{x["id"]}" data-sit="{x["id"]}">{ic(r,x["icone"])}<span>{E_(x["titulo"])}</span></a></li>' for x in C["situacoes"])
    def painel(x):
        lig="".join(tel(n,"cc-tel cc-tel--sm") for n in x["ligar"])
        return f'''<section class="cs" id="{x["id"]}" data-painel="{x["id"]}" data-titulo="{E_(x["titulo"])}" aria-labelledby="{x["id"]}-t"><h3 id="{x["id"]}-t">{ic(r,x["icone"])}{E_(x["titulo"])}</h3>
<div class="cs__primeira"><h4>{ic(r,"i-alert")}Primeira ação</h4><p>{E_(x["primeira"])}</p></div>
<div class="cs__bloco cs__bloco--faz"><h4>{ic(r,"i-check")}O que fazer</h4><ul>{"".join(li(i) for i in x["fazer"])}</ul></div>
<div class="cs__bloco cs__bloco--ev"><h4>{ic(r,"i-ban")}O que evitar</h4><ul>{"".join(li(i) for i in x["evitar"])}</ul></div>
<div class="cs__serv"><h4>{ic(r,"i-phone")}Quem chamar</h4><p>{E_(x["servico"])}</p><div class="cs__ligar">{lig}</div></div></section>'''
    paineis="".join(painel(x) for x in C["situacoes"])
    b=f'''<div class="central"><div class="wrap">
<header class="cc-head"><div class="cc-head__ic">{ic(r,"i-siren")}</div><div><p class="eyebrow">Central Emergencial</p><h1>Precisa de ajuda agora?</h1><p>Ligue para o serviço certo ou escolha a situação para ver orientações rápidas.</p></div></header>
<div class="cc-tels">{tels}</div>
<p class="cc-nota">Risco imediato? Ligue agora. A chamada é feita pelo seu telefone: este site não liga nem atende emergências.</p>
<section class="cc-sit" aria-labelledby="cc-t"><h2 class="h-line" id="cc-t">O que está acontecendo?</h2>
<ul class="cs-cards" data-cards>{cards}</ul><div class="cs-paineis" data-paineis>{paineis}</div></section>
<aside class="cc-imp" aria-label="Importante">{ic(r,"i-info")}<p><strong>Importante.</strong> Estas são orientações gerais, não alertas em tempo real. Para avisos atuais, consulte o <a href="https://avisos.inmet.gov.br" rel="noopener">INMET</a> e a Defesa Civil do seu município.</p></aside>
<details class="cc-fontes"><summary>Fontes e verificação</summary><p>{E_(C["estado"])}</p><ul><li>Ministério da Saúde (gov.br): <a href="https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/e/enchentes/publicacoes/orientacoes-a-populacao-em-situacao-de-enchentes.pdf" rel="noopener">Orientações à população em situação de enchentes</a>: 192 SAMU, 193 Bombeiros, 199 Defesa Civil.</li>
<li>Ministério das Cidades (gov.br): <a href="https://www.gov.br/cidades/pt-br/assuntos/publicacoes/arquivos/arquivos/CARTILHAPREVENCAORISCOSMCID.pdf" rel="noopener">Cartilha de prevenção de riscos</a>: 199 Defesa Civil, 193 Bombeiros.</li>
<li>Códigos S03, S07, S08, S09 e S10 em <a href="fontes.html">Fontes e referências</a>, com datas e estado de revisão.</li></ul><p>Consulta dos números em 06/12/2026. Os links externos não foram abertos em teste de navegador; a revisão final de contatos é pendência da equipe.</p></details>
</div></div>'''
    return shell("contatos","Central Emergencial — Além do Clima","Contatos de emergência (Defesa Civil 199, Bombeiros 193, SAMU 192) e orientações rápidas por situação de risco.",b,r,"central","central")
E_=html.escape
D=json.loads((P/"data/conteudo.json").read_text(encoding="utf-8"))
FT={f["id"]:f for f in json.loads((P/"data/fontes.json").read_text(encoding="utf-8"))["fontes"]}
def br(d): a,m,dd=d.split("-"); return f"{dd}/{m}/{a}"
EST={"revisado":("badge--rev","Fonte aberta e conferida"),"verificar":("badge--ver","Fonte a reconfirmar")}
def est(e): c,t=EST[e]; return f'<span class="badge {c}">{t}</span>'
def fl(ids,r="../"): return ", ".join(f'<a href="{r}pages/fontes.html#{i}" rel="noopener">{i}</a>'.replace(f'{r}pages/','') for i in ids)
def aprenda():
    r="../"; A=D
    tabs="".join(f'<button class="tab" role="tab" id="tab-{f["id"]}" aria-controls="p-{f["id"]}" aria-selected="{"true" if i==0 else "false"}" type="button">{f["titulo"]}</button>' for i,f in enumerate(A["fases"]))
    pans="".join(f'''<div class="panel" role="tabpanel" id="p-{f["id"]}" aria-labelledby="tab-{f["id"]}"{"" if i==0 else " hidden"}><figure><img src="{r}{f["imagem"]}" alt="{E_(f["alt"])}" width="640" height="320" loading="lazy"><span class="chip">Ilustração conceitual</span></figure><div><h3>{f["titulo"]}</h3><p>{E_(f["resumo"])}</p><p>{E_(f["criterio"])}</p><p class="alerta"><strong>Ressalva:</strong> {E_(f["ressalva"])}</p><p class="fonte" style="font-size:.85rem;margin-top:12px">Fontes: {fl(f["fontes"])}</p></div></div>''' for i,f in enumerate(A["fases"]))
    bol="".join(f'''<article class="boletim" data-valido-ate="{b["validoAte"]}"><div class="meta"><strong>{b["orgao"]}</strong><span>Publicado em {br(b["data"])}</span><span class="badge badge--ver estado-validade">Confira a validade</span></div><h3>{b["titulo"]}</h3><p><strong>Status:</strong> {E_(b["status"])}</p><ul>{"".join(f"<li>{E_(p)}</li>" for p in b["pontos"])}</ul><p class="vencido-aviso" hidden role="status">Este boletim passou da validade (próxima edição prevista para {br(b["validoAte"])}). Não o use como situação atual: consulte a fonte oficial.</p><p style="font-size:.9rem">Válido até a próxima edição, prevista para {br(b["validoAte"])}. Fonte: {fl([b["fonte"]])}. Probabilidades de modelo, não certezas nem previsão para um local.</p></article>''' for b in A["boletins"])
    tl="".join(f'<li><span class="ano">{t["ano"]}</span><h3>{E_(t["titulo"])}</h3><p>{E_(t["texto"])}</p><p class="fonte">Fonte: {fl([t["fonte"]])} {est(t["estado"])}</p></li>' for t in A["timeline"])
    S=A["saude"]
    bars="".join(f'<li><b>{b["regiao"]}</b><div class="trk"><div class="fill" style="width:{max(b["valor"],0)}%"></div><span class="val{" out" if b["valor"]==0 else ""}">{b["rotulo"]}</span></div></li>' for b in S["barras"])
    cui="".join(f'<li>{ic(r,"i-shield")}<span>{E_(c)}</span></li>' for c in S["cuidados"])
    ins="".join(f'<article><h3>{i["nome"]}</h3><p>{E_(i["papel"])}</p><a href="{i["url"]}" rel="noopener">Abrir fonte oficial <span class="sr-only">de {i["nome"]} (site externo)</span></a></article>' for i in A["instituicoes"])
    b=f'''<div class="edu">
<div class="edu-hero"><img src="{r}assets/images/aprenda-hero.svg" alt="" width="1400" height="520"><div class="edu-hero__t"><h1>O clima está conectado</h1><p>Entenda o El Niño e descubra como o oceano influencia o clima.</p></div></div>
<div class="wrap"><ul class="toc" aria-label="Nesta página"><li><a href="#fenomeno">Entenda o fenômeno</a></li><li><a href="#situacao">Situação atual</a></li><li><a href="#historia">História</a></li><li><a href="#saude">Saúde e clima</a></li><li><a href="#ciencia">Ciência e instituições</a></li><li><a href="#impactos">Impactos no Brasil</a></li></ul></div>
<section class="sec" id="fenomeno" aria-labelledby="h-fen"><div class="wrap"><h2 id="h-fen">Entenda o fenômeno</h2><p class="lead">El Niño, neutralidade e La Niña são fases naturais do ENOS (El Niño–Oscilação Sul): mudam a temperatura das águas do Pacífico equatorial e a circulação da atmosfera, e podem influenciar o clima em várias regiões, inclusive no Brasil.</p>
<div data-tabs><div class="tabs" role="tablist" aria-label="Fases do ENOS">{tabs}</div>{pans}</div>
<ul class="legend" aria-label="Legenda dos diagramas"><li><span style="background:#ff7a2e"></span>Água quente</li><li><span style="background:#7fd0e8"></span>Água fria subindo</li><li><span style="background:#fff;border:1px solid #073B4C"></span>Linha tracejada: limite entre água quente e fria (termoclina)</li><li>Seta: vento para oeste</li></ul>
<p style="font-size:.9rem;margin-top:12px">Os diagramas são esquemas simplificados e não representam dados reais nem medidas.</p></div></section>
<section class="sec sec--alt" id="situacao" aria-labelledby="h-sit"><div class="wrap"><h2 id="h-sit">Situação atual e previsões oficiais</h2><p class="lead">Os boletins abaixo têm data e validade. Eles mostram probabilidades de modelos e podem mudar a cada atualização; não são previsão para sua cidade nem um alerta de evento extremo.</p><div class="grid2">{bol}</div><p style="margin-top:16px;font-size:.9rem">Em caso de aviso, alerta ou emergência no seu local, siga a Defesa Civil e os órgãos oficiais: <a href="contatos.html">Central Emergencial</a>.</p></div></section>
<section class="sec" id="historia" aria-labelledby="h-his"><div class="wrap"><h2 id="h-his">História do fenômeno</h2><p class="lead">Do nome dado por pescadores ao monitoramento por satélites. Itens marcados como “Fonte a reconfirmar” ainda aguardam checagem na fonte original.</p><ol class="tl">{tl}</ol></div></section>
<section class="sec sec--azul" id="saude" aria-labelledby="h-sau"><div class="wrap"><h2 id="h-sau">Saúde e clima</h2><p class="lead">{E_(S["aviso"])}</p><div class="grid2"><div><h3 style="font-size:1.3rem">Dengue no Brasil em 2026/2027: o que o modelo estima</h3><ul class="bars" aria-label="Estimativa de aumento de casos de dengue por região">{bars}</ul><p style="font-size:.9rem">{E_(S["barrasLegenda"])} Fonte: {fl([S["fonte"]])}.</p></div><div><h3 style="font-size:1.3rem;margin-bottom:12px">Cuidados gerais</h3><ul class="cuidados">{cui}</ul><p style="font-size:.9rem;margin-top:12px">Calor extremo, seca e outros riscos à saúde serão detalhados quando houver fontes oficiais verificadas. Não use esta página para decidir tratamento: procure um serviço de saúde.</p></div></div></div></section>
<section class="sec" id="ciencia" aria-labelledby="h-cie"><div class="wrap"><h2 id="h-cie">Ciência, monitoramento e instituições</h2><p class="lead">O ENOS é acompanhado por satélites, boias, estações e modelos. Estas instituições publicam informações oficiais.</p><div class="inst">{ins}</div></div></section>
<section class="sec sec--alt" id="impactos" aria-labelledby="h-imp"><div class="wrap"><div class="cta-mapa"><h2 id="h-imp" style="margin:0">Impactos no Brasil</h2><p>No mapa educativo, escolha uma das cinco regiões (ou Santa Catarina em destaque) e veja impactos possíveis e cuidados, com fontes. Os efeitos do El Niño variam por região, estação e intensidade.</p><a class="btn btn--white" style="justify-self:start" href="mapa.html">Abrir o mapa{ic(r,"i-arrow")}</a></div>
<p style="margin-top:24px"><a class="btn btn--out" href="fontes.html">Fontes e referências{ic(r,"i-arrow")}</a></p></div></section></div>'''
    return shell("aprenda","Aprenda — O clima está conectado | Além do Clima","Entenda El Niño, neutralidade e La Niña, a situação atual com fonte e data, a história e a relação com a saúde.",b,r,"educacao","educacao")
def mapa():
    r="../"; M=json.loads((P/"data/regioes.json").read_text(encoding="utf-8")); regs=M["regioes"]
    svg=(P/"assets/maps/brasil-regioes.svg").read_text(encoding="utf-8")
    NOMES={x["id"]:x["nome"] for x in regs}
    # SVG: regiões e SC focáveis; rótulos de texto ficam fora da árvore de acessibilidade
    for x in regs:
        sid="svg-sc" if x["id"]=="sc" else f"svg-{x['id']}"
        nome="Santa Catarina, no Sul" if x["id"]=="sc" else f"Região {x['nome']}"
        svg=svg.replace(f'id="{sid}"',f'id="{sid}" tabindex="0" role="button" aria-pressed="false" aria-label="{nome}" data-regiao="{x["id"]}"',1)
    botoes="".join(f'<li><a class="rbtn{" rbtn--sc" if x["id"]=="sc" else ""}" href="#{x["id"]}" data-regiao="{x["id"]}">{E_(x["nome"])}{" (detalhe)" if x["id"]=="sc" else ""}</a></li>' for x in regs)
    def ilist(items):
        return "".join(f'<li>{ic(r,i["icone"])}<div><strong>{E_(i["titulo"])}</strong><span>{E_(i["texto"])}</span><small>Fonte: {fl(i["fontes"])}</small></div></li>' for i in items)
    def pior(ids): return "verificar" if any(FT[i]["estado"]=="verificar" for i in ids) else "revisado"
    paineis=""
    for x in regs:
        ids=sorted({f for k in ("impactos","cuidados") for it in x[k] for f in it["fontes"]})
        lk="".join(f'<li><a href="{l["url"]}" rel="noopener">{E_(l["rotulo"])} <span class="sr-only">(site externo)</span></a></li>' for l in x["links"])
        sc=f'<a class="chip-sc" href="#sc" data-regiao="sc">Ver Santa Catarina em detalhe{ic(r,"i-arrow")}</a>' if x["id"]=="sul" else ""
        sul='<p class="sub">Santa Catarina faz parte da Região Sul.</p>' if x["id"]=="sc" else ""
        paineis+=f'''<section class="rpainel{" rpainel--sc" if x["id"]=="sc" else ""}" id="{x["id"]}" aria-labelledby="h-{x["id"]}" tabindex="-1" data-regiao="{x["id"]}"><header><h2 id="h-{x["id"]}">{"Santa Catarina" if x["id"]=="sc" else "Região "+E_(x["nome"])}</h2>{sul}<p>{E_(x["resumo"])}</p>{sc}</header>
<div class="rcard rcard--imp"><h3>{ic(r,"i-compass")}Possíveis impactos</h3><ul class="ritens">{ilist(x["impactos"])}</ul></div>
<div class="rcard rcard--cui"><h3>{ic(r,"i-shield")}Cuidados preventivos</h3><ul class="ritens">{ilist(x["cuidados"])}</ul></div>
<p class="rnota">Isto é tendência e orientação geral, não previsão para o seu local. Para o tempo dos próximos dias e meses, use as fontes oficiais abaixo.</p>
<ul class="rlinks">{lk}</ul>
<p class="rmeta">Fontes: {fl(ids)} · Revisão: {br(M["revisao"])} · {est(pior(ids))} <span class="badge badge--ver estado-validade">Confira a validade</span></p></section>'''
    tab="".join(f'<tr><th scope="row">{E_(x["nome"])}</th><td>{E_(x["tendencia"])}</td><td>{fl(sorted({f for it in x["impactos"] for f in it["fontes"]}))}</td></tr>' for x in regs)
    avisos="".join(f"<li>{E_(a)}</li>" for a in M["aviso"])
    po="".join(f'<li><a href="{l["url"]}" rel="noopener">{E_(l["rotulo"])} <span class="sr-only">(site externo)</span></a></li>' for l in M["previsaoOficial"])
    b=f'''<div class="mapa-pg" data-valido-ate="{M["validoAte"]}">
<div class="mapa-hero"><div class="wrap"><h1>Mapa Interativo do Brasil</h1><p>Escolha uma região e veja o que pode acontecer e como se preparar.</p></div></div>
<div class="wrap">
<div class="mapa-aviso" role="note"><h2>Antes de usar</h2><ul>{avisos}</ul><p>Previsão oficial: <span class="sep"></span></p><ul class="rlinks rlinks--inl">{po}</ul></div>
<p class="vencido-aviso" hidden role="status">O boletim INMET usado como base (13/11/2026) deve ter sido substituído: confira as fontes oficiais antes de usar as tendências desta página.</p>
<div class="mapa-grid">
<div class="mapa-col">
<figure class="mapa-fig" aria-label="Mapa esquemático do Brasil. Use a lista de regiões abaixo ou os botões no mapa."><div class="mapa-svg">{svg}</div><figcaption>Mapa esquemático das cinco regiões. Contornos aproximados, só para escolher a região; não servem para medir áreas ou localizar divisas.</figcaption></figure>
<nav aria-label="Regiões do Brasil"><h2 class="rlist-t">Escolha pela lista</h2><ul class="rlist">{botoes}</ul></nav>
</div>
<div class="mapa-painel" id="painel" aria-live="polite">
<div class="rvazio" id="rvazio"><h2>Escolha uma região</h2><p>Toque no mapa ou em um botão da lista para ver os possíveis impactos e os cuidados preventivos daquela região.</p></div>
{paineis}
</div></div>
<p id="mapa-status" class="sr-only" role="status"></p>
<details class="mapa-tab"><summary>Ver o resumo das regiões em tabela</summary><div class="tab-scroll"><table><caption>Tendências do El Niño por região (resumo em texto)</caption><thead><tr><th scope="col">Região</th><th scope="col">Tendência</th><th scope="col">Fontes</th></tr></thead><tbody>{tab}</tbody></table></div></details>
<p class="mapa-fim">Em caso de risco agora, use a <a href="contatos.html">Central Emergencial</a>. Fontes completas: <a href="fontes.html">Fontes e referências</a> · <a href="aprenda.html">Voltar para Aprenda</a></p>
</div></div>'''
    b=b.replace('Previsão oficial: <span class="sep"></span>','Para a previsão oficial, consulte:')
    return shell("mapa","Mapa interativo — Além do Clima","Mapa educativo das cinco regiões do Brasil, com impactos possíveis, cuidados preventivos, fontes e destaque para Santa Catarina.",b,r,"mapa","educacao,mapa")

def fontes():
    r="../"; F=json.loads((P/"data/fontes.json").read_text(encoding="utf-8"))
    li="".join(f'''<li class="fonte-card" id="{f["id"]}"><strong>{f["id"]}</strong> {est(f["estado"])}<h2>{E_(f["titulo"])}</h2><p>{E_(f["instituicao"])}</p><dl><dt>Publicação</dt><dd>{br(f["publicacao"]) if f["publicacao"] else "não informada"}</dd><dt>Consulta</dt><dd>{br(f["consulta"])}</dd><dt>Revisão</dt><dd>{br(f["revisao"])}</dd><dt>Validade</dt><dd>{br(f["validade"]) if f["validade"] else "sem prazo definido"}</dd></dl><p style="margin-top:8px;font-size:.92rem">{E_(f["nota"])}</p><p style="margin-top:8px"><a href="{f["url"]}" rel="noopener">Abrir fonte (site externo)</a></p></li>''' for f in F["fontes"])
    b=f'''<div class="wrap page"><h1>Fontes e referências</h1><p>Todo conteúdo do site cita as fontes abaixo, com datas de publicação, consulta e revisão. O texto do site é reescrito em linguagem simples; ele não substitui a fonte original.</p>
<div class="prov" role="note"><p><strong>Estados editoriais:</strong> “Fonte aberta e conferida” indica que o documento foi lido; “Fonte a reconfirmar” indica verificação parcial. Nenhum conteúdo passou por revisão humana da equipe. Sem prazo de validade definido não significa permanentemente atual.</p></div>
<ul class="fontes-lista">{li}</ul><p><a href="aprenda.html">Voltar para Aprenda</a> · <a href="../index.html">Início</a></p></div>'''
    return shell("fontes","Fontes e referências — Além do Clima","Fontes consultadas, datas e estado de revisão.",b,r,"educacao")

def agir():
    r="../"; A=D["agir"]
    def fs(ids):
        return "".join(f'<a class="fref" href="fontes.html#{i}" aria-label="Fonte {i}">{i}</a>' for i in ids or [])
    def li(it): return f'<li>{E_(it["t"])}{fs(it.get("f"))}</li>'
    m=A["mochila"]; its=m["itens"]
    def pill(it): return f'<li><a class="bag-item" href="#lista-{it["id"]}" data-item="{it["id"]}">{ic(r,it["icone"])}<span>{E_(it["nome"])}</span><svg class="icon bag-ok" aria-hidden="true" focusable="false"><use href="{r}assets/icons/sprite.svg#i-check"/></svg></a></li>'
    esq="".join(pill(i) for i in its if i["lado"]=="e"); dir_="".join(pill(i) for i in its if i["lado"]=="d")
    def chk(it,ess):
        d=f' <small>{E_(it["dica"])}</small>' if it.get("dica") else ""
        return f'<li id="lista-{it["id"]}"><label><input type="checkbox" data-item="{it["id"]}"><span><b>{E_(it["nome"])}</b>{d}{fs(it.get("fontes"))}</span></label></li>'
    lista=(f'<div class="bag-col"><h4>Itens essenciais</h4><ul class="checks">{"".join(chk(i,1) for i in its)}</ul></div>'
           f'<div class="bag-col"><h4>Para completar</h4><ul class="checks">{"".join(chk(i,0) for i in m["extras"])}</ul></div>')
    detalhes="".join(f'<div class="bag-tip" id="dica-{i["id"]}" data-dica="{i["id"]}" hidden><h3>{ic(r,i["icone"])}{E_(i["nome"])}</h3><p>{E_(i["dica"])}{fs(i.get("fontes"))}</p></div>' for i in its)
    cores={"antes":"ok","durante":"alerta","depois":"info"}
    gc="".join(f'<article class="when when--{cores[g["id"]]}" aria-labelledby="g-{g["id"]}"><div class="when__ic">{ic(r,g["icone"])}</div><div><h3 id="g-{g["id"]}">{g["titulo"]}</h3><ul>{"".join(li(i) for i in g["itens"])}</ul></div></article>' for g in A["geral"])
    sc=A["alertaSC"]
    cards="".join(f'<li><a class="sit-card" href="#{s["id"]}" data-sit="{s["id"]}">{ic(r,s["icone"])}<span><b>{E_(s["titulo"])}</b>{E_(s["resumo"])}</span></a></li>' for s in A["situacoes"])
    def tel(n,o): return f'<a class="tel" href="tel:{n}" aria-label="Ligar para {o}, {n}">{ic(r,"i-phone")}<b>{n}</b><span>{o}</span></a>'
    ORG={"199":"Defesa Civil","193":"Bombeiros","192":"SAMU"}
    def painel(s):
        cs="".join(tel(n,ORG[n]) for n in s["contato"])
        blocos="".join(f'<section class="when when--{cores[k]}" aria-labelledby="{s["id"]}-{k}"><h4 id="{s["id"]}-{k}">{t}</h4><ul>{"".join(li(i) for i in s[k])}</ul></section>' for k,t in (("antes","Antes: prepare-se"),("durante","Durante: o que fazer"),("depois","Depois: cuidados")))
        return f'''<section class="sit" id="{s["id"]}" data-painel="{s["id"]}" aria-labelledby="{s["id"]}-t" tabindex="-1"><div class="sit__top"><h3 id="{s["id"]}-t">{ic(r,s["icone"])}{E_(s["titulo"])}</h3><button type="button" class="sit__x" data-fechar>{ic(r,"i-close-sm")}<span>Fechar</span></button></div>
<div class="agora" role="note"><div><strong>Se está acontecendo agora</strong><p>{E_(s["agora"])}</p></div><div class="agora__tel">{cs}</div></div>
<div class="sit__cols">{blocos}</div></section>'''
    paineis="".join(painel(s) for s in A["situacoes"])
    b=f'''<div class="agir">
<section class="ag-hero"><div class="wrap"><p class="eyebrow">Orientação e prevenção</p><h1>Saiba como agir</h1><p class="ag-hero__lead">Orientações simples para se preparar e reduzir riscos em situações de chuva forte, alagamento, temporais e outros impactos.</p>
<p class="ag-hero__sos">{ic(r,"i-alert")}<span>Está em perigo agora? Ligue <a href="tel:199">199</a>, <a href="tel:193">193</a> ou <a href="tel:192">192</a> ou vá direto à <a href="contatos.html">Central Emergencial</a>.</span></p></div></section>
<div class="wrap">
<section class="bag" aria-labelledby="bag-t">
<div class="bag__intro">{ic(r,"i-bag")}<div><h2 id="bag-t">Mochila de emergência</h2><p>Deixe pronta e em local de fácil acesso.</p><a class="btn btn--out" href="#lista-completa" data-abrir-lista>Veja a lista completa{ic(r,"i-arrow")}</a></div></div>
<ul class="bag__side bag__side--e" aria-label="Itens da mochila, parte 1">{esq}</ul>
<figure class="bag__fig"><img src="{r}assets/images/mochila.svg" alt="Mochila de emergência laranja com um escudo e uma cruz branca" width="320" height="340"></figure>
<ul class="bag__side bag__side--d" aria-label="Itens da mochila, parte 2">{dir_}</ul>
<div class="bag__panel" data-bag-panel hidden><div class="bag__tips" aria-live="polite"><p class="bag__hint">Toque em um item para ver a dica.</p>{detalhes}</div>
<div class="bag__actions"><button type="button" class="btn btn--prim" data-marcar aria-pressed="false" hidden>Marcar como separado</button></div></div>
<div class="bag__prog" data-prog hidden><label for="prog-bar" data-prog-txt>0 de {len(its)+len(m["extras"])} itens separados</label><progress id="prog-bar" max="{len(its)+len(m["extras"])}" value="0"></progress><button type="button" class="link-btn" data-limpar>{ic(r,"i-reset")}Limpar marcações</button></div>
<details class="bag__lista" id="lista-completa" open><summary>Lista completa da mochila</summary><div class="bag__cols">{lista}</div><p class="note">{E_(m["aviso"])} As marcações ficam só nesta página e somem ao sair dela: nada é salvo ou enviado.</p></details>
</section>
<section class="geral" aria-labelledby="geral-t"><h2 class="h-line" id="geral-t">Antes, durante e depois</h2><div class="geral__grid">{gc}</div>
<p class="alertasc">{ic(r,"i-phone")}<span>{E_(sc["t"])}{fs(sc["f"])}</span></p></section>
<section class="sits" aria-labelledby="sit-t"><h2 class="h-line" id="sit-t">Situações comuns</h2><p class="sits__lead">Escolha uma situação para ver o que fazer antes, durante e depois.</p>
<ul class="sit-cards" data-cards>{cards}</ul><div class="sit-paineis" data-paineis>{paineis}</div></section>
<p class="ag-fontes">Fontes: S07 (Defesa Civil de SC), S08 e S09 (Ministério da Saúde: calor e seca), S10 (Ministério da Saúde: enchentes), S03. <a href="fontes.html">Ver fontes e datas</a>. {E_(A["estado"])}</p>
</div>
<aside class="emerg-bar" aria-label="Telefones de emergência"><div class="wrap emerg-bar__in">{ic(r,"i-alert")}<p>Em caso de emergência, siga a Defesa Civil e os órgãos oficiais do seu município.</p><div class="emerg-bar__tel">{tel("199","Defesa Civil")}{tel("193","Bombeiros")}{tel("192","SAMU")}</div></div></aside>
</div>'''
    return shell("agir","Saiba como agir — Além do Clima","Mochila de emergência e orientações de antes, durante e depois para alagamentos, deslizamentos, temporais, ventos, calor e seca.",b,r,"agir","agir")

def quiz():
    """Quiz de Prevenção: casca estática + banco de perguntas embutido (sem fetch, sem API externa). A lógica fica em js/quiz.js."""
    r="../"; Q=D["quiz"]
    usadas=sorted({f for q in Q["perguntas"] for f in q["fontes"]})
    dados={"porPartida":Q["porPartida"],"perguntas":Q["perguntas"],
           "fontes":{i:{"n":FT[i]["instituicao"],"e":FT[i]["estado"]} for i in usadas}}
    blob=json.dumps(dados,ensure_ascii=False,separators=(",",":")).replace("</","<\\/")
    b=f'''<div class="quiz"><div class="wrap">
<header class="qz-head"><p class="qz-eyebrow">Quiz</p><h1>Quiz de <span class="qz-u">Prevenção</span></h1><p class="qz-sub">Teste seus conhecimentos e aprenda a se proteger.</p></header>
<div class="qz-app" id="qz-app" data-quiz></div>
<noscript><div class="qz-nojs"><p><strong>O quiz precisa de JavaScript para funcionar.</strong> As orientações estão disponíveis sem ele:</p><ul><li><a href="agir.html">Saiba como agir</a>: mochila de emergência e cuidados por tipo de evento.</li><li><a href="contatos.html">Central Emergencial</a>: telefones 199 (Defesa Civil), 193 (Bombeiros) e 192 (SAMU).</li></ul></div></noscript>
<p class="qz-nota">Quiz educativo. Não é alerta, previsão do tempo nem avaliação do seu risco. Nada é salvo: sem cadastro, sem login e sem envio de dados. Conteúdo ainda sem revisão humana final; perguntas sem código de fonte são orientações gerais de autoproteção, ainda não validadas pela Defesa Civil.</p>
</div></div>
<script type="application/json" id="quiz-dados">{blob}</script>'''
    return shell("quiz","Quiz de Prevenção — Além do Clima","Quiz com 10 perguntas sorteadas sobre El Niño, La Niña, prevenção e situações de risco, com explicações curtas e fontes.",b,r,"quiz","quiz")

(P/"index.html").write_text(shell("index","Além do Clima — Entenda o clima. Prepare-se para os impactos.","Informação confiável e orientações práticas sobre El Niño para você e sua comunidade.",home(),""),encoding="utf-8")
for s in PROV: (P/"pages"/f"{s}.html").write_text(prov(s),encoding="utf-8")
(P/"pages"/"agir.html").write_text(agir(),encoding="utf-8")
(P/"pages"/"contatos.html").write_text(contatos(),encoding="utf-8")
(P/"pages"/"quiz.html").write_text(quiz(),encoding="utf-8")
(P/"pages"/"aprenda.html").write_text(aprenda(),encoding="utf-8")
(P/"pages"/"fontes.html").write_text(fontes(),encoding="utf-8")
(P/"pages"/"mapa.html").write_text(mapa(),encoding="utf-8")
print("ok")
