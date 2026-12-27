# STATE.md — onde o trabalho está

Estado **operacional**: o que está em andamento, o que espera decisão, o que
ficou por fazer. Não é curadoria — a prosa curatorial vive em `review/`, as
lacunas em `review/gaps/`, as propostas em `review/structural/`. Este arquivo
é o resumo que faz alguém retomar sem reler tudo.

Não é uma segunda base de dados. Quando uma linha daqui divergir de um arquivo
canônico, **o arquivo canônico é o fato**.

**Atualizado em 2026-10-02.** Os números envelhecem; a contagem viva é a que
`python3 tools/build.py` imprime.

---

## Onde a biblioteca está

```
203 obras · 6 coleções · 154 publicações · 157 autores · 0 problemas
12 lacunas abertas · 5 obras sem coleção · 4 propostas estruturais (2 abertas)
```

Coleções: Política, Educação, Cultura, Religião, Cultura
Greco-Romana, Sobrevivência e Autossuficiência, Oriente Próximo e Egito,
Filosofia, Ciências, Iniciação, História.

---

## Triagem de livros candidatos — em andamento desde 2026-12-22

O Mathews pediu para avaliar, grupo por grupo, livros que ele considera
comprar: se cabem numa coleção, por quê e com que relevância, ou se ficam
fora. Ele decide cada um. Nada se registra antes da decisão dele, e nenhum
registro diz de onde a sugestão veio (bibliographic-rules.md §F.6).

- **Decidido em 2026-12-22:** Sobrevivência (entram Filgueira, Grossman e
  Christensen, Wiseman; fica fora Toniolo) e Egito (entra Rosalie David;
  ficam fora Pinch e Rodrigo Silva). Ver as revisões das duas coleções.
- **Decidido em 2026-12-23 (Filosofia):** entra Douglas N. Walton, *Lógica
  Informal*, em Educação; fica fora *Zen Flesh, Zen Bones*. Ele quer ler a
  *Metafísica dos Costumes* de Kant, *O Mito de Sísifo* de Albert Camus,
  Søren Kierkegaard, Ludwig Wittgenstein e a filosofia da ciência de Karl
  Popper, e quer uma coleção de Filosofia.
- **Coleção Filosofia criada em 2026-12-23**, por decisão dele: 52 obras em
  sete movimentos por época, 38 delas novas. Pergunta, nomes dos movimentos e
  cinco temas novos (Metafísica, Linguagem e lógica, Mente, Filosofia da
  ciência, Existência) aprovados por ele. Edições ainda a escolher, em
  grupos, comparando traduções. Ver review/philosophy.md.
- **Decidido em 2026-12-23 (Ciências e Física):** entram Ludwik Fleck e o
  estudo de Fernanda Schiavo Nogueira em Filosofia; Carl Sagan, *O Mundo
  Assombrado pelos Demônios*, e Umberto Eco, *Como Se Faz uma Tese*, em
  Educação. Ele quer uma coleção de Ciências (a propor) com Feynman, Hawking
  (*Breve História do Tempo*, *Breves Respostas*), Greene (*O Tecido do
  Cosmo*, *O Universo Elegante*), Mlodinow, os manuais de astronomia e
  geologia e Sagan (*Variedades*). Ficam fora *Astronomy for Dummies*,
  *O Universo numa Casca de Noz*, *A Realidade Oculta* e *Até o Fim do
  Tempo*. Ele quer todos os livros do Manual do Mundo, para ele e para os
  filhos; onde ficam ainda está em aberto.
- **Coleção Ciências criada em 2026-12-23**, por decisão dele: 20 obras em
  sete movimentos (as bases do Manual do Mundo, física, química, cosmo,
  Terra, vida, acaso e grandes perguntas), com Darwin, Dawkins, Mukherjee,
  Kean e Primo Levi pedidos por ele para cobrir química e vida. Edições a
  escolher. Ver review/sciences.md.
- **Coleção Iniciação criada em 2026-12-23**, por decisão dele: os livros do
  Manual do Mundo em cinco movimentos (ciências, números, história e mundo,
  mãos à obra, curiosidades). Os cadernos para escrever dentro ficam fora
  por enquanto. Ver review/initiation.md.
- **Decidido em 2026-12-23 (Civilizações):** entra Tim Larkin em
  Sobrevivência (Defesa); fica fora a edição bilíngue de *1984*, já na
  biblioteca. Diamond (*Armas, Germes e Aço*, *Colapso*, *Reviravolta*),
  Acemoglu e Robinson, Dan Carlin e Toby Ord esperam a triagem de História e
  Grandes Navegações, para uma possível coleção de História.
- **Coleção História criada em 2026-12-24**, por decisão dele: 34 obras em
  dez movimentos por época, do panorama ao futuro, com as navegações no
  centro e a pirataria reduzida a dois livros. 30 obras novas; Peter Brown,
  Peter Frankopan, Edmund Burke e Hannah Arendt participam. Entram também
  Edmund Wilson em Política e Irene Vallejo em Greco-Romana. Edições
  escolhidas em quatro grupos, aprovados por ele. Ver review/history.md.
- **Ordem combinada em 2026-12-24:** depois da História, decidir sobre uma
  coleção de formação escolar (da infância ao ensino médio); triar dentro
  dela a lista de física e matemática; triar Idiomas junto com a
  bibliografia sobre criar filhos bilíngues.
- **A seguir:** os demais grupos, cerca de 80 obras, a maioria sem coleção
  que as receba (ciência, física, história geral, literatura, línguas,
  filosofia moderna).

---

## Esperando decisão sua

A fila completa está em `review/decisions.yaml` e na tela **Decisões** da
interface — 12 itens. Os que têm consequência estrutural:

| o quê | onde | desde |
|---|---|---|
| Se uma regra deve proibir derivar o **propósito de um movimento** das obras que ele hoje contém | cartão `d-reg-proposito-movimento` | 2026-09-27 |
| O crescimento do movimento VII de Política (de 10 para 15 obras) pede subdivisão | registrado em `collections/political-thought.md` | 2026-09-28 |
| Auditoria de Política pela pirâmide de Adler: duas saídas, duas trocas e três grupos com redundância | cartões `d-pol-adler-*`; registro em `review/political-thought.md` §10 | 2026-10-14 |
| Auditoria de Greco-Romana pela pirâmide de Adler: tragédias de Eurípides, quatro introduções repetidas, Campbell e a lacuna de Lucrécio | cartões `d-greco-adler-*`; registro em `review/greco-roman.md` §9 | 2026-10-14 |
| Auditoria das outras cinco coleções: clássicos fundadores em Religião, fontes em Educação e Oriente Próximo, Eliot em Cultura, manuais repetidos em Sobrevivência | cartões `d-rel-adler-*`, `d-edu-adler-*`, `d-cult-adler-eliot`, `d-sob-adler-repetidos`, `d-ane-adler-fontes`; registros nas revisões de cada coleção | 2026-10-14 |

**Regra de edições, combinada em 2026-10-10:** com a edição escolhida, as
alternativas saem do registro. Ficam só: volumes da mesma edição; edição que
ele tem; alternativa enquanto a escolhida não está à venda; e edição de
função diferente (referência de estudo). Exceções vigentes: a Valla do
Pseudo-Apolodoro (referência); a Teogonia de Jaa Torrano (Iluminuras, estudo); as duas edições de Homero (ele quer as duas);
a Odysseus de *As Bacantes* — **remover depois de 26/10/2026**, quando sai o
Teatro completo VI da Editora 34.

---

## Regras novas de 2026-10-14

- **Pirâmide de Adler** (`config/curation-rules.md` §2.9): toda obra precisa de
  um papel que nenhuma outra cumpre, e recebe um nível: grande livro, livro de
  estudo, ou informação ou consulta (nomes trocados a pedido do Mathews em
  2026-10-14; antes "releitura" e "uma leitura séria"). Auditorias: feitas as
  sete coleções.
- **Mesmo critério de edição para todas as obras**
  (`config/bibliographic-rules.md` §F.7): sem exceção por tipo nem por nível
  da pirâmide; a ordem dos lotes de pesquisa não muda o rigor.
- **Como ler** (`config/interface-rules.md` §13): seção nova na página da obra.
  Feito (2026-10-14): todas as 231 obras. Obra nova entra com Como ler
  junto de Sobre a obra.
- **Tipo de cada obra** (`config/vocabularies.yaml`, `work_type`): as 230
  classificadas em 2026-10-14; 13 casos duvidosos listados no próprio
  vocabulário.
- **Por que está aqui** (`config/interface-rules.md` §14): diz também o que
  buscar na obra naquela coleção; 20 textos vazios reescritos.

---

## Pendências de pesquisa

- **Edições sem veredito depois da primeira passada (revisto em 2026-10-31): 16 obras.**
  Recomendadas: 253 publicações; alternativas: 16. O que falta em cada uma:
  - *Decisão do Mathews em cartão*: nenhuma; Berlin foi decidido em
    2026-10-31 (`d-ed-berlin`, Quatro ensaios sobre a liberdade, UnB).
  - *Tradutor não identificado, edições novas de 2026-10-31* (2): Eusébio,
    *História Eclesiástica* (Paulus, Patrística 15), e Lutero, *Da Liberdade
    do Cristão* (Unesp, bilíngue); conferir no livro.
  - *Tradutor conhecido, falta comparar com o original* (4): Rothbard
    (Fernando Fiori Chiocca) e Hoppe (Marcelo Werlang de Assis), ambos do
    Instituto Mises Brasil, cujos PDFs são gratuitos; Aron/Vide (Christian
    Lesage, uma fonte só); João Paulo II (Antônio Angonese e Ephraim
    Ferreira Alves, talvez traduzido do inglês).
  - *Nome do tradutor ainda não achado* (6): Weber (as duas conferências,
    Cultrix: os tradutores são conhecidos, falta a língua de partida), Adler (*Paideia* e *Como
    Ler Livros*, Kírion), Scruton, Mark S. Smith; procurados de novo em
    2026-10-21, sem resultado.
  - *Identificação ou comparação que falta* (3): Seymour (qual obra a
    edição traduz), *Manual do Arquiteto Descalço* (comparar com o original
    espanhol), *A Tábua de Esmeralda* (comparar com traduções acadêmicas).
  - *Fora de coleção, sem escolha* (1): Werner (cartão arquivado).
  - O ambiente não abre sites de editoras, da Travessa nem PDFs do
    Instituto Mises; as comparações de tradução ficam para quando houver
    acesso ou para o Mathews, com o livro na mão.

- **Pesquisa de edições em lotes** (`config/research-procedure.md` §2).
  Lote 1 (2026-10-14): Hobbes, Arendt, Dostoiévski, Ibn Khaldun, todos
  recommended. Lote 2 (2026-10-17): Locke (Martins Fontes, edição crítica de
  Peter Laslett) e Tocqueville (Martins Fontes, prefácio de François Furet)
  recommended; Maquiavel, Rousseau e Montesquieu em cartão
  (`d-ed-maquiavel`, `d-ed-rousseau`, `d-ed-montesquieu-unesp`). Falta:
  registrar o Livro II de Tocqueville (só achado usado). Lote 3
  (2026-10-17): Kant (Guido Antônio de Almeida, revista), Burke (Vide), Mill
  *Sobre a Liberdade* (Penguin-Companhia) e *Governo Representativo* (L&PM,
  Denise Bottmann) recommended; Cícero em cartão (`d-ed-cicero`). Aristóteles
  e Platão já estavam recommended. Lote 4 (2026-10-17):
  Tucídides (Madamu, Mário da Gama Kury), Confúcio (Unesp, Giorgio Sinedino),
  Kautilya (Oxford, Patrick Olivelle) e Agostinho (Gulbenkian, J. Dias
  Pereira) recommended; Tomás de Aquino em cartão (`d-ed-aquino`). Rever
  Agostinho quando a Paulus completar a sua edição. Lote 5 (2026-10-17):
  *Ricardo II*, *Júlio César* e *Coriolano* (Nova Fronteira, Barbara
  Heliodora), *A Ideologia Alemã* (Boitempo, integral), o *Manifesto*
  (Penguin-Companhia, Sérgio Tellaroli) e *O 18 de Brumário* (Boitempo, Nélio
  Schneider) recommended. Lote 6 (2026-10-17):
  Lukács (WMF, Rodnei Nascimento), Marcuse (Edipro, introdução de Douglas
  Kellner), Michels (Realpolitik, direto do alemão) e Schmitt (Edições 70,
  Alexandre Franco de Sá) recommended. **Weber ficou sem veredito:** não se
  sabe de que língua a Cultrix traduziu; surgiram duas edições novas (Unesp,
  2026; Vozes de Bolso, 2021) sem tradutor identificado. Falta ver a página
  de créditos de cada uma. Lote 7 (2026-10-18):
  Zamiátin (Editora 34), Huxley (Biblioteca Azul, Fabio Fernandes),
  Koestler (Sétimo Selo, do alemão) e Voegelin (Vide) recommended. Popper
  continua no cartão `d-ed-popper`. **Aron ficou sem veredito:** a Vide
  (2024), sua escolha, não tem tradutor identificado; a da Três Estrelas
  (2016, trad. Jorge Bastos) está esgotada. Lote 8 (2026-10-18):
  Bezmenov (Audax, única), os três Orwell (Penguin-Companhia e Companhia
  das Letras) e Klemperer (Contraponto, trad. Miriam Oelsner) recommended.
  Lote 9 (2026-10-18):
  Habermas (Unesp), Dahl (UnB), Levitsky e Ziblatt (Zahar), Rawls (Martins
  Fontes, edição revista) e Rothbard, *Anatomia do Estado* (Vide)
  recommended. A partir do lote 10, lotes de 10 obras
  (pedido do Mathews, 2026-10-18). Lote 10 (2026-10-18): Rothbard, *A Ética
  da Liberdade*, e Hoppe (Instituto Mises Brasil, únicas) fecham Política,
  onde só restam obras em cartão ou pendentes (Weber, Aron, Berlin, Popper,
  Cícero, Tomás de Aquino, Maquiavel, Montesquieu, Rousseau). Greco-Romana:
  Cline, Hesíodo, Homero (as duas edições), Eurípides, *As Bacantes*, e as
  Vidas de Plutarco e Vegécio recommended. Lote 11 (2026-10-18): os oito
  manuais em inglês da Greco-Romana e do Oriente Próximo (importados na
  Amazon; Cameron com disponibilidade a confirmar), Campbell (Palas Athena)
  e as cinco obras em português do Oriente Próximo recommended. Greco-Romana
  e Oriente Próximo sem pendências de edição. Lote 12 (2026-10-18): as
  15 obras de Cultura recommended (Scruton com tradutor a identificar);
  Cultura sem pendências de edição. Lote 13 (2026-10-18): as
  19 obras de Educação com edição recommended; só resta *A Ciência como
  Vocação*, de Weber, que depende da mesma pendência da Cultrix. **Correção (2026-10-18):** seis
  recomendações "por falta de alternativa" sem tradutor identificado foram
  revertidas para sem veredito, porque o §F.2 pede comparar a tradução com o
  original quando não se sabe se ela é boa: Adler (*A Proposta Paideia* e
  *Como Ler Livros*, Kírion), Rothbard (*A Ética da Liberdade*), Hoppe,
  Scruton e Mark S. Smith. Falta, em cada uma, o nome do tradutor ou a
  comparação com o original em inglês. Lote 14 (2026-10-18):
  Sobrevivência, 12 recommended; quatro pendentes, com a razão registrada:
  Seymour (não se sabe qual obra a edição traduz), *Primeiros Socorros* (só
  identificado em loja), PHTLS (falta confirmar se é a tradução da 10ª
  edição) e *Manual do Arquiteto Descalço* (esgotado, sem tradutor; comparar
  com o original espanhol). Lote 15 (2026-10-19): Religião,
  22 obras recommended; a parada sobre *O Sagrado e o Profano* foi
  resolvida (Eliade escreveu o livro em francês). Pendentes: *Cruzando o
  Limiar da Esperança* (tradutor e edição), *A Tábua de Esmeralda*
  (microeditora sem aparato) e *O Memorial de Deus* (tradutor). Lote 16 (2026-10-19): obras
  fora das coleções, 8 recommended; pendentes Krakauer (comparar com a
  tradução da Companhia das Letras), London (o Mathews decide depois de
  ler) e Werner (saiu de Sobrevivência; cartão arquivado sem edição
  escolhida). Fim da primeira passada da pesquisa de edições. Lote 17 (2026-10-21): pendências.
  *Primeiros Socorros* recommended (a editora é a Martinari, 2023; a DI
  Livros é a livraria); tradutores achados para Rothbard, Hoppe, Aron/Vide e
  João Paulo II. Decisões do Mathews no mesmo dia: Krakauer fica só com o
  exemplar dele; London fica com o exemplar dele e a Oxford World's
  Classics entra como alternativa; PHTLS recommended pela nova regra de
  manuais técnicos traduzidos pela editora do original
  (`config/bibliographic-rules.md` §F.2).
- **Cartão `d-edu-fonte` aplicado (2026-10-27), opção B.** Agostinho, *A
  Doutrina Cristã* (Paulus, Patrística 17), e Hugo de São Vítor,
  *Didascálicon* (Vozes 2001, bilíngue, só usada; alternativa Kírion 2018),
  entram no movimento I de Educação. Posições a confirmar; ver
  `review/education.md` §14.
- **★ agora é definida pelo agente (decisão do Mathews, 2026-10-27).**
  Critério em `config/curation-rules.md` §2.9 e no vocabulário. Educação
  tem 8 de 22 estrelas, Oriente Próximo 4 de 9, Cultura 5 de 16, Religião
  11 de 31, Sobrevivência 6 de 18 e Greco-Romana 25 de 87, cada uma com a
  razão escrita na revisão da coleção (seção "Estrelas"). Política mantém as
  27 estrelas da lista do Mathews (27 de 54, metade da coleção). A revisão
  está no cartão `d-pol-estrelas` (2026-10-28): proposta de 21 estrelas,
  em `review/political-thought.md` §11.
- **Três cartões aplicados (2026-10-30):**
  - Religião ganhou Otto, Durkheim e William James (`d-rel-adler-classicos`).
  - Educação ganhou *A República* e a *Política* (`d-edu-adler-fontes`).
  - Oriente Próximo ganhou Gilgámesh, Enuma Elish e o *Código de Hamurábi*
    (`d-ane-adler-fontes`).

  As estrelas das três coleções foram revistas na mesma hora.
- **Mais cartões aplicados (2026-10-30):**
  - Política ficou com 21 estrelas (`d-pol-estrelas`).
  - O *Emílio* entrou em Educação (`d-edu-adler-emilio`).
  - As *Notas* de Eliot entraram em Cultura (`d-cult-adler-eliot`).
  - *O Príncipe* passou à edição bilíngue da Editora 34 (`d-ed-maquiavel`).
  - Greco-Romana pediu sugestões de arte e arqueologia; estão no cartão
    `d-greco-material-opcoes`.
  - Greco-Romana pediu sugestões de historiadores antigos de Roma; estão no
    cartão `d-greco-romanas-opcoes` (Políbio e Tácito recomendados).
- **Cartões aplicados (2026-10-30, à noite):**
  - Como Ler Livros fica confirmado na parte prática de Educação.
  - Em Sobrevivência, Hoffmann e Skousen viram consulta complementar,
    marcados com `optional: true`, campo novo que aparece na tela como
    "complementar".
  - O Mini Manual saiu de Sobrevivência e depois foi apagado da
    biblioteca, a pedido do Mathews: a obra, a publicação, os dois autores
    e a editora. O nome continua só no histórico de decisões e nas
    revisões.
  - Em Religião, Armstrong e Noss e Grangaard viraram leitura
    complementar (`d-rel-adler-panoramas`).
  - Em Greco-Romana, Campbell saiu da coleção (continua em Religião), e
    Everitt, Mikalson, McKirahan e Woolf viraram leitura complementar
    (`d-greco-adler-campbell`, `d-greco-adler-introducoes`).
- **Cartões aplicados (2026-10-31):**
  - Em Política, Hoppe, *Nós*, *A Fazenda dos Animais* e Levitsky e Ziblatt
    viraram leitura complementar (`d-pol-adler-hoppe`,
    `d-pol-adler-distopias`, `d-pol-adler-levitsky`).
  - *A Democracia e seus Críticos*, de Robert Dahl, entrou logo depois de
    *Sobre a Democracia*, com estrela (`d-pol-adler-dahl`); Política fica
    com 22 estrelas em 55 obras.
  - Tomás de Aquino passou aos *Escritos Políticos* da Vozes e Cícero ao
    *Tratado da República* de Francisco de Oliveira; as duas da Edipro
    ficam como alternativa (`d-ed-aquino`, `d-ed-cicero`).
  - A *Vida de Cícero*, de Plutarco, entrou em Greco-Romana depois da
    *Vida de Demóstenes*, no mesmo volume de Coimbra (`d-greco-cicero`).
- **Mais cartões aplicados (2026-10-31):**
  - Greco-Romana: *O Ciclope* (passo) e *Alceste* (complementar) entraram
    do Teatro completo I (`d-greco-ciclope-alceste`); dez peças de Eurípides
    viraram leitura complementar e Sófocles ficou completo, com quatro
    peças na tradução de Trajano Vieira (`d-greco-adler-tragedias`).
  - Greco-Romana pediu sugestões de ciência, medicina e religião romana;
    estão no cartão `d-greco-ciencia-opcoes`.
  - Política: *O Capital*, livro I, entrou (Boitempo, trad. Rubens
    Enderle) e *O Homem Unidimensional*, de Herbert Marcuse, foi apagado da
    biblioteca a pedido do Mathews (`d-pol-adler-marxismo`). O *Tratado da
    Lei*, de Tomás de Aquino, entrou antes de *Do Governo dos Príncipes*, no
    mesmo volume da Vozes (`d-pol-adler-aquino`). Política: 24 estrelas em
    56 obras.
  - Popper fica na edição das Edições 70 (`d-ed-popper`).
  - A regra sobre o propósito dos movimentos não mudou
    (`d-reg-proposito-movimento`, opção C).
  - *Arquipélago Gulag*, de Aleksandr Soljenítsin, entrou em Política
    (Carambaia, tradução direta do russo, versão condensada pelo autor); o
    livro de Bezmenov ficou (`d-pol-adler-bezmenov`, pedido na conversa).
  - Greco-Romana ganhou *Textos hipocráticos* (movimento V), *Os Elementos*,
    de Euclides (VIII, livro I indicado), e os *Fastos*, de Ovídio (IX)
    (`d-greco-ciencia-opcoes`, opção B). As duas comédias de Aristófanes
    ficaram fora (`d-greco-aristofanes`, opção B).
  - Montesquieu passou à tradução da Editora Unesp (2023); a da Martins
    Fontes fica como alternativa (`d-ed-montesquieu-unesp`).
- **Cartões aplicados (2026-10-31, terceiro lote):**
  - Rousseau passou à edição comentada de Os Pensadores; a Martin Claret
    fica como alternativa (`d-ed-rousseau`).
  - Greco-Romana: Lucrécio (★, movimento X), Políbio I–V e Tácito (★,
    movimento IX) e *Classical Art*, de Beard e Henderson (movimento XII)
    (`d-greco-adler-lucrecio`, `d-greco-romanas-opcoes`,
    `d-greco-material-opcoes`). Greco-Romana: 27 estrelas em 100 obras.
  - Religião: Eusébio, Agostinho (★), Anselmo e Lutero no movimento VI
    (`d-rel-cristianismo-opcoes`) e J. Z. Smith, *To Take Place*, no
    movimento II (`d-rel-eliade`). Religião: 15 estrelas em 39 obras.
  - Religião: hinduísmo, islã e judaísmo entraram no movimento V, um estudo
    e um texto para cada tradição (`d-rel-especificas-opcoes`, opção A).
    Religião: 17 estrelas em 44 obras.
- **Guia do ano (2026-11-02):** página `#/plano`, lida de `plans/2027.yaml`
  (regras em `config/interface-rules.md` §16). Para o plano, entraram oito
  obras sem coleção: Flusser, *Pompeia*, Hadot, Almond, *Piratas no Brasil*,
  Townsend, Matsumoto e Frankopan. Quatro entraram nas coleções pelo cartão `d-plano-colecoes`: Hadot (começo do VI) e Pompeia (IX) em Greco-Romana; Flusser e Almond, complementares, em Religião. Ficam sem veredito, por tradutor não identificado:
  *Pompeia* (só "Maria Cristina"), Townsend, Matsumoto e Frankopan. Campo
  novo nas obras: `period_covered`, a época de que a obra trata.
- **Plano de 2027 refeito (2026-11-23, pedido do Mathews):** só Grécia e Roma,
  mais Frankopan. Ficaram nos mesmos meses Woolf (jan), Plutarco (fev),
  Pompeia (abr), Teogonia (mai), Trabalhos (jun), Hadot (jul) e Frankopan
  (dez). Entraram *1177 a.C.* (mar, exemplar dele), *Odisseia* (ago), *Eneida*
  (set, a comprar: Editora 34, Carlos Alberto Nunes) e *Édipo Rei* e
  *Antígona* (out). Novembro fica livre para começar Frankopan. Saíram Flusser,
  Almond, Piratas no Brasil, Townsend e Matsumoto (continuam na biblioteca).
  Em 2026 ele termina a *Ilíada* e *Mito e Religião* de Vernant; a *Odisseia*
  e o Cline foram para 2027 para aliviar o ano. Fios revistos no mesmo dia
  (interface-rules §16): gênero literário e lugar ou tema em 5+ meses não
  viram fio; tema novo "Guerra de Troia" (marcado em Homero, Eneida, Cline,
  Oresteia e nas tragédias troianas); "Mitos e deuses" virou "Deuses e
  heróis". Em 2027: Impérios, Deuses e heróis, Guerra de Troia, Tirania.
  Em 2026-12-04 entrou *As origens do pensamento grego* (Vernant) em junho,
  junto com *Os Trabalhos e os Dias*, como ponte entre Hesíodo e Hadot.
  Paul Veyne (*Os gregos acreditavam em seus mitos?*) foi considerado e ficou
  de fora, por escolha dele.
- **Aplicativo instalável (2026-11-26, pedido do Mathews):** o site publicado
  tem manifesto, ícones (o mesmo favicon em PNG, gerado por `tools/icons.js`)
  e service worker (`tools/pages.py`). No Chrome do celular, "Instalar app"
  passa a funcionar; abre sem a barra do navegador e funciona sem internet.
- **Abertura do aplicativo (2026-12-05, aprovado pelo Mathews):** o Android
  pinta a abertura com uma cor lisa só; ficou o azul do meio do degradê
  (#093E9C) com o desenho branco no centro, e o ícone da tela inicial é a
  versão "maskable", com o degradê inteiro (tools/icons.js). Para ver a
  mudança no celular, pode ser preciso reinstalar o aplicativo.
- **Woolf pela Cultrix (2026-11-02):** o Mathews escolheu ler a tradução da
  Cultrix (2017, tradutor não confirmado), sabendo que a recomendada é a da
  Oxford. A Cultrix é a `publication_pref` em Greco-Romana; a página da obra
  mostra "Sua escolha" e indica a recomendada (interface-rules §17).
- **Teogonia (2026-11-02):** passou à Hedra, de Christian Werner (2ª ed.
  2025), o mesmo tradutor de *Trabalhos e Dias*. A Iluminuras, de Jaa Torrano,
  fica registrada como edição de estudo, pelo ensaio dele.
- **Lugar e tema das obras (2026-11-03):** listas aprovadas (cartão
  `d-reg-lugar-tema`) e gravadas em `config/lugar-tema.yaml`; campos `places`
  e `themes` nas obras. Os fios do Guia do ano saem dessas marcas. Todas as
  272 obras estão marcadas (o plano de 2027 primeiro, o resto em seguida).
  Obra nova entra já com lugar e tema; o build avisa valor fora da lista.
- **Card de consulta (2026-11-05):** etapa 1 feita (interface-rules §19):
  obras, edições e autores citados abrem um card sem sair da página; substitui
  o painel do Guia do ano. **Etapa 2 em andamento (2026-11-07):** base
  pronta (marcação, glossário em `glossary/`, aviso `check.py --refs`);
  todas as coleções, as obras fora de coleção e os pareceres das edições
  relidos e marcados; `check.py --refs` está em zero. Glossário: 33 pessoas
  e 46 termos. Autores sem datas ficaram assim de propósito quando não havia
  certeza (cerca de 40, quase todos modernos e pouco conhecidos). Etapa 3
  feita em 2026-11-08: comparar edições no card (23 obras com duas edições ou
  mais). **Lacuna vista nessa etapa:** 108 obras têm `original_language` e
  `title_original` como "a pesquisar (§E)", inclusive clássicos gregos e
  latinos; a comparação contorna isso, mas os campos merecem uma rodada de
  pesquisa (perguntar ao Mathews). Próximas etapas combinadas com o Mathews:
  (2) glossário de pessoas de fora da biblioteca e de termos, marcação dos
  nomes no texto com nome completo e "Por que aparece aqui", releitura de
  todos os textos, datas e uma linha de quem é para os autores, e aviso
  automático na conferência; (3) edições lado a lado no card.
- **Fios do Guia do ano (2026-11-08):** regra nova aprovada (interface-rules
  §16): dois primeiros temas de cada obra, temas quase iguais fundidos, sem
  fios de par de obras. Em 2027 (plano de 2026-11-02) ficaram 6 fios (Grécia, Roma, Mesoamérica,
  Mitos e deuses, Impérios, Colonização e conquista). Próximos passos
  possíveis com lugar e tema: usar as marcas no resto do site, ou o mapa
  histórico.
- **Páginas em caixas (2026-12-03, aprovado pelo Mathews):** numa caixa com
  vários livros físicos, cada livro traz as próprias páginas
  (`contains[].pages`) e o build calcula o total. A página da edição mostra o
  total e cada livro; o Guia do ano conta só o livro do mês. Feito no Box
  Homero (Ilíada 720, Odisseia 576). A caixa Grandes obras de Shakespeare
  (Nova Fronteira) tem só o total (1664); falta o número por livro.
- **Siedentop, *Inventing the Individual* (2026-12-20, sugestão e aprovação
  do Mathews):** entrou em Política, fim do movimento III (complementar,
  ponte para o IV), em inglês (sem tradução em português encontrada), edição
  Belknap 2017; Penguin 2015 comparada e preterida (mesmo texto). Relação de
  tradição oposta com *Entre a Honra e o Nada* (Julio Lobo) e complementar
  com Charles Taylor. Glossário ganhou Paulo de Tarso e Guilherme de Ockham.
- **Henrich, *The WEIRDest People in the World* (2026-12-20, sugestão e
  aprovação do Mathews):** entrou em Cultura, movimento I, logo depois de
  Weber; edição Picador 2021 (brochura), comparada com a capa dura da FSG
  2020 (mesmo texto). Relações com Weber (resposta), Siedentop e Lobo
  (complementares); tensão nova na Cultura: Weber × Henrich.
- **Dependências de leitura (2026-12-22, classificação aprovada pelo
  Mathews):** levantamento em `review/dependencias-de-leitura.md`: 10
  dependências, o resto preparação, leitura conjunta ou descarte, e 5
  registros a corrigir. Passo 2 aprovado e aplicado: a ordem vive na obra
  (dependência ou preparação), as coleções herdam o "requer" e o build
  avisa. Passo 3 aprovado e publicado: "Precisa ter lido" e
  "Ajuda ter lido" em toda a interface (interface-rules §20).
- **Conversas (2026-12-22, aprovadas pelo Mathews):** tela nova (§21),
  dados em `conversations/`. Aprovadas: o indivíduo, Igreja e Estado
  ("Quem manda: a Igreja ou o Estado?") "Quem controla o passado controla o
  futuro: palavras, narrativas e poder", "Depois de Deus: o que mantém uma
  cultura de pé?", "Do caos ao cosmos: como os antigos explicavam a origem do
  mundo", "Como uma república morre?" e "Não são as coisas que nos perturbam,
  mas o que pensamos delas: o estoicismo e outros caminhos" , "Por que Atenas
  condenou Sócrates?" , "Gosto se discute? A estética, dos gregos ao Brasil" e "Para que serve a
  educação? A filosofia da educação, dos gregos aos dias de hoje" e
  "Sobrevivência e autossuficiência: viver da própria terra e das próprias
  mãos". O título e a
  frase de apoio ficam em campos separados (question e subtitle); o visual
  disso fica para o ajuste geral da interface. Títulos podem ser
  pergunta ou frase com subtítulo, e dizem o que as obras de fato discutem. As próximas serão propostas uma a uma. Junto veio a preparação para o ajuste geral do
  visual, que o Mathews fará depois: os estilos estão em
  `tools/ui.styles.css`, o mapa em `docs/interface.md`, e `tools/smoke.js`
  percorre todas as telas (também no GitHub). Falta passar as ~100 cores
  escritas direto para variáveis: é a primeira tarefa do ajuste geral.
- **Pendência a lembrar (pedido do Mathews, 2026-11-02): o mapa histórico
  da biblioteca.** Um eixo do tempo com todas as obras, posicionadas pela
  época de que tratam, com filtros por coleção, tipo (fonte ou estudo), lido
  e plano do ano. Depende de preencher `period_covered` nas cerca de 270
  obras. Lembrar o Mathews quando outras pendências fecharem.
- **Ideia para depois (pedido do Mathews, 2026-10-31):** obras sobre os
  conflitos atuais do islã e a geopolítica (islamismo político, jihadismo,
  Primavera Árabe, Estado Islâmico), provavelmente em Política, e não em
  Religião. Só em português. Não pesquisar antes de ele pedir.
- **Bacantes:** em 2026-10-27 o Teatro completo VI (Editora 34) ainda estava
  só em pré-venda, embora com data de 26/10. A Odysseus continua registrada
  até ele estar à venda.
- **Romances do movimento X: edições registradas em 2026-10-09** (Etapa 1).
  O caso difícil, Koestler, foi resolvido: a Sétimo Selo publicou em 2022
  *Escuridão ao meio-dia*, traduzida do manuscrito alemão redescoberto — não
  da versão inglesa de Daphne Hardy. Zamiátin e Huxley ficaram em cartão
  (`d-ed-zamiatin`, `d-ed-huxley`).
- **Lista original de Política ausente do repositório.** A coleção declara
  `archived_at: sources/lists/politica-formacao-geral.md`, mas o arquivo não
  foi enviado na migração (só as listas de Greco-Romana e Religião estão em
  `sources/lists/`). As `edition_pref` marcadas `by: voce` em Política não
  podem, por isso, ser conferidas contra o texto original. Se o Mathews tiver
  a lista, ela deve ser arquivada nesse caminho.
- **Relações ainda não escritas** para `dostoievski--besy`, `zamiatin--my` e
  `orwell--animal-farm`: nenhuma parceira defensável encontrada. Ausência
  honesta, não esquecimento.
- **Decidido em 2026-10-05:** Educação admite a ciência da aprendizagem
  (opção A de `d-edu-ciencia-aprendizagem`). Dehaene e Brown, Roediger e
  McDaniel entraram no movimento VIII novo. Ver `review/education.md` §11.
- **Classificação `work_type`: resolvida em 2026-10-14.** As 230 obras foram
  classificadas nos seis tipos de Adler (`config/vocabularies.yaml`).
- **Cinco conclusões `stale`** de revalidação (três em Educação, uma em
  Cultura, uma em Greco-Romana): a biblioteca mudou e parte da evidência
  deixou de valer. Nenhuma foi reexaminada.
- **ISBN do Dehaene não resolvido**: existem dois números válidos para a edição
  brasileira, `978-65-5541-165-2` e `978-65-5541-166-9`. O registro adotou o
  primeiro, que é o do objeto em papel nas livrarias, e guardou o outro.

---

## Decisões da migração para o Git — 2026-10-02

| decisão | quem | o quê |
|---|---|---|
| Repositório **público** | Mathews | Sabendo que o site do Pages é público na internet em qualquer plano fora do Enterprise Cloud, e que isso torna públicas também as fichas, a prosa de revisão e o estado pessoal |
| Capas **embutidas** no site | Mathews | As 118 capas continuam na interface publicada, como identificação bibliográfica |
| `_generated/` **fora** do repositório | claude, proposto | Derivado; versioná-lo somaria ~26 MB ao histórico por build |
| `Claude outputs/` fora, **sem apagar** | claude, proposto | Variante de interface nunca declarada canônica. Fica no disco à espera de decisão |
| Sem arquivo de licença | claude, proposto | Repositório público sem licença significa todos os direitos reservados, que é a postura certa enquanto houver 118 capas de terceiros embutidas |

---

## Frase de direitos das capas — corrigida em 2026-10-09

Os 118 registros que diziam "uso em acervo pessoal privado" em
`cover.rights_note`, mais o modelo `_TEMPLATE.md`, passaram a dizer
"Imagem de capa usada como identificação bibliográfica da edição." As capas
novas já entram com essa frase.

---

## Modo livraria — pendência para depois (pedido do Mathews, 2026-12-27)

Não começar agora. A ordem combinada:

1. Terminar as etapas do visual escuro e dourado (as cinco etapas foram
   juntadas até 2026-12-27; falta só o que ele pedir de ajuste).
2. Voltar à análise das listas e à criação de conversas.
3. Só depois construir o modo livraria.

O que ficou combinado:

1. **Leitura do código de barras** no celular (Android, pelo navegador). A
   biblioteca responde uma de três coisas:
   - "é a edição escolhida";
   - "é outra edição já avaliada", com o motivo de não ser a preferida;
   - "esta edição não está registrada".
2. **Registro automático de preços da Amazon** para as edições que já têm
   link de compra.
   - A tarefa anota o preço com a data e calcula a média dos últimos 6 meses.
   - A página da obra mostra: "Amazon: R$ X hoje · média dos últimos 6 meses:
     R$ Y".
   - A consulta à Amazon é só leitura: nada de carrinho, lista ou conta.
   - Sites externos de histórico de preço não entram.
3. **Aviso de promoção** quando o preço cair bem abaixo da média ou chegar ao
   menor já visto.
   - O critério é escolha dele: perguntar antes de construir.
   - Aparece um bloco "Em promoção" no Início.
   - Chega uma notificação do próprio aplicativo Bibliotheca no Android, com
     o nome e o ícone dele.
   - A verificar: quem envia o aviso (provavelmente a mesma tarefa automática
     dos preços).
4. **"Vistos na livraria".** Depois de ler o código de barras, se a edição não
   estiver registrada, o botão "Guardar para avaliar" guarda:
   - o ISBN e a data;
   - opcionalmente, o preço da loja;
   - opcionalmente, uma nota ditada pelo teclado;
   - opcionalmente, uma foto da página de créditos.

   A lista chega por "Gravar na pasta" ou pelo compartilhamento do Android.
   - Cada item é avaliado pelas regras de edição (§F), e o resultado é
     registrado como texto.
   - Depois disso, as fotos e os itens avaliados são apagados sozinhos do
     celular.
   - A biblioteca não guarda as fotos.

---

## O próximo passo

A migração para o GitHub está feita e o site publica pelo Actions. O cartão
`d-edu-ciencia-aprendizagem` foi decidido em 2026-10-05. Na fila de curadoria,
o próximo item estrutural é o cartão `d-reg-proposito-movimento`; a
classificação `work_type` de Hirsch, Dehaene e Brown, Roediger e McDaniel
continua devida.
