# Regras da interface — o que chega à tela do Mathews

Aprovadas por ele em 2026-09-21, depois de uma auditoria que encontrou, só na
aba *Revisão e lacunas*, cinco classes de jargão — nomes de campo crus,
referências a parágrafo de regra, valores de vocabulário, identificadores
técnicos como título, e cinco blocos de JSON despejados na tela.

Este arquivo cobre um lado que as demais regras não cobriam. O
`curation-rules.md` e o `bibliographic-rules.md` governam **o que é verdadeiro
e o que pode ser gravado**. Nenhum dos dois dizia uma palavra sobre **o que é
legível**, e o `AGENT.md` define `_generated/` em cinco palavras. O resultado
previsível: todo agente escreve pensando no registro e despeja o registro na
tela.

Válido para qualquer agente, não só o Claude.

---

## 1 · A tela é para ele, não para o esquema

**Nenhum identificador de esquema aparece em texto renderizado.** Isso inclui:

- nomes de campo — `scope_map`, `why_here`, `pending_assignment`, `work_type`,
  `order_changes`, `inclusion_criteria`, `research_status`;
- valores de vocabulário controlado — `one-sided-tradition`, `gap-filler`,
  `not_researched`, `absent`, `thin`, `covered`, `unassessed`;
- referências a parágrafo de regra ou a arquivo de configuração —
  `curation-rules.md §4`, `§E.2`, `§6.9`;
- estruturas de dados: nenhum bloco JSON ou YAML vai para a tela. Um objeto
  vira frases.

**O identificador não desaparece — muda de lugar.** O id de um registro
(`religion--g01`) continua visível como nota de rodapé, para rastreabilidade,
nunca como título. O título é o que a coisa é, em português.

**Quem traduz é o template, não o autor do texto.** Valores de campo têm mapa
de tradução em `tools/ui.template.html`; acrescentar um valor novo ao
vocabulário implica acrescentá-lo ao mapa, na mesma tarefa. Um valor sem
tradução aparece cru, e isso é um defeito, não um estado aceitável.

**Texto escrito à mão é escrito para ele desde o início.** O `statement` de uma
lacuna, o de uma proposta estrutural e o corpo de uma revisão são lidos por ele.
Se a frase só faz sentido para quem escreveu o esquema, está errada.

## 2 · Duas audiências, duas camadas — e nesta ordem

Um arquivo de revisão serve a duas audiências ao mesmo tempo: é registro
curatorial (precisa de precisão e de referência à regra) e é tela (precisa de
linguagem corrente). Essa colisão é a causa da maior parte do jargão.

A regra: **a revisão abre pelo que ele precisa decidir, em linguagem corrente, e
o fundamento técnico vem depois.** Concretamente, todo `review/<coleção>.md`
começa por uma seção que responde, sem vocabulário interno:

1. o que foi feito;
2. o que espera decisão dele, em ordem de importância;
3. o que explicitamente **não** espera nada dele.

As seções seguintes podem ser tão técnicas quanto o registro exigir. A
informação é a mesma; o que muda é a ordem, e a ordem é a favor de quem lê.

**Todo `review/*.md` tem cabeçalho de metadados** com `collection`, `kind`,
`by`, `date` e `status`. Sem ele a interface não sabe de que coleção o
documento é e o mostra como linha sem nome — foi o que aconteceu com
`greco-roman.md` e `religion.md` até 2026-09-21. O `status` é uma frase em
português, não um resumo em siglas.

## 3 · Critério de pronto: a tela entra na verificação

`python3 tools/build.py` terminar com **problemas 0** verifica integridade
referencial — se o autor existe, se a obra existe, se a capa está no disco.
**Não verifica se o resultado é compreensível**, e confiar nela para isso produz
confiança falsa. Já aconteceu: uma lacuna foi reescrita, a build fechou limpa, a
aba não foi aberta, e o relatório disse que a aba estava corrigida.

Portanto:

- **Nenhuma tarefa que altere o que aparece na tela se declara concluída sem
  renderizar a tela e olhar o resultado.** A build local produz
  `_generated/bibliotheca.html`; abri-lo num navegador headless e ler o texto
  renderizado é barato e é obrigatório. Isto **não** é ler `_generated/` para se
  orientar, o que o `AGENT.md` proíbe: é verificar a própria saída antes de
  entregá-la.
- **O relato diz o que foi verificado e o que não foi.** "Corrigi o jargão" não
  é relato; "auditei as oito abas, corrigi estas quatro classes, esta permanece
  nas outras seis coleções" é.
- **Correção de classe, não de instância.** Quando ele aponta um sintoma, a
  pergunta é onde mais esse sintoma ocorre. Corrigir só o caso apontado e
  relatar como se a classe estivesse resolvida é a falha que originou estas
  regras.
- **Varredura automática de prosa é proibida.** Substituição mecânica de termos
  em texto corrido já foi tentada em 2026-09-20: passou na verificação
  automática e produziu 55 construções agramaticais em 13 arquivos —
  "é a distinção do as regras de curadoria das regras de curadoria". Foi
  revertida. Prosa se corrige lendo cada frase.

## 4 · Ao apresentar uma decisão a ele

O pipeline de entrada de obra termina em "validar e gravar". Falta o passo que
gera o atrito: **apresentar a decisão numa forma decidível**. Uma decisão
apresentada a ele traz, sempre:

- **o que é**, em uma frase, sem pressupor que ele conheça a obra ou o autor —
  nome do autor sozinho não informa; nome da obra e o que ela faz, sim;
- **as opções**, e o que cada uma produz concretamente;
- **a recomendação**, com a razão — ou a declaração explícita de que a decisão é
  dele e por quê;
- **o que a pesquisa já resolveu**, para que ele não decida o que não precisa
  ser decidido.

## 5 · Fundo dos cartões de coleção

Decisão do Mathews, 2026-09-24; atualizada em 2026-12-26, com o visual escuro e
dourado.

- **Com imagem:** cada coleção tem uma escultura ligada ao tema, **escolhida por
  ele** (a lista aprovada está em `review/referencias-visuais-2026-12-24.md`).
  Fica em `images/collections/<id-da-coleção>.webp` e é registrada no bloco
  `image:` da coleção (`file`, `subject`, `position`, `supplied_by`,
  `chosen_by`, `added`). `position` é a altura do enquadramento (ex.: `"30%"`).
  O agente pode buscar candidatas quando ele pede, mas a escolha é sempre dele.
- **Tratamento:** a imagem é monocromática, no tom marfim e sépia, com vinheta.
  **Nunca há corte seco**: as bordas se dissolvem no fundo.
- **Sem imagem:** o cartão mostra só o arco dourado com o ícone.
- O texto fica sobre um degradê para o fundo escuro e precisa ficar sempre
  legível.
- A imagem é apresentação, não curadoria: não muda sequência, papel nem
  estrutura da coleção, e trocá-la não exige proposta estrutural.
- Guardar em WebP, no máximo ~1600 px de largura: a build embute a imagem no
  artefato, que tem limite de 16 MB. A gravura do alto do Início fica em
  `images/home.webp`.

## 6 · Só o que ele consulta — decisão do Mathews, 2026-09-25

A interface mostra o que ele usa para ler, escolher e comprar: obra, autor,
edição, capa, ordem da coleção e seus movimentos, o porquê de cada obra, o
quanto exige, relações entre obras, link de compra, o estado pessoal dele e as
decisões que esperam por ele. **Não mostra o processo interno**:

- origem e data de importação, ordem original da lista, desvios dessa ordem;
- quem escreveu cada texto ("— claude", "— você", "proposta");
- estado de pesquisa ("Parcial", "Não pesquisado"), lista do que falta
  pesquisar, campos verificados, veredito de edição, nível de fonte, base de
  correspondência do link, notas de proveniência;
- identificadores (`id`), campos curatoriais em código (tipo, período,
  tradições em slug), mudanças estruturais, avisos explicativos sobre o
  modelo de dados.

Tudo isso continua nos arquivos — é o registro — e na aba Revisão quando
exige decisão dele. Informação útil mas densa (mapa de escopo, critérios,
justificativa da ordem) aparece organizada e resumida, com o detalhe
recolhido.

**Ordem original.** A coleção como ela está — obras, ordem, movimentos — é o
registro principal. A ordem da lista de partida não é mostrada nem precisa
ser mantida como referência.

## 7 · Tela Decisões — formato aprovado pelo Mathews, 2026-09-25

Tudo o que espera resposta dele vive em `review/decisions.yaml` e aparece na
tela **Decisões** (antiga "Revisão e lacunas"), como cartões no mesmo formato:

- topo em uma linha: tipo (adicionar obra, escolher edição, confirmar posição,
  mudar uma coleção, onde colocar, mudar uma regra) · coleção, e a prioridade à
  direita. O tipo **mudar uma regra** foi acrescentado por decisão dele em
  2026-09-27: mudança de regra do projeto é decisão dele como qualquer outra e
  até ali não tinha lugar nesta tela — ficava só em prosa de revisão, que é
  exatamente o que esta seção existe para impedir;
- a **pergunta** em linguagem corrente e **por que importa**;
- as **opções**, cada uma com o que muda se for escolhida, a recomendada
  marcada e a razão dela; "agora não" é sempre uma saída possível;
- o detalhe recolhido: obras sugeridas em cartões comparáveis (resolve /
  complementa, o que traz, fatos curtos) e a composição da coleção.

Três estados: **para decidir**, **aguardando** (com o que precisa acontecer) e
**decididas** (com a escolha e a data, reversíveis).

Quando surge uma lacuna, proposta, conflito de edição ou posição a confirmar,
o agente registra o dado técnico onde sempre registrou **e** escreve o cartão
em `review/decisions.yaml`. Nenhuma decisão fica só em prosa de revisão.
Quando ele responde (o botão "Responder" copia a resposta para a conversa), o
agente aplica, marca o cartão como `decidida` com data e escolha, e atualiza o
registro de origem.

## 8 · O livro físico aparece inteiro — 2026-09-25

A página de uma edição mostra **todas** as obras do volume. As que estão em
alguma coleção têm link; as que não estão em nenhuma são listadas pelo campo
`also_contains` da publicação, com a marca "fora das coleções". Nunca guardar
esse conteúdo só em comentário do arquivo: comentário não chega à tela.

## 9 · Por que esta edição — 2026-10-10

Pedido do Mathews: o motivo da escolha de edição tem de aparecer na tela, curto
e objetivo.

- **Campo `why`** em cada item de `contains` da publicação: uma ou duas frases,
  escritas para o leitor (ele é "você"), dizendo o que faz desta edição a
  escolha — tradutor, tradução direta, aparato, ser o exemplar dele, ser a
  única. **Não cita outras edições**, salvo quando a escolha aceitou uma
  concessão (língua, importação, só usado) — aí diz a concessão, não a rival.
  Sem jargão interno: nada de ids de cartão, `verdict` ou "ver a seção".
- `reason` continua sendo o registro de trabalho, mais longo; `why` é o que a
  interface mostra.
- **Página da obra**, abaixo das edições: bloco "Por que esta edição". Sem
  `why`, o bloco diz "A escolha ainda não foi comparada com outras edições" e
  mostra os dados da tradução — nunca inventa um motivo. Logo abaixo, recolhida,
  "Outras edições consideradas": o campo `editions_considered` da obra, uma
  linha por edição (`edition` + `note`, por que não foi a escolhida).
- **O texto de pesquisa não vai para a tela** (revisão de 2026-10-10, pedido do
  Mathews): a seção `## Edições…` do corpo da obra e a `## Avaliação` da
  publicação são registro de trabalho — longas, com tabelas, nomes internos e
  ids de cartão. Tudo o que a tela mostra é escrito para o leitor: sem
  "Mathews", sem ids (`d-ed-…`, `pub--…`), sem nomes de campo.
- **Página da edição**: o mesmo `why`.
- **Cartões decididos**: a escolha e, recolhido, "Ver as opções e os motivos"
  com as edições ou opções, prós e contras e a recomendação. A nota interna da
  decisão (`decided.note`) e o contexto de antes da decisão (`why`) não
  aparecem.
- **Editora**: a tela mostra o nome de `config/publishers.yaml`, não o
  identificador do arquivo.
- **Celular** (até 600 px): capa e texto empilhados na página da edição e nas
  edições dos cartões; nenhuma tela pode rolar na horizontal.
- Ao escolher ou trocar uma edição, o agente escreve o `why` na mesma mudança.

## 10 · Sobre a obra — 2026-10-13

Pedido do Mathews, depois de ver na página de *A Arte da Guerra* uma nota de
revisão inteira (tabela de edições, "Portão 1", id de cartão) no painel "Sobre
a obra". A causa: a página juntava as seções Fatos, Avaliações acadêmicas e
Síntese, que são registro de pesquisa, e qualquer subtítulo (`###`) escrito
dentro delas vazava junto. A regra de §9 dizia que esse texto não ia para a
tela; o código não garantia.

- **A página da obra mostra só as seções `## Sobre a obra` e `## Como ler`**
  (esta desde 2026-10-14, §13) do corpo. Fatos,
  Avaliações acadêmicas, Síntese, Lugar na biblioteca, Edições, Revisões e
  notas de modelo continuam no arquivo como registro e nunca vão para a tela.
- **O texto é escrito para o leitor**: duas a quatro frases dizendo o que a
  obra é, do que trata e, quando estabelecido, como é vista. Quando ajuda,
  diz também como a obra se lê (de ponta a ponta, por consulta, aos poucos),
  pedido do Mathews de 2026-10-14. Sem "Mathews",
  sem "registro", "pesquisa", "lista", "veredito", "portão", sem ids, nomes de
  campo, parágrafos de regra ou datas de trabalho. Não fala de edições (isso é
  o `why` da publicação, §9). Nada inventado: o que não se sabe fica de fora.
- **Toda obra nova** entra com `## Sobre a obra` na mesma mudança. Sem ela o
  painel não aparece, e isso é um defeito, não um estado aceitável.
- Qualquer nível de título no corpo abre uma seção nova na interface, de modo
  que um subtítulo de nota interna não pode cair dentro da seção exibida.

## 11 · Como escrever o porquê de uma edição — 2026-10-13

Pedido do Mathews: os textos de §9 estavam curtos mas não explicavam. "Com
numeração de Bekker" supõe que ele saiba o que é isso; "anotada", "em
catálogo", "helenista", "direta" sem mais nada não dizem por que importa.

- **Curto, mas explicando.** Uma a três frases (cerca de 45 palavras) no
  `why`; uma frase (cerca de 25) em cada nota de `editions_considered`.
- **Dizer o que o leitor ganha**, não só listar o que a edição tem: quem
  traduziu e de que língua ("direto do grego, e não de outra tradução"); o
  que acompanha o texto e para que serve ("o grego ao lado, para conferir as
  palavras que importam"; "notas que explicam nomes e alusões"); por que o
  tradutor ou a edição merece confiança, quando há fonte; e a concessão, se
  houver (Portugal, importada, só usada, em inglês, parcial).
- **Nenhum termo técnico sem explicação na mesma frase.** Exemplos: numeração
  de Bekker → "a numeração padrão das obras de Aristóteles, que permite achar
  qualquer passagem citada em outros livros"; aparato → dizer qual (notas,
  introdução, índice); helenista → "especialista em grego antigo"; em
  catálogo → "à venda nova"; texto-base, recepção, língua de partida →
  reescrever em palavras simples.
- **Nada inventado e nada de "a melhor" sem comparação.** Se a edição nunca
  foi comparada com outras, o texto diz o que ela tem e, se for o caso, que
  ainda não foi comparada.
- As notas de `editions_considered` dizem, em palavras simples, por que
  aquela edição não foi a escolhida.
- **Cada texto se entende sozinho** (acréscimo de 2026-10-13, pedido do
  Mathews). Nada de "a mesma tradução", "como a escolhida", "desta edição" ou
  tradutor só pelo sobrenome: o leitor pode ler uma linha sem ter lido as
  outras. Nome completo do tradutor e, quando ajuda e há fonte, quem ele é
  ("tradutor brasileiro de muitos clássicos gregos").

## 12 · Posse não substitui a edição escolhida de uma alternativa — 2026-10-14

Pedido do Mathews, ao escolher para *As Nuvens* um volume que traz também
*Prometeu*, *Édipo Rei* e *Medeia*, peças que ele lê por outras edições.

- Uma edição que ele tem continua sendo a edição mostrada das obras que ela
  contém, **exceto** das obras em que o volume está marcado como
  `verdict: alternative`. Para essas, vale a escolha normal (preferência da
  coleção, edição recomendada).
- O volume continua aparecendo na página da obra como outra edição, e a
  página da edição continua mostrando o livro inteiro (§8).

## 13 · Como ler — 2026-10-14

Decisão do Mathews, a partir de *Como Ler Livros*, de Mortimer Adler: cada
tipo de texto pede uma postura diferente, e cada obra tem uma pergunta própria
que deve guiar a leitura. A página da obra ganha uma seção `## Como ler`, logo
depois de "Sobre a obra".

- **Específica da obra, nunca genérica.** "Leia com atenção aos argumentos"
  serve para qualquer livro e por isso não serve para nenhum. O texto diz o
  que só vale para esta obra.
- **Três itens, nesta ordem, cada um com o rótulo em negrito:**
  - **A pergunta:** a pergunta central que a obra responde, e que deve guiar
    a leitura;
  - **Onde está o centro:** as partes que importam mais e, quando a obra é
    grande, o que dá para ler em parte ou pular sem perder o argumento;
  - **Postura:** como ler (argumento a avaliar, narrativa a viver,
    manual a aplicar, consulta), o que costuma confundir e, quando houver,
    o que ler antes e por quê.
- **Curta:** cerca de 80 a 120 palavras no total. Mesmas proibições de §10:
  sem termos internos, sem ids, sem edições. Termo técnico só com explicação
  na mesma frase (§11). Autor sempre com nome completo e a obra citada pelo
  título.
- **Nada inventado.** A pergunta central e as partes centrais são afirmações
  sobre a obra e saem da pesquisa ou de conhecimento estabelecido sobre ela.
  Sem base, a seção não é escrita.
- **Toda obra tem a seção desde 2026-10-14.** Obra nova entra com "Como
  ler" na mesma mudança que traz "Sobre a obra". Em manuais e obras de
  consulta, a Postura diz como usar o livro (ler antes de precisar,
  consultar na hora, praticar com instrutor).
- **As relações continuam na lista de relações.** "Como ler" pode citar a
  relação principal ("leia depois de…"); o resto fica na lista, que é
  clicável e mostra a relação inversa na outra obra.

Piloto: *A República* de Platão, *Política* de Aristóteles e *Leviatã* de
Thomas Hobbes.

## 14 · Por que está aqui: o que buscar nesta coleção — 2026-10-14

Decisão do Mathews. O texto `why_here` de cada participação aparece na página
da obra, em "Nas coleções". Ele passa a dizer duas coisas: **por que a obra
está nesta coleção** e **o que buscar nela aqui**. A mesma obra é lida de modo
diferente conforme a pergunta da coleção: *Antígona* em Greco-Romana é o
conflito entre família e cidade; em Política, a pergunta sobre a legitimidade
do governo.

- **Uma a três frases.** O que a obra é, em poucas palavras, para quem não a
  conhece, e "leia buscando…" ou "leia comparando com…" quando ajuda.
- **Nunca um texto de processo.** "Idem", "expansão do volume", "argumento
  seu, acima" não dizem nada ao leitor. Vinte textos assim, todos do agente,
  foram reescritos nesta data.
- **Obra em mais de uma coleção tem um texto diferente em cada uma.** Texto
  copiado de uma coleção para outra é defeito.
- **O texto do Mathews (`why_here_by: voce`) pode ser reescrito pelo agente
  quando isso o melhora** (autorização dele, 2026-10-14): por exemplo, quando
  não diz o que buscar na obra ou só lista temas. A versão anterior fica
  registrada no campo `why_here_previous`, que não vai para a tela, e
  `why_here_by` passa a `claude`.
- Não repete a seção "Como ler" (§13), que vale para a obra em qualquer
  coleção.

## 15 · Telas largas: painel lateral — decisão do Mathews, 2026-10-21

No desktop, a coluna à direita ficava vazia. A partir de 1440px de largura:

- **As grades ocupam a tela toda** (Visão geral e Coleções): mais cartões por
  linha, nada de texto corrido esticado.
- **Obra e coleção ganham um painel lateral fixo**, que acompanha a rolagem.
  A coluna de texto continua com largura de leitura confortável.
  - *Obra:* a edição escolhida (capa, tradutor, compra, posse), a leitura
    (estado e prioridade), a posição na sequência de cada coleção (anterior,
    próxima, "leia antes") e um índice da página.
  - *Coleção:* o progresso de leitura, a próxima leitura (a que está lendo
    ou a primeira não lida, respeitando o caminho escolhido) e os movimentos,
    com o progresso de cada um; clicar num movimento abre e rola até ele.
- **O painel só resume o que a página já mostra.** Abaixo de 1440px ele
  some e nada se perde; o celular não muda.
- **Catálogo e Publicações:** os filtros ficam no painel, cada opção com a
  contagem do que o clique dá, já com os outros filtros aplicados. O
  catálogo filtra por coleção, leitura, posse, edição e língua original;
  publicações, por posse, idioma, link de compra e editora. Em tela estreita
  os mesmos filtros continuam na barra do topo.
- **Decisões:** a lista de perguntas fica à esquerda e o cartão escolhido,
  inteiro, à direita; abas e filtros valem para os dois. Em tela estreita os
  cartões continuam empilhados.
- **Visão geral:** coluna "Continuar" com o que está lendo, as próximas
  leituras (prioridade alta e a próxima de cada coleção) e as decisões que
  esperam por ele. Só a partir de 1700px, para não apertar os indicadores.

## 16 · Guia do ano — decisão do Mathews, 2026-11-02

Página `#/plano`, no menu "Você". Mostra o plano de leitura de um ano, lido de
`plans/<ano>.yaml`. Três prévias foram feitas antes da versão final.

- **Sem registro de leitura.** A página não depende de nada que ele precise
  informar: tudo sai da data de hoje e do plano. Não acrescentar progresso,
  páginas lidas, sequências, pontos, medalhas nem ranking. Pedido explícito
  dele, e a pesquisa sobre gamificação e motivação dá o mesmo conselho.
- **Faixa dos meses** colada no topo do card principal: as 12 capas em
  miniatura, ✓ nos meses passados, número quando o mês tem mais de uma obra,
  setas para navegar. No celular, rola de lado, centrada no mês atual.
- **Card do mês:** capa reta (não girada), coleção, título, autor e páginas.
  O **marco do dia** é uma linha só: "referência: página N" no ritmo do mês,
  com uma barra fina e etiquetas de conta pronta (em dia, na estaca zero,
  atrasado, adiantado, dias restantes). Calculado só pela data. Abaixo, a
  pergunta do "Como ler" da obra.
- **Antes de ler / Como ler / Depois de ler:** "Como ler" vem da página da
  obra; "Antes" e "Depois" vêm do plano. Na última semana do mês aparece o
  livro do mês seguinte, com aviso quando passa de 500 páginas.
- **A viagem do ano:** cada livro na época de que trata (`period_covered` da
  obra), com faixas de época ao fundo. **Os fios do ano:** arcos entre meses
  que conversam, gerados das marcas de lugar e tema das obras
  (`config/lugar-tema.yaml`), agrupados em Lugares e Temas. Regra aprovada
  pelo Mathews em 2026-11-08: um fio é um lugar ou tema presente em pelo
  menos dois meses; de cada obra contam só os **dois primeiros temas** (a
  ordem dos temas na obra é de importância); temas quase iguais contam como
  um fio só (`thread_merge`); a ligação entre duas obras específicas (as
  relações) não vira fio: fica na página e no card delas. Acréscimos de
  2026-11-23 (decisão do Mathews): gênero literário (épica, tragédia, poesia,
  romance) não vira fio, porque diz a forma e não o conteúdo
  (`thread_genre_themes`); lugar ou tema presente em mais de um terço dos
  meses (5 ou mais) não vira fio, porque é o assunto do ano e não uma ligação
  (`thread_max_months`). A frase de cada fio pode vir de `thread_notes` no
  plano; senão, a página lista as obras. **O peso dos meses:** páginas por mês,
  divididas por livro.
- **Editar plano:** arrastar entre meses, acrescentar do catálogo (um mês
  pode ter várias obras), tirar, desfazer, cancelar. No celular, seletores
  no lugar de arrastar. A mudança fica no navegador até ele gravar na pasta
  ou copiar e colar na conversa; enquanto isso, um aviso fica no topo.
- **Nada de fontes externas na tela:** a página não cita de onde veio a lista
  (clube, canal etc.). Pedido dele.
- Clicar em mês, fio ou barra atualiza só o que muda, sem rolar a página.
- **Obra no Guia** (2026-11-02; desde 2026-11-05 pelo card de consulta, §19):
  clicar no título do mês ou nas obras de "Antes" e "Depois" abre o card da
  obra, com a edição do plano, sem sair do Guia. A capa do mês e a do card
  abrem em tela cheia. Um fio clicado de novo é desmarcado.
- **Visual escuro e dourado (proposta C, 2026-12-27; §22):**
  - **O alto:** o nome do mês em latim ao fundo, com setas ao lado. A capa
    fica no centro entre elipses, e em volta ficam coleção, páginas (com
    páginas por dia), época e o marco do dia (página de referência e ritmo).
    O marco do dia substitui a barra e as etiquetas de conta pronta.
  - **Logo abaixo:** "Antes de ler", a pergunta da obra e "Depois de ler".
    O livro do mês seguinte aparece sempre, com aviso quando passa de 500
    páginas.
  - **A coluna do ano** substitui a faixa dos meses, os arcos dos fios e o
    peso dos meses:
    - os doze meses num eixo vertical, com cartões alternados;
    - em cada mês, uma linha do tamanho do mês em páginas;
    - os fios viram botões acima da coluna e acendem os meses ligados;
    - o total do ano fica no pé.
  - **A viagem do ano** vira um eixo horizontal com as capas. Livro que chega
    a hoje ganha a seta "→ hoje".
  - **Editar plano** continua igual no funcionamento, no visual novo.

## 17 · Escolha dele abaixo da recomendada — 2026-11-02

Caso de *Roma*, de Greg Woolf: a recomendada é a da Oxford, em inglês, e ele
escolheu ler a tradução da Cultrix.

- A escolha dele vale: a edição vira a `publication_pref` da coleção e é a
  mostrada em toda parte, inclusive no Guia do ano. O veredito dela continua
  `alternative`, porque o veredito é sobre a edição, não sobre a escolha.
- Na página da obra, o card do lado diz **"Sua escolha"** em vez de "Edição
  escolhida", e traz a linha "Há uma edição melhor: …, a recomendada", com
  link. Assim ele sempre vê que existe outra melhor.
- Escolher não é ter: a posse continua sendo marcada à parte, na edição.

## 18 · Larguras, alturas e cards clicáveis — decisão do Mathews, 2026-11-02

- **Texto usa a largura do card.** Sem limites de ~600 px dentro de cards:
  propósito dos movimentos, porquê da edição, cartões de decisão, marco do
  dia e pergunta do Guia. Só a prosa longa tem teto (cerca de 100 caracteres)
  e os subtítulos de página, 90 caracteres.
- **"Nas coleções", na página da obra:** as etiquetas (★, complementar,
  exigência) vão numa linha acima do texto, que ocupa a largura toda.
- **Altura estável no Guia do ano:** o card do mês e os quadros de baixo
  reservam a altura do maior mês do ano, medida de novo quando a janela muda
  de largura. Trocar de mês não faz a página pular. Em Decisões a página pode
  crescer ao escolher uma opção (ele aceitou).
- **Barra inferior do celular:** Início, Coleções, **Guia do ano** (no centro,
  botão redondo em destaque, acima da barra), Buscar e Mais. O Catálogo saiu
  da barra e continua em "Mais" (pedido do Mathews, 2026-11-02).
- **Card de coleção clicável por inteiro**, na lista de coleções; links e
  botões dentro dele mantêm o próprio destino. Enter também abre.

## 19 · Card de consulta — decisão do Mathews, 2026-11-04

Consultar não deve custar o lugar onde se está.

- **Clique simples** em qualquer obra, edição ou autor citado no conteúdo da
  página (texto, listas, coleções, busca, Decisões, Guia do ano) abre um card,
  sem sair da página. Menus, barra de navegação e sugestões da busca continuam
  levando direto à página.
- **Ctrl/⌘ + clique** vai direto para a página, na mesma aba (pedido dele,
  2026-11-04). O botão do meio do mouse continua abrindo outra aba.
- **Computador:** o card abre junto ao link e cabe na tela (abre para cima
  se faltar espaço embaixo). **Celular:** painel que sobe da parte de baixo.
- **Dentro do card**, clicar em outra obra, edição ou autor troca o conteúdo
  e cria "← Voltar". "Abrir a página" leva à página inteira. Esc ou clique
  fora fecha. A capa abre em tela cheia.
- **Conteúdo.** *Obra:* capa, autor, ano, coleção, "O que é" (duas frases de
  "Sobre a obra"), a edição em exibição (com "Há uma edição melhor" quando
  for o caso) e "Como ler" recolhido. *Edição:* editora, ano, páginas,
  tradução, se é recomendada, o parecer, as obras que contém e onde comprar.
  *Autor:* datas e as obras dele na biblioteca.
- **"Por que aparece aqui"**: uma linha própria do texto que cita, quando o
  texto não explica a ligação. Não se repete o que o texto já diz.
- **Termos clicáveis no texto** (etapa 2, desde 2026-11-07): seminegrito na
  cor de destaque, sem sublinhado; sublinhado só ao passar o mouse ou com
  foco. Destaque comum continua em negrito na cor do texto. Só a primeira
  menção de cada texto (cada seção de obra, cada justificativa) vira termo
  clicável, com o nome completo da pessoa.
- **Marcação nos arquivos:** `[[tipo:id|rótulo]]` ou
  `[[tipo:id|rótulo|por que aparece aqui]]`, com tipo `obra`, `edicao`,
  `pessoa` ou `termo`. Vale no corpo das obras ("Sobre a obra", "Como ler") e
  nos textos que a tela mostra com formatação (justificativas, propósitos de
  movimento, tensões, notas de relação, pareceres de edição). Um campo YAML
  nunca começa pela marcação sem aspas.
- **De onde vem o card:** obra, edição e autor, dos próprios registros (o
  autor ganha `dates` e `about`, uma linha sobre quem é). Pessoa que não é
  autora de obra da biblioteca fica em `glossary/pessoas.yaml` (nome, datas,
  quem é, e a obra pela qual é citada, em `known_for`). Termo fica em
  `glossary/termos.yaml` (texto curto e as obras da biblioteca ligadas a ele).
- **Marcar não muda a autoria.** Acrescentar a marcação num texto do Mathews
  (`why_here_by: voce`) sem mudar as palavras não é reescrita; reescrever
  continua seguindo o §14.
- **Comparar edições** (etapa 3, 2026-11-08): obra com duas edições ou mais
  ganha, no card da obra e no da edição, o botão "Comparar as N edições"; o
  aviso "Há uma edição melhor" leva direto à comparação. A tabela põe as
  edições em colunas, a recomendada primeiro e destacada, e compara
  situação (recomendada, alternativa, a escolhida), tradução (tradutor e se é
  direta do original), bilíngue, texto completo ou não, aparato, páginas,
  parecer e onde comprar. Abre centrada e mais larga no computador; no
  celular, no painel de baixo, com rolagem lateral. Dado que falta aparece
  como "—", nunca preenchido por suposição.
- **A conferência avisa** (sem reprovar) quando um autor ou o título de uma
  obra da biblioteca aparece num desses textos sem marcação:
  `python3 tools/check.py --refs` lista os casos. Sobrenomes ambíguos ficam
  em `config/referencias.yaml`.


## 20 · Ordem de leitura — decisão do Mathews, 2026-12-22

Um vocabulário só, em toda a interface (ver `review/dependencias-de-leitura.md`):

- **Precisa ter lido**: dependência (`prerequisite_for`). Na obra que vem antes, aparece como **É base para**.
- **Ajuda ter lido**: preparação (`prepares_for`). Na obra que vem antes, aparece como **Ajuda a ler**.

Onde cada coisa aparece:

- **Página da obra**: a seção **Antes de ler** fica logo antes de "Como ler".
  - Mostra capa, título, autor e o porquê de cada obra.
  - Dependências vêm primeiro, com filete à esquerda; preparações vêm depois, mais discretas.
  - Uma obra que você marcou como lida ganha "✓ lido".
  - Essas ligações saem da lista de "Relações", para não aparecer duas vezes.
- **Coleção**: cada entrada mostra só "Precisa ter lido", herdado das dependências entre os membros.
- **Painel lateral**: mostra só "Precisa ter lido".
- **"Nas coleções", dentro da página da obra**: não repete a ordem.
- **Guia do ano**: não muda. As notas de "Antes de ler" e "Depois de ler" são do plano.

## 21 · Conversas — decisão do Mathews, 2026-12-22

Uma **conversa** junta livros de coleções diferentes que respondem à mesma pergunta. A coleção é um argumento em sequência; a conversa só junta quem responde. Os dados ficam em `conversations/*.yaml`. O modelo do arquivo está em `conversations/_TEMPLATE.yaml`.

- **Forma:**
  - um título: uma pergunta ("Como uma república morre?") ou uma frase de efeito ("Do caos ao cosmos"), com uma frase de apoio opcional ("Como os antigos explicavam a origem do mundo"). A frase de apoio fica no campo `subtitle` e aparece abaixo do título, menor, como texto de apoio; o caminho de navegação e as listas curtas mostram só o título. O título diz o que as obras de fato discutem, sem frase genérica (Mathews, 2026-12-22);
  - uma frase de resumo;
  - grupos que dão o ângulo de cada parte, um deles podendo ser "outra leitura", que discorda das demais.
  - Cada obra traz uma linha dizendo o que ela responde.
- **Sem sequência, movimentos nem papéis.** Cada cartão mostra as coleções onde a obra mora, com link.
- **A ordem não se escreve na conversa.** Vem das dependências das obras (§20):
  - o cartão que depende de outro mostra "Precisa ter lido";
  - no topo, a conversa diz por onde começar. Quando nada depende de nada, diz "Sem ordem obrigatória".
- **Avisos do build:**
  - menos de 3 obras;
  - todas as obras numa só coleção;
  - metade ou mais das obras dependendo de outra, porque aí é uma coleção.
- **Só entra com aprovação:** o campo `approved` precisa ter a data em que o Mathews aprovou.
- **Onde aparece:**
  - no menu, como "Conversas", depois de Coleções;
  - na Visão geral, depois das coleções;
  - na página da obra ("Nas conversas");
  - no fim da coleção ("Conversas que passam por aqui");
  - na busca.

## 22 · Visual escuro e dourado — decisão do Mathews, 2026-12-26

Aprovado no esboço de 2026-12-25/26 e aplicado por etapas, a começar pela base
e pelo Início.

- **Cores:** fundo quase preto (#0C0D10), texto marfim (#ECE4D4), dourado
  (#D9B86C) como único acento. O tema claro mantém o dourado, mais escuro.
- **Fontes:** Cinzel nos títulos e rótulos, Inter no texto, GFS Didot só no nome
  grego do Início. As três vão embutidas: o aplicativo funciona sem internet.
- **Texto:** títulos, rótulos e textos curtos com linhas equilibradas. Parágrafos
  de prosa justificados, com a última linha à esquerda e hifenização. Texto
  curto nunca é justificado.
- **Sem texto que explica a interface** ("passe o cursor", "a linha mostra…"): a
  interface se explica sozinha.
- **Rótulos e ícones** têm desenho próprio, nunca com cara de padrão de sistema.
- **Animações** discretas, ao rolar a página; desligadas quando o sistema pede
  menos movimento.
- **Início:** a gravura da Biblioteca de Alexandria, o nome grego, a busca e as
  coleções como cartões com a escultura de cada uma, numeradas em algarismos
  romanos. A ordem das coleções é a do esboço; coleção nova entra no fim.

- **Coleção** (etapa 2, 2026-12-26):
  - **No alto,** o nome da coleção atrás da escultura. A build tira do brilho
    da foto uma máscara de borda suave. Quando a foto tem fundo claro ou halo,
    não há máscara e o nome fica na frente.
  - **Os movimentos são nichos:** arco dourado, até três capas em leque estreito
    que nunca sai do arco, e um selo com o número das demais.
  - **Clicar num nicho abre a galeria.** As salas dos movimentos ficam lado a
    lado e se passa de uma a outra arrastando (mouse ou dedo) ou com as setas
    do teclado; Esc fecha.
    - Há dois modos: "A sala" (o movimento inteiro) e "Obra a obra" (capa
      grande, porquê, "precisa ter lido" e "Abrir a obra").
    - Uma régua no pé mostra todas as obras, agrupadas por movimento.
    - O caminho escolhido esmaece, também na galeria, as obras que ficam fora
      dele.
  - **A lista completa continua abaixo dos nichos,** com os boxes, os selos e o
    estado de leitura.
- **Guia do ano** (etapa 4, 2026-12-27): proposta C; detalhes no §16.
- **Outras telas** (etapa 5, 2026-12-27):
  - **Cabeçalho comum** (`pageHead`) em Catálogo, Coleções, Conversas,
    Autores, Publicações, Leitura e acervo, Estado pessoal, Decisões e Busca:
    seção em dourado, título grande, filete com losango e as contagens. As
    frases explicativas debaixo dos títulos saíram (§4).
  - **Títulos de seção** nas versaletes douradas das outras páginas.
  - **Listas** sem caixa, só com filetes.
  - **Coleções:** usa a grade de esculturas do Início.
  - **Autor:** as obras em capas, com data e coleção.
  - **Edição:** capa grande ao lado dos dados.
  - **Conversas:** cartões com borda fina.
  - **Navegação:** a barra lateral continua. A barra no alto do esboço fica
    para quando ele decidir.
- **Revisão de componentes** (lote 1, 2026-12-27, pedido de revisão completa):
  - **Selos** (indispensável, exigente, complementar, 2 coleções…): pílulas
    finas de contorno dourado, em versalete; nada de fundo cinza.
  - **Seletores e campos de data/texto:** pílula com contorno dourado e seta
    própria em dourado; nunca a seta do sistema.
  - **Filtros do painel lateral:** o escolhido ganha filete dourado à esquerda.
  - **Grupos do catálogo** (letra, autor, coleção): letra grande dourada.
  - **Lista completa da coleção:** movimentos com algarismo romano dourado e
    filete no alto, sem caixa; a etiqueta Box em dourado cheio.
  - **Card de consulta:** títulos em versalete dourado, botões em pílula.
  - **Conversa:** cabeçalho centrado como nas outras páginas; grupos com
    losango e filete.
  - **Decisões:** abas em pílula; o histórico em linhas com losango. Os
    registros sem coleção aparecem pelo assunto e a data, nunca "(coleção)".
  - **Celular:** a trilha (Visão geral • …) some; fica só o "Voltar". Títulos
    nunca são hifenizados, só a prosa.
- **Revisão, lote 2 — listas longas** (2026-12-27):
  - **Índice A–Z fixo** no alto do Catálogo (sem agrupar), Autores e
    Publicações; salta para a letra. Publicações e Autores passam a ter
    cabeçalho de letra.
  - **Linhas compactas** nessas listas, na Leitura e na Busca: capa pequena;
    no celular os selos ficam sob o autor, sem coluna própria.
  - **Leitura e acervo:** cada grupo mostra 24 obras, em ordem alfabética, e
    um botão para as outras. "Seus exemplares" lista só o que tem posse
    marcada.
- **Revisão, lote 3 — celular** (2026-12-27):
  - **Cartões das coleções:** nomes longos em letra menor, para caber em duas
    linhas.
  - **Guia do ano:** no celular não se reserva altura para o mês mais longo
    nem para o texto dos temas; a página encolhe junto com o conteúdo, sem
    vãos.
- **Obra** (etapa 3, 2026-12-26):
  - **No alto,** o caminho (coleção e movimento), o título, o título original
    em itálico e a língua.
  - **A capa no centro,** entre duas elipses douradas. Em volta ficam autor,
    data, lugar e edição (com páginas).
    - Sem edição escolhida, um volume sóbrio com título e autor ocupa o lugar
      da capa.
    - Em telas estreitas, os quatro dados descem para uma grade abaixo da capa.
  - **"Sobre a obra" e "Como ler" lado a lado,** num painel. Os itens de "Como
    ler" ganham um losango numerado.
  - **As relações viram cartões "Conversa com",** com capa, tipo de relação,
    título e autor.
  - **O resto da página continua como era:** "Antes de ler", "Nas coleções",
    "Nas conversas", "Edições", "Por que esta edição", alternativas, "Sua
    leitura" e o painel lateral.
