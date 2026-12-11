# Além do Clima — guia único de projeto
Versão de reorganização v015 | 10/12/2026 | Instituto Elements — Yasmin e Yago.
Base: E09-I03-v014. Não é uma nova implementação. Os três Markdown da raiz substituem as instruções de planejamento anteriores.

## Finalidade e público
Portal de educação sobre El Niño/ENOS e prevenção de impactos no Brasil, com atenção a Santa Catarina. Público geral, inclusive pessoas sem conhecimento científico. Divulgação por QR Code em panfletos após validação do endereço público. Não é serviço oficial, previsão meteorológica, diagnóstico nem avaliação individual de risco.

## Escopo obrigatório
- Home: duas jornadas (Aprenda e Saiba como agir), atalhos para mapa, checklist, quiz, guia PDF e FAQ; fontes e boletim datado.
- Aprenda: El Niño, neutralidade e La Niña; comparador visual, mecanismo, histórico, situação atual, impactos no Brasil, saúde, ciência/monitoramento e fontes. Resumos curtos e detalhes expansíveis.
- Mapa: cinco regiões e detalhe de SC; seleção por mapa e lista, clique/toque/teclado, link direto por região; impactos possíveis, cuidados, o que evitar, fontes e datas. Malha geográfica oficial; sem geolocalização ou classificação de risco. Filtros La Niña/neutralidade somente se houver conteúdo regional verificado; mockup não autoriza inventar dados.
- Saiba como agir: prevenção, mochila visual com lista completa, orientações antes/durante/depois por evento (enchente, deslizamento, temporal, vento, calor, seca e outros com fonte). Separar preparação de ação urgente.
- Central Emergencial (`contatos.html`): telefones 193 Bombeiros, 199 Defesa Civil e 192 SAMU; 190 somente se pertinente e verificado. Selecionar situação (alagamento, vento, deslizamento, calor, falta de água, raios) abre painel com primeira ação, o que fazer, o que evitar e contato adequado. Sem questionário obrigatório. Conteúdo essencial disponível sem JS. Não efetuar chamadas em testes. Diretório por abrangência, com links oficiais verificados.
- Checklist: perguntas opcionais, opção não sei, região/UF manual, exposição a alagamento/encosta/seca/calor/fumaça/energia, necessidades de apoio, animais e preparação. Regras determinísticas por IDs, ações comuns + condicionais, deduplicação, revisão, marcação, reset e impressão. Progresso de preparação, nunca nota de risco. Respostas e marcações só em memória; sem armazenamento, cookies ou envio; não pedir nome/endereço/diagnóstico.
- Quiz: cenários curtos, ilustrados, uma pergunta por tela, alternativas, confirmação, feedback educativo com fonte, progresso, revisão/reinício. Sem cronômetro ou competição.
- FAQ: categorias e respostas curtas expansíveis com links/fontes.
- Guia offline: PDF real, download direto, data, versão, autoria, fontes e leitura móvel/impressão. Não prometer site inteiro offline. Conteúdo urgente offline só se houver cache implementado e testado; nunca cachear alertas como atuais.
- Fontes: instituições e referências científicas efetivamente usadas, links, datas e estado editorial; não esconder pendências de revisão.

## Arquitetura e fluxo de código
HTML/CSS/JS nativos, SVG e JSON, site estático multipágina em `public/`; sem backend, conta, banco, APIs pagas ou dependências obrigatórias. Não migrar para frameworks.
- `public/index.html`, `public/pages/`: páginas servidas; `css/tokens.css`, `base.css`, `components.css`, `educacao.css`, `mapa.css`; `js/main.js`, `educacao.js`, `mapa.js`.
- `public/data/conteudo.json`, `regioes.json`, `fontes.json`: conteúdo e fontes atuais; IDs estáveis e estados editoriais preservados.
- `ferramentas/gerar-paginas.py`: gera home e TODAS as páginas, incluindo cinco provisórias. É a origem dos templates e do cabeçalho/rodapé. **Não editar apenas HTML gerado**: atualizar a função correspondente e regenerar; ao implementar uma página provisória, remover sua entrada em PROV e adicionar geração definitiva. Se optar por desacoplar páginas, ajustar o gerador antes, documentar e testar. Nunca deixar ele sobrescrever páginas concluídas.
- `ferramentas/gerar-diagramas.py` e `gerar-mapa.py`: geram SVGs; não executar após substituição de assets sem conferir destino. Para malha oficial, consultar instrução `--geojson` do script.
- Python 3.12+ para o gerador atual (f-strings); servir com `cd public` e `python -m http.server 8000`, acessar http://localhost:8000/ ou Live Server. Não usar file://.
- GitHub: conteúdo da pasta do projeto na raiz do repo. Vercel: preset Other, build vazio/desativado, output `public`, conferir preview e links. Sem credenciais ou ZIPs internos no repo.

## Conteúdo e segurança editorial
A pesquisa original completa está no arquivo separado `PESQUISA-CIENTIFICA.md` (cópia integral do CONTENT.md). Consultar apenas as seções relevantes, principalmente para mapa e orientações. Não enviar todo arquivo a cada tarefa. O histórico integral está no backup separado, não é instrução ativa.
- Distinguir fonte aberta/conferida, parcial e aprovação humana; nenhuma revisão humana final registrada. Não transformar mockups em fonte. Não copiar números/legendas/logos fictícios. Aprofundamento S11–S22 ainda não incorporado ao JSON publicado.
- Preservar IDs de fontes; dados novos com publicação, consulta, revisão, validade quando aplicável, estado e URL. Boletins vencidos devem ser claramente marcados; nunca afirmar condição atual sem atualização verificável. Tendência não é previsão nem alerta local. Não atribuir causalidade automática a saúde/dengue; preservar contexto de modelos e limitações.
- Validar orientações e contatos com autoridades, revisão humana antes de publicação. Sem alertas próprios, diagnóstico, garantias ou recomendações geradas em tempo real. Links oficiais e ajuda acessíveis sem JS.
- Dados e assets novos com licenças/créditos em `public/assets/CREDITOS.txt`; imagens geradas para referência não são evidência científica nem fotografia documental real.

## Método enxuto para o Claude
1. Ler somente PROJETO.md, DESIGN.md e PROGRESSO.md; abrir apenas arquivos necessários à tarefa e a imagem indicada, enviada separadamente.
2. Implementar uma tarefa autorizada; não avançar automaticamente. Não reler histórico, não criar Markdown extra e não reescrever conteúdo não relacionado.
3. Fazer alterações na origem, regenerar se necessário, revisar diff e executar testes pertinentes. Informar brevemente o que mudou, testes reais e pendências. Atualizar PROGRESSO.md substituindo o estado anterior, sem diário longo.
4. Preferir edição local/patch e commit Git; ZIP integral apenas quando necessário para transferir a versão, nunca aninhar ZIPs. Não imprimir arquivos inteiros no chat se puder entregar alterações diretamente.
5. Se faltar contexto, solicitar apenas o arquivo necessário. Não inventar testes, arquivos, fontes ou entregas.

## Aceite antes da publicação
Links/HTTP sem 404, console, teclado/foco, toque, contraste, leitor de tela quando possível, movimento reduzido, 320/375/768/1024/1440 px, sem JS para ajuda, estados vazios e inválidos, fontes/datas, mapa e SC, checklist privacidade/reset/regras, quiz feedback/reinício, FAQ, PDF e contatos. Revisão editorial humana, validação de licenças e autorização final. QR apenas após URL pública validada. Para apresentação, identificar claramente funcionalidades incompletas e conteúdo não revisado.
