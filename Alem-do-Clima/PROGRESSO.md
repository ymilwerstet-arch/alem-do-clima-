# Estado atual — v018 (Quiz de Prevenção)
Base funcional E09-I03-v014, 07/12/2026. Reorganização v015 em 10/12/2026; v016 implementou Saiba como agir (05); v017 implementou a Central Emergencial (07); v018 implementou só o Quiz (08). Redesign das demais páginas ainda não feito. Autoria corrigida para Yasmin e Yago no template e 10 HTML. Não há confirmação de publicação/produção nesta entrega.

## Implementado na base
- I01: home, navegação, menu móvel, duas jornadas, atalhos e central inicial com 199/193/192.
- I02: Aprenda, abas ENOS, diagramas, boletins, histórico, saúde, instituições; Fontes; JSON de conteúdo/fontes.
- I03: mapa esquemático, cinco regiões + SC, painéis, lista alternativa, hash, teclado/toque, fontes e tabela textual. SVG aproximado; não é malha oficial.
- v014: pesquisa aprofundada S11–S22 e correções editoriais documentadas, NÃO aplicadas ao código.
- v016 Saiba como agir (`agir.html`, `css/agir.css`, `js/agir.js`, função `agir()` no gerador, chave `agir` em `conteudo.json`, `assets/images/mochila.svg`, novos ícones no sprite): mochila visual com 12 itens clicáveis (dica por item, marcar como separado, progresso e lista completa de 20 itens, só em memória); Antes/Durante/Depois gerais; alerta SMS de SC (S07); seis situações (alagamentos, deslizamentos, temporais, ventos, calor, seca) com painel “se está acontecendo agora” + telefones, antes/durante/depois e fontes; barra com 199/193/192. Sem JS tudo fica visível; links diretos `#alagamento` etc.
- v017 Central Emergencial (`contatos.html`, `css/central.css`, `js/central.js`, função `contatos()` no gerador, chave `central` em `conteudo.json`, ícones novos no sprite): botões tel: 199 Defesa Civil, 193 Bombeiros e 192 SAMU em destaque; seis situações (alagamentos, ventos, deslizamentos, calor, falta de água, tempestades com raios) abrem janela (`<dialog>`: janela centralizada no desktop, tela cheia no celular, Esc/Fechar/clique no fundo, foco devolvido, hash `#raios` etc.) com primeira ação, o que fazer, o que evitar e quem chamar (botões de ligação fixos no rodapé da janela). Aviso de que não são alertas em tempo real. Sem JS os seis painéis ficam visíveis. 190 não incluído (não verificado; a imagem de referência mostrava 190 no lugar do SAMU).
- v018 Quiz (`quiz.html`, `css/quiz.css`, `js/quiz.js`, função `quiz()` no gerador, chave `quiz` em `conteudo.json`, `assets/images/quiz/` com 20 SVGs autorais gerados por `ferramentas/gerar-quiz-imagens.py`, 7 ícones novos no sprite): banco de 20 perguntas (El Niño, La Niña, impactos, prevenção, mochila, situações de risco), 10 sorteadas por partida sem repetição, alternativas embaralhadas, uma pergunta por tela, barra de progresso, confirmar → feedback com explicação curta e fonte (S01–S10 ou aviso de orientação geral), Voltar, Reiniciar (confirma se há respostas), resultado com nota, resumo por tema, revisão das 10 respostas e Jogar novamente. Dados embutidos na página (sem fetch/API/armazenamento). Sem JS aparece aviso com links para Agir e Central. Alternativa correta é sempre a primeira no JSON (`correta:0`).
- Provisórias: checklist.html, faq.html, guia.html. Central ainda sem diretório por abrangência (contatos estaduais/municipais verificados). Fontes existe, mas precisa revisão e redesign.

## Ordem sugerida (uma tarefa por vez)
1. Redesign home e componentes compartilhados — referência 01; manter todas as rotas.
2. Redesign Aprenda — 02; validar diagramas e manter módulos.
3. Mapa — 03 e 04; malha IBGE, detalhe regional, aplicar pesquisa revisada e preservar SC/lista/teclado.
4. ~~Saiba como agir — 05~~ (feito em v016; falta validação editorial).
5. ~~Central Emergencial — 07~~ (feito em v017; falta validação editorial e diretório completo).
6. Fontes — 06; atualizar fontes, datas, estados e layout.
7. ~~Quiz — 08~~ (feito em v018; falta validação editorial); FAQ.
8. Checklist personalizado; guia PDF; diretório completo; revisão integrada e publicação autorizada.
Para demonstração de 11/12, priorizar fluxos visíveis e declarar o que está incompleto; não prometer conclusão integral no prazo.

## Pendências de conteúdo que bloqueiam publicação
- S01/S02 validade registrada até 10/12/2026: reconfirmar boletins e datas; não apresentar status atual sem verificação. S09/S10 e S19–S22 precisam reconfirmação integral; localizar S18 em fonte oficial; confirmar páginas Defesa Civil SC/RS/PR e SMS 40199.
- Aplicar conteúdo e correções S11–S22 da pesquisa separada a regioes.json/fontes.json após revisão; dengue Sudeste é estimativa de cenário (pode chegar ao dobro), não previsão local; conferir datas de S03. Revisar saúde, fumaça, água, infraestrutura, climatologia e contatos com fontes oficiais.
- Obter malha IBGE e créditos; verificar recursos visuais/licenças e revisão humana. Testar PDF, acessibilidade, links externos e celulares reais. Não usar dados das imagens como fatos.

## Pendências da página Saiba como agir
- Validar com a Defesa Civil a lista da mochila (inclui itens gerais sem fonte) e os textos sem código de fonte (rotas de saída, fios caídos, 192 no calor, dicas de calor/seca fora de S08/S09). S09 e S10 seguem “a reconfirmar”: abrir fonte inteira antes de publicar. Eletricidade: só “desligue aparelhos da tomada, se for seguro” (S07); não orientar quadro geral sem fonte.
- Fazer o redesign global (cabeçalho, logo, paleta de DESIGN.md) depois; a página usa os tokens atuais. Sem foto/paisagem no topo: falta imagem licenciada. Mochila é SVG autoral.

## Pendências da Central Emergencial
- Validar com a Defesa Civil/Bombeiros/SAMU os textos sem código de fonte (primeira ação, 192 no calor e na falta de água, evitar tocar em fios, locais com água em tempestade). Reconfirmar S09/S10. Verificar se 190 deve entrar e como (não substitui SAMU). Diretório por abrangência e links oficiais ainda não feitos. Telefones não foram acionados em teste.

## Pendências do Quiz
- Revisão humana do banco; validar com a Defesa Civil as 9 perguntas sem fonte (mochila, fios caídos, carro fechado etc.) e reconfirmar S09/S10/S01/S04 (aparecem como "a reconfirmar" no feedback). SMS 40199 (SC) depende da confirmação de S07. Ilustrações são autorais, não fotos: trocar por fotos licenciadas se a equipe quiser. Sem leitor de tela nem celular real testados.

## Testes
v018 (Chromium/Playwright, 86 verificações, 0 falhas): banco (20, 4 alternativas, fontes e imagens existentes), 15 partidas (10 únicas, conjuntos/ordem/alternativas variam), acerto/erro/aviso sem seleção, travamento e foco, Voltar/Reiniciar, resultado e Jogar novamente, teclado (setas, Enter, Tab), 320–1440 px sem rolagem horizontal, alvos ≥44px, movimento reduzido, sem JS, sem armazenamento/cookies/requisições externas, sem erros de console; outras 9 páginas carregam sem erros e Central abre a janela. Demais páginas geradas idênticas à v017.
v017 (Chromium/Playwright, 38 verificações, 0 falhas): tel: dos três serviços, janela de cada situação (4 seções, Esc, foco devolvido), desktop centralizado ≤640px, celular em tela cheia, foco preso na janela, deep link, sem JS, sem armazenamento/cookies/requisições externas, sem erros de console, alvos ≥44px, sem rolagem horizontal 320–1440. Saiba como agir revalidada (36/36). Demais páginas idênticas à v016.
v016 (Chromium/Playwright, 36 verificações, 0 falhas): mochila (selecionar, marcar, lista, limpar, sincronização), situações (teclado, Esc, foco, hash, troca de painel), sem JS, movimento reduzido, sem armazenamento/cookies/requisições externas, sem erros de console, links locais, alvos ≥44px, sem rolagem horizontal em 320/375/768/1024/1440. Não testado: leitor de tela, celulares reais, ligações (não efetuadas). Demais páginas geradas idênticas à v015.

Histórico relata Chromium/Playwright para I01–I03, larguras 320–1440, links locais, seleção das regiões e validade simulada; não revalidado visualmente nesta entrega. Histórico completo arquivado. Testes da reorganização: ver RELATORIO-REORGANIZACAO.txt (fora do ZIP ativo).

## Próxima ação
Escolher a próxima tarefa (sugestão: redesign da home com 01-home.webp, ou FAQ). Preservar gerador e funcionalidades. Atualizar este arquivo de modo compacto após cada tarefa. Não ler backup nem pesquisa integral sem necessidade.
