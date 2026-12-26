---
id: philosophy
image:                      # escultura do cartão — interface-rules.md §5
  file: "images/collections/philosophy.webp"
  subject: "Busto de Sócrates (cópia romana)"
  position: "25%"
  supplied_by: claude
  chosen_by: voce             # escolha dele, 2026-12-25 (review/referencias-visuais-2026-12-24.md)
  added: 2026-12-26
title_pt: "Filosofia"
title_by: claude
title_approved_by: voce
question: "O que a filosofia pergunta, e como os filósofos, de época em época,
           responderam uns aos outros?"
question_by: claude
question_status: aprovada
question_approved_by: voce
question_approved_on: 2026-12-23
source:
  origin: pedido-seu
  created: 2026-12-23
  note: "Criada por decisão do Mathews em 2026-12-23, que quer uma coleção de
         Filosofia 'bem completa'. A filosofia já entrava nas outras coleções
         quando servia a outra pergunta; esta reúne as perguntas próprias da
         filosofia. Ver review/philosophy.md."
sequence_kind: chronological

provisional:
  inferred_by_claude: [inclusion_criteria, scope_map, sequence,
                       movement.purpose, role, demand,
                       why_here]
  authored_by_you: []
  approved_by_you: [title_pt, question, membership, movement.titles]
  pending_confirmation: true
  see: review/philosophy.md

inclusion_criteria:
  by: claude
  status: aprovada
  criteria:
    - "De cada filósofo, a obra central e a porta de entrada. Outras obras
       entram quando o Mathews quer lê-las."
    - "Ensaios e diálogos entram como fonte, mesmo com forma literária.
       Romances entram como ilustração, com essa função dita, e são
       pouquíssimos: só os que discutem uma ideia filosófica por dentro e que
       o Mathews quer ler."
    - "Uma obra pode estar também em outra coleção; nada sai de onde está."
  out_of_scope:
    - "A filosofia política: está na coleção Política."
    - "Estética e filosofia da religião reunidas por tema: estão em Cultura e
       Religião. Aqui ficam só as obras que fazem parte do percurso da
       filosofia."
    - "Os estoicos, os epicuristas e Lucrécio: estão em Greco-Romana e na
       conversa sobre o estoicismo."

scope_map:
  by: claude
  map_status: proposta
  regions:
    - {id: metafisica, coverage: covered, pursuit: open,
       held_by: [aristoteles--ta-meta-ta-physika, platao--phaidon, plotino--enneades, aquino--de-ente-et-essentia, espinosa--ethica, leibniz--monadologie, hegel--phaenomenologie-des-geistes, heidegger--sein-und-zeit],
       note: "O que existe: ser, substância, Deus, alma."}
    - {id: conhecimento, coverage: covered, pursuit: open,
       held_by: [platao--menon, descartes--meditationes-de-prima-philosophia, locke--essay-concerning-human-understanding, hume--enquiry-concerning-human-understanding, kant--kritik-der-reinen-vernunft, russell--the-problems-of-philosophy, husserl--cartesianische-meditationen],
       note: "O que se pode conhecer, e como."}
    - {id: logica-linguagem, coverage: thin, pursuit: open,
       held_by: [wittgenstein--tractatus-logico-philosophicus, wittgenstein--philosophische-untersuchungen],
       note: "O que a linguagem diz e como se raciocina."}
    - {id: mente, coverage: covered, pursuit: open,
       held_by: [aristoteles--peri-psyches, descartes--meditationes-de-prima-philosophia, leclerc--uma-introducao-a-filosofia-da-mente],
       note: "O que é a mente e como se relaciona com o corpo."}
    - {id: ciencia, coverage: covered, pursuit: open,
       held_by: [bacon--novum-organum, popper--logik-der-forschung, popper--objective-knowledge, fleck--entstehung-und-entwicklung-einer-wissenschaftlichen-tatsache, nogueira--ludwik-fleck-e-o-circulo-de-viena, kuhn--the-structure-of-scientific-revolutions],
       note: "O que é a ciência e como ela muda."}
    - {id: moral, coverage: covered, pursuit: open,
       held_by: [aristoteles--ethika-nikomacheia, boecio--de-consolatione-philosophiae, kant--grundlegung-zur-metaphysik-der-sitten, kant--kritik-der-praktischen-vernunft, kant--metaphysik-der-sitten, kierkegaard--enten-eller, mill--utilitarianism, nietzsche--jenseits-von-gut-und-boese, camus--le-mythe-de-sisyphe, sartre--lexistentialisme-est-un-humanisme],
       note: "Como agir e como viver."}
    - {id: estetica, coverage: thin, pursuit: open,
       held_by: [kant--kritik-der-urteilskraft],
       note: "O belo e o gosto. A coleção Cultura reúne a estética; aqui fica só a terceira Crítica, que fecha o sistema de Kant."}
    - {id: religiao, coverage: covered, pursuit: open,
       held_by: [anselmo--proslogion, aquino--summa-theologiae, pascal--pensees, kierkegaard--frygt-og-baeven],
       note: "Deus diante da razão. A coleção Religião reúne a filosofia da religião; aqui ficam as obras em que a pergunta por Deus é parte da filosofia."}
    - {id: politica, coverage: absent, pursuit: not-pursued,
       held_by: [],
       note: "A filosofia política está na coleção Política, inclusive Platão, Aristóteles, Locke e Kant. Não se repete aqui."}

excluded:
  - work: null
    title: "Opcionais da proposta: Sexto Empírico, Maimônides, Averróis,
            Guilherme de Ockham, Berkeley, Montaigne, Gilbert Ryle, Thomas
            Nagel e Simone Weil"
    decided_by: voce
    date: 2026-12-23
    reason: "Ficam de fora por enquanto, por decisão do Mathews. Podem entrar
             quando ele quiser."
  - work: null
    title: "Os Irmãos Karamázov, de Fiódor Dostoiévski"
    decided_by: voce
    date: 2026-12-23
    reason: "Ilustração possível do problema do mal e da liberdade. O Mathews
             ainda não decidiu se quer ler; acrescenta quando quiser."

sequence:

  - movement: "I. Propedêutica"
    purpose: "Um panorama antes das fontes: o que a filosofia pergunta e como os filósofos se sucedem."
    purpose_by: claude
    regions: [metafisica, conhecimento, moral]

  - work: warburton--a-little-history-of-philosophy
    role: supplementary
    demand: leve
    why_here: "O panorama da filosofia em capítulos curtos, de [[pessoa:socrates|Sócrates]] ao século XX: o mapa antes da viagem."
    why_here_by: claude

  - work: russell--the-problems-of-philosophy
    role: supplementary
    demand: leve
    why_here: "Os problemas do conhecimento apresentados por um grande filósofo, em linguagem simples, e uma defesa do valor da filosofia."
    why_here_by: claude

  - work: hadot--quest-ce-que-la-philosophie-antique
    role: supplementary
    demand: moderado
    why_here: "A filosofia como modo de vida, e não só como teoria: o modo de ler que os antigos esperavam."
    why_here_by: claude

  - movement: "II. Do mito ao logos: a Antiguidade"
    purpose: "As perguntas que toda a filosofia posterior retoma, nos pré-socráticos, em [[pessoa:platao|Platão]], em [[pessoa:aristoteles|Aristóteles]] e em [[pessoa:plotino|Plotino]]."
    purpose_by: claude
    regions: [metafisica, conhecimento, mente, moral]

  - work: kirk-raven-schofield--the-presocratic-philosophers
    role: primary-source
    demand: exigente
    why_here: "Os fragmentos dos primeiros filósofos, com tradução e comentário: a passagem do mito à explicação racional do mundo."
    why_here_by: claude

  - work: platao--apologia-sokratous
    role: primary-source
    demand: leve
    why_here: "[[pessoa:socrates|Sócrates]] diante do tribunal: a vida examinada como tarefa da filosofia."
    why_here_by: claude

  - work: platao--menon
    role: primary-source
    demand: leve
    why_here: "O diálogo curto sobre o que é conhecer: a porta de entrada para a pergunta do conhecimento."
    why_here_by: claude
    publication_pref: pub--loyola--menon--2001

  - work: platao--phaidon
    role: primary-source
    demand: moderado
    why_here: "A alma, a morte e as Formas: a metafísica de Platão no último dia de [[pessoa:socrates|Sócrates]]."
    why_here_by: claude

  - work: platao--symposion
    role: primary-source
    demand: leve
    why_here: "O amor como caminho da beleza dos corpos até a Beleza em si."
    why_here_by: claude

  - work: platao--politeia
    role: foundational
    demand: exigente
    why_here: "A obra central de Platão: justiça, alma, conhecimento e a alegoria da caverna."
    why_here_by: claude

  - work: aristoteles--ta-meta-ta-physika
    role: foundational
    demand: exigente
    why_here: "A ciência do ser enquanto ser: o texto que deu nome à metafísica."
    why_here_by: claude

  - work: aristoteles--peri-psyches
    role: primary-source
    demand: exigente
    why_here: "A alma como forma do corpo vivo: o começo da filosofia da mente."
    why_here_by: claude
    publication_pref: pub--wmf-martins-fontes--sobre-a-alma--2013

  - work: aristoteles--ethika-nikomacheia
    role: foundational
    demand: moderado
    why_here: "A felicidade como atividade conforme a virtude: a ética que a Idade Média e a ética das virtudes de hoje retomam."
    why_here_by: claude

  - work: plotino--enneades
    role: primary-source
    demand: exigente
    why_here: "[[pessoa:platao|Platão]] relido como caminho de volta ao Uno: a ponte entre a Antiguidade e a Idade Média."
    why_here_by: claude
    publication_pref: pub--penguin--the-enneads--1991

  - movement: "III. A fé que busca entender: a Idade Média"
    purpose: "Como pensadores cristãos retomam [[pessoa:platao|Platão]] e [[pessoa:aristoteles|Aristóteles]] para pensar Deus, o ser e o homem."
    purpose_by: claude
    regions: [metafisica, conhecimento, moral, religiao]

  - work: agostinho--confessiones
    role: foundational
    demand: moderado
    why_here: "A interioridade, a memória e o tempo: [[pessoa:platao|Platão]] e [[pessoa:plotino|Plotino]] lidos por um cristão que conta a própria conversão."
    why_here_by: claude
    publication_pref: pub--penguin-companhia--confissoes--2017

  - work: boecio--de-consolatione-philosophiae
    role: primary-source
    demand: moderado
    why_here: "A Filosofia consola um condenado: fortuna, felicidade e liberdade diante da presciência de Deus."
    why_here_by: claude
    publication_pref: pub--wmf-martins-fontes--a-consolacao-da-filosofia--2023

  - work: anselmo--proslogion
    role: primary-source
    demand: moderado
    why_here: "A prova ontológica da existência de Deus, que [[pessoa:descartes|René Descartes]] retoma e [[pessoa:kant|Immanuel Kant]] critica."
    why_here_by: claude

  - work: aquino--de-ente-et-essentia
    role: primary-source
    demand: exigente
    why_here: "A gramática da metafísica medieval e a distinção entre essência e existência."
    why_here_by: claude
    publication_pref: pub--vozes--o-ente-e-a-essencia--2014

  - work: aquino--summa-theologiae
    role: foundational
    demand: exigente
    why_here: "[[pessoa:aristoteles|Aristóteles]] e a fé cristã reconciliados: as cinco vias, a felicidade e as virtudes."
    why_here_by: claude
    publication_pref: pub--loyola--suma-teologica-vol-1--2001

  - movement: "IV. A dúvida e o método: a Modernidade"
    purpose: "Do método de [[pessoa:descartes|René Descartes]] à dúvida de [[pessoa:hume|David Hume]]: racionalistas e empiristas discutem a origem e os limites do conhecimento."
    purpose_by: claude
    regions: [metafisica, conhecimento, ciencia, mente]

  - work: bacon--novum-organum
    role: primary-source
    demand: moderado
    why_here: "O método experimental contra a lógica de [[pessoa:aristoteles|Aristóteles]], e os ídolos que enganam a mente."
    why_here_by: claude
    publication_pref: pub--nova-cultural--bacon-os-pensadores--1997

  - work: descartes--discours-de-la-methode
    role: primary-source
    demand: leve
    why_here: "A porta de entrada para Descartes: o método e o 'penso, logo existo', em poucas páginas."
    why_here_by: claude
    publication_pref: pub--unesp--discurso-do-metodo-e-ensaios--2018

  - work: descartes--meditationes-de-prima-philosophia
    role: foundational
    demand: moderado
    why_here: "A dúvida radical e o 'eu penso': o ponto de partida da filosofia moderna."
    why_here_by: claude
    publication_pref: pub--unicamp--meditacoes-sobre-filosofia-primeira--2004

  - work: pascal--pensees
    role: primary-source
    demand: moderado
    why_here: "Os limites da razão e a condição humana, contra a confiança de [[pessoa:descartes|René Descartes]]."
    why_here_by: claude
    publication_pref: pub--martins-fontes--pensamentos--2000

  - work: espinosa--ethica
    role: foundational
    demand: exigente
    why_here: "Deus ou a Natureza, os afetos e a liberdade, demonstrados à maneira dos geômetras."
    why_here_by: claude
    publication_pref: pub--edusp--etica--2015

  - work: leibniz--discours-de-metaphysique
    role: primary-source
    demand: moderado
    why_here: "A metafísica de Leibniz explicada por ele mesmo: a porta de entrada para a Monadologia."
    why_here_by: claude
    publication_pref: pub--wmf-martins-fontes--discurso-de-metafisica-e-correspondencia-com-arnauld--2026

  - work: leibniz--monadologie
    role: foundational
    demand: exigente
    why_here: "O mundo feito de mônadas em harmonia preestabelecida, e o princípio de razão suficiente."
    why_here_by: claude
    publication_pref: pub--vozes--a-monadologia--2026

  - work: locke--essay-concerning-human-understanding
    role: foundational
    demand: exigente
    why_here: "Todo conhecimento vem da experiência: o texto fundador do empirismo."
    why_here_by: claude

  - work: hume--enquiry-concerning-human-understanding
    role: foundational
    demand: moderado
    why_here: "A causalidade como hábito: o argumento que levou [[pessoa:kant|Immanuel Kant]] a escrever a Crítica."
    why_here_by: claude
    publication_pref: pub--unesp--investigacoes-sobre-o-entendimento-humano--2004

  - movement: "V. A revolução copernicana: Kant"
    purpose: "A resposta de [[pessoa:kant|Immanuel Kant]] a [[pessoa:hume|David Hume]] e aos racionalistas, e a moral que ele funda sobre a razão."
    purpose_by: claude
    regions: [conhecimento, moral, estetica]

  - work: kant--prolegomena
    role: primary-source
    demand: moderado
    why_here: "A porta de entrada que o próprio Kant escreveu para a [[obra:kant--kritik-der-reinen-vernunft|Crítica da Razão Pura]]."
    why_here_by: claude
    publication_pref: pub--vozes--prolegomenos--2025

  - work: kant--kritik-der-reinen-vernunft
    role: foundational
    demand: exigente
    why_here: "O que a razão pode conhecer e onde ela ultrapassa os seus limites: a obra central de Kant."
    why_here_by: claude
    publication_pref: pub--vozes--critica-da-razao-pura--2015

  - work: kant--grundlegung-zur-metaphysik-der-sitten
    role: foundational
    demand: exigente
    why_here: "A porta de entrada da moral de Kant: autonomia e imperativo categórico."
    why_here_by: claude

  - work: kant--kritik-der-praktischen-vernunft
    role: primary-source
    demand: exigente
    why_here: "A moral aprofundada: liberdade, bem supremo, Deus e imortalidade como postulados."
    why_here_by: claude
    publication_pref: pub--martins-fontes--critica-da-razao-pratica--2015

  - work: kant--metaphysik-der-sitten
    role: primary-source
    demand: exigente
    why_here: "A moral aplicada ao direito, ao Estado e às virtudes."
    why_here_by: claude
    publication_pref: pub--vozes--metafisica-dos-costumes--2013

  - work: kant--kritik-der-urteilskraft
    role: primary-source
    demand: exigente
    why_here: "O juízo do belo e do sublime, que completa o sistema das três Críticas."
    why_here_by: claude

  - movement: "VI. O sistema e a revolta contra ele: o século XIX"
    purpose: "Depois de [[pessoa:kant|Immanuel Kant]]: o sistema de [[pessoa:hegel|Georg Wilhelm Friedrich Hegel]] e as reações a ele, da vontade de [[pessoa:schopenhauer|Arthur Schopenhauer]] à existência de [[pessoa:kierkegaard|Søren Kierkegaard]], e as morais rivais de [[pessoa:mill|John Stuart Mill]] e [[pessoa:nietzsche|Friedrich Nietzsche]]."
    purpose_by: claude
    regions: [metafisica, moral, religiao]

  - work: hegel--phaenomenologie-des-geistes
    role: foundational
    demand: exigente
    why_here: "O caminho da consciência até o saber absoluto: o sistema contra o qual [[pessoa:kierkegaard|Søren Kierkegaard]] e [[pessoa:marx|Karl Marx]] escrevem."
    why_here_by: claude
    publication_pref: pub--vozes--fenomenologia-do-espirito--2014

  - work: schopenhauer--die-welt-als-wille-und-vorstellung
    role: foundational
    demand: moderado
    why_here: "[[pessoa:kant|Immanuel Kant]] relido: por trás da representação, uma vontade cega que gera sofrimento."
    why_here_by: claude
    publication_pref: pub--unesp--o-mundo-como-vontade-e-como-representacao-tomo-i--2015

  - work: kierkegaard--frygt-og-baeven
    role: primary-source
    demand: moderado
    why_here: "A porta de entrada para Kierkegaard: Abraão e a fé acima da ética."
    why_here_by: claude

  - work: kierkegaard--enten-eller
    role: foundational
    demand: exigente
    why_here: "A escolha entre a vida estética e a ética, deixada ao leitor."
    why_here_by: claude
    publication_pref: pub--relogio-dagua--ou-ou-primeira-parte--2013

  - work: kierkegaard--stadier-paa-livets-vei
    role: primary-source
    demand: exigente
    why_here: "O terceiro estádio, o religioso, depois do estético e do ético."
    why_here_by: claude
    publication_pref: pub--princeton--stages-on-lifes-way--1988

  - work: mill--utilitarianism
    role: primary-source
    demand: leve
    why_here: "A moral das consequências, rival da moral do dever de [[pessoa:kant|Immanuel Kant]]."
    why_here_by: claude

  - work: nietzsche--jenseits-von-gut-und-boese
    role: foundational
    demand: moderado
    why_here: "Os preconceitos dos filósofos e da moral, e a criação de novos valores."
    why_here_by: claude
    publication_pref: pub--companhia-de-bolso--alem-do-bem-e-do-mal--2005

  - work: nietzsche--zur-genealogie-der-moral
    role: primary-source
    demand: moderado
    why_here: "A origem dos valores morais, escrita para esclarecer o [[obra:nietzsche--jenseits-von-gut-und-boese|Além do Bem e do Mal]]."
    why_here_by: claude

  - movement: "VII. A crise das certezas: o século XX"
    purpose: "As grandes linhas do século: a fenomenologia e o existencialismo, a virada para a linguagem, e a filosofia da mente e da ciência."
    purpose_by: claude
    regions: [metafisica, conhecimento, logica-linguagem, mente, ciencia, moral]

  - work: husserl--cartesianische-meditationen
    role: foundational
    demand: exigente
    why_here: "A fenomenologia apresentada pelo próprio fundador, retomando o caminho de [[pessoa:descartes|René Descartes]]."
    why_here_by: claude
    publication_pref: pub--edipro--meditacoes-cartesianas--2019

  - work: heidegger--sein-und-zeit
    role: foundational
    demand: exigente
    why_here: "O ser humano no mundo e diante da morte: a obra que marca o existencialismo."
    why_here_by: claude
    publication_pref: pub--vozes--ser-e-tempo--2012

  - work: sartre--lexistentialisme-est-un-humanisme
    role: primary-source
    demand: leve
    why_here: "O existencialismo resumido por Sartre: a existência precede a essência."
    why_here_by: claude
    publication_pref: pub--vozes--o-existencialismo-e-um-humanismo--2014

  - work: camus--le-mythe-de-sisyphe
    role: foundational
    demand: moderado
    why_here: "O absurdo e a revolta: se a vida não tem um sentido dado, vale a pena vivê-la?"
    why_here_by: claude
    publication_pref: pub--record--o-mito-de-sisifo--2018

  - work: camus--letranger
    role: literary-treatment
    demand: leve
    why_here: "Ilustração: o absurdo do Mito de Sísifo vivido por um personagem."
    why_here_by: claude
    publication_pref: pub--record--o-estrangeiro--1979

  - work: wittgenstein--tractatus-logico-philosophicus
    role: foundational
    demand: exigente
    why_here: "O que a linguagem pode dizer e o que só pode ser mostrado."
    why_here_by: claude
    publication_pref: pub--edusp--tractatus-logico-philosophicus--2017

  - work: wittgenstein--philosophische-untersuchungen
    role: foundational
    demand: exigente
    why_here: "O significado como uso: Wittgenstein refaz o Tractatus."
    why_here_by: claude
    publication_pref: pub--gulbenkian--tratado-logico-filosofico-e-investigacoes-filosoficas--1995

  - work: popper--logik-der-forschung
    role: foundational
    demand: moderado
    why_here: "A falseabilidade como critério da ciência."
    why_here_by: claude
    publication_pref: pub--routledge--the-logic-of-scientific-discovery--2002

  - work: popper--objective-knowledge
    role: primary-source
    demand: moderado
    why_here: "O conhecimento como evolução por eliminação de erros, e os três mundos."
    why_here_by: claude
    publication_pref: pub--vozes--conhecimento-objetivo--2022

  - work: fleck--entstehung-und-entwicklung-einer-wissenschaftlichen-tatsache
    role: supplementary
    demand: moderado
    why_here: "O fato científico como produto de um coletivo de pensamento: a ideia que [[pessoa:kuhn|Thomas S. Kuhn]] reconheceu como precursora da dele."
    why_here_by: claude
    publication_pref: pub--fabrefactum--genese-e-desenvolvimento-de-um-fato-cientifico--2010

  - work: nogueira--ludwik-fleck-e-o-circulo-de-viena
    role: supplementary
    demand: leve
    why_here: "Situa [[pessoa:fleck|Ludwik Fleck]] diante do Círculo de Viena, o ambiente contra o qual [[pessoa:popper|Karl Popper]] também escreve."
    why_here_by: claude
    publication_pref: pub--appris--ludwik-fleck-e-o-circulo-de-viena--2021

  - work: kuhn--the-structure-of-scientific-revolutions
    role: critical-response
    demand: moderado
    why_here: "Paradigmas e revoluções: a resposta de Kuhn a [[pessoa:popper|Karl Popper]], a partir da história da ciência."
    why_here_by: claude
    publication_pref: pub--perspectiva--a-estrutura-das-revolucoes-cientificas--2020

  - work: leclerc--uma-introducao-a-filosofia-da-mente
    role: supplementary
    demand: moderado
    why_here: "Os problemas da filosofia da mente apresentados por um filósofo que ensina no Brasil."
    why_here_by: claude

updated: 2026-12-23
---

## Por que esta ordem

A coleção segue as épocas, porque a filosofia é uma conversa: a Idade Média
responde a Platão e Aristóteles, Kant responde a Hume, Kierkegaard e Marx
respondem a Hegel, Kuhn responde a Popper. Dentro de cada época, a porta de
entrada vem antes da obra central. Os ramos da filosofia (metafísica,
conhecimento, linguagem, mente, ciência, moral) estão no mapa da coleção,
que diz que obra cobre cada um.

## Avaliação curatorial

Ver `review/philosophy.md`.
