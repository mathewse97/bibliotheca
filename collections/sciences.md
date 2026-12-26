---
id: sciences
image:                      # escultura do cartão — interface-rules.md §5
  file: "images/collections/sciences.webp"
  subject: "Busto tradicional de Arquimedes"
  position: "28%"
  supplied_by: mathews
  chosen_by: voce             # escolha dele, 2026-12-25 (review/referencias-visuais-2026-12-24.md)
  added: 2026-12-26
title_pt: "Ciências"
title_by: claude
title_approved_by: voce
question: "O que a ciência sabe sobre o universo e a Terra, e como chegou a
           saber?"
question_by: claude
question_status: aprovada
question_approved_by: voce
question_approved_on: 2026-12-23
source:
  origin: pedido-seu
  created: 2026-12-23
  note: "Criada por decisão do Mathews em 2026-12-23, a partir da triagem de
         livros de ciências e física. Ver review/sciences.md."
sequence_kind: thematic

provisional:
  inferred_by_claude: [inclusion_criteria, scope_map, sequence,
                       movement.purpose, role, demand, why_here]
  authored_by_you: []
  approved_by_you: [title_pt, question, membership, movement.titles]
  pending_confirmation: true
  see: review/sciences.md

inclusion_criteria:
  by: claude
  status: proposta
  criteria:
    - "Obras que explicam o que a ciência sabe, por cientistas ou bons
       divulgadores, e manuais para estudar a fundo."
    - "A base escolar entra para revisar os fundamentos e para ler com os
       filhos."
    - "Literatura entra como ilustração, com essa função dita, e é rara."
  out_of_scope:
    - "A filosofia da ciência (o que é a ciência e como ela muda): está na
       coleção Filosofia."
    - "Medicina e saúde prática: estão em Sobrevivência."

scope_map:
  by: claude
  map_status: proposta
  regions:
    - {id: matematica, coverage: thin, pursuit: open,
       held_by: [workman--big-fat-notebook-math, mlodinow--the-drunkards-walk],
       note: "A linguagem das ciências."}
    - {id: fisica, coverage: covered, pursuit: open,
       held_by: [workman--big-fat-notebook-science, feynman--six-easy-pieces, greene--the-fabric-of-the-cosmos, greene--the-elegant-universe],
       note: "Matéria, energia, espaço e tempo."}
    - {id: quimica, coverage: thin, pursuit: open,
       held_by: [workman--big-fat-notebook-chemistry, kean--the-disappearing-spoon, levi--il-sistema-periodico],
       note: "Os elementos e as suas transformações."}
    - {id: cosmo, coverage: covered, pursuit: open,
       held_by: [hawking--a-brief-history-of-time, chaisson-mcmillan--astronomy-today, ridpath-tirion--stars-and-planets],
       note: "Astronomia e cosmologia."}
    - {id: terra, coverage: thin, pursuit: open,
       held_by: [teixeira-toledo--decifrando-a-terra],
       note: "Geologia."}
    - {id: vida, coverage: covered, pursuit: open,
       held_by: [workman--big-fat-notebook-biology, darwin--on-the-origin-of-species, dawkins--the-selfish-gene, mukherjee--the-gene],
       note: "Evolução e genética."}
    - {id: acaso, coverage: thin, pursuit: open,
       held_by: [mlodinow--the-drunkards-walk],
       note: "Probabilidade e acaso."}
    - {id: sentido, coverage: covered, pursuit: open,
       held_by: [hawking--brief-answers-to-the-big-questions, sagan--the-varieties-of-scientific-experience],
       note: "O que a ciência tem a dizer sobre o sentido e sobre Deus."}

excluded:
  - work: null
    title: "Astronomy for Dummies; Stephen Hawking, O Universo numa Casca de
            Noz; Brian Greene, A Realidade Oculta e Até o Fim do Tempo"
    decided_by: voce
    date: 2026-12-23
    reason: "Repetem obras que já estão na coleção ou são mais especulativas.
             Ficam de fora por decisão do Mathews."

sequence:

  - movement: "I. As bases"
    purpose: "Os fundamentos de cada ciência, no nível escolar, para revisar antes de ir mais fundo, e para ler com os filhos."
    purpose_by: claude
    regions: [fisica, quimica, vida, matematica]

  - work: workman--big-fat-notebook-science
    role: supplementary
    demand: leve
    why_here: "O essencial das ciências num só caderno: método, matéria, energia, Terra, espaço e vida."
    why_here_by: claude
    publication_pref: pub--sextante--o-grande-livro-de-ciencias--2019

  - work: workman--big-fat-notebook-math
    role: supplementary
    demand: leve
    why_here: "A matemática é a linguagem das outras ciências; aqui, o que é preciso dominar dela."
    why_here_by: claude
    publication_pref: pub--sextante--o-grande-livro-de-matematica--2022

  - work: workman--big-fat-notebook-chemistry
    role: supplementary
    demand: leve
    why_here: "Átomos, tabela periódica e reações: a base do movimento III."
    why_here_by: claude
    publication_pref: pub--sextante--o-grande-livro-de-quimica--2023

  - work: workman--big-fat-notebook-biology
    role: supplementary
    demand: leve
    why_here: "Célula, genética e evolução: a base do movimento VI."
    why_here_by: claude
    publication_pref: pub--sextante--o-grande-livro-de-biologia--2025

  - work: thenorio-mateus--manual-do-mundo-50-experimentos
    role: supplementary
    demand: leve
    why_here: "A ciência feita com as mãos: experimentos de casa, cada um com a explicação."
    why_here_by: claude
    publication_pref: pub--sextante--manual-do-mundo-50-experimentos--2021

  - movement: "II. A matéria, o espaço e o tempo"
    purpose: "O que a física sabe de mais fundamental: os átomos, a energia, o espaço, o tempo, e a fronteira onde a física ainda procura."
    purpose_by: claude
    regions: [fisica]

  - work: feynman--six-easy-pieces
    role: foundational
    demand: moderado
    why_here: "A porta de entrada da física, pelo maior professor de física do século XX."
    why_here_by: claude
    publication_pref: pub--basic-books--six-easy-pieces--2011

  - work: greene--the-fabric-of-the-cosmos
    role: primary-source
    demand: moderado
    why_here: "O que a física descobriu sobre o espaço e o tempo, da relatividade à mecânica quântica."
    why_here_by: claude
    publication_pref: pub--companhia-das-letras--o-tecido-do-cosmo--2005

  - work: greene--the-elegant-universe
    role: supplementary
    demand: moderado
    why_here: "A fronteira: a teoria das cordas como tentativa de unir toda a física."
    why_here_by: claude
    publication_pref: pub--companhia-das-letras--o-universo-elegante--2001

  - movement: "III. Os elementos"
    purpose: "Como a matéria se organiza: a tabela periódica, a sua história e a vida de quem trabalha com ela."
    purpose_by: claude
    regions: [quimica]

  - work: kean--the-disappearing-spoon
    role: primary-source
    demand: leve
    why_here: "A história da tabela periódica, elemento por elemento."
    why_here_by: claude
    publication_pref: pub--back-bay--the-disappearing-spoon--2011

  - work: levi--il-sistema-periodico
    role: literary-treatment
    demand: leve
    why_here: "Literatura que ilumina a ciência: a vida de um químico contada pelos elementos."
    why_here_by: claude
    publication_pref: pub--companhia-das-letras--a-tabela-periodica--2025

  - movement: "IV. O cosmo"
    purpose: "O universo: como começou, como é, e como observá-lo."
    purpose_by: claude
    regions: [cosmo]

  - work: hawking--a-brief-history-of-time
    role: foundational
    demand: moderado
    why_here: "O clássico da cosmologia para leigos: do Big Bang aos buracos negros."
    why_here_by: claude
    publication_pref: pub--intrinseca--uma-breve-historia-do-tempo--2015

  - work: chaisson-mcmillan--astronomy-today
    role: reference
    demand: denso
    why_here: "O manual de astronomia, para estudar a fundo."
    why_here_by: claude
    publication_pref: pub--pearson--astronomy-today--2017

  - work: ridpath-tirion--stars-and-planets
    role: reference
    demand: leve
    why_here: "Para olhar o céu de verdade: constelações, planetas e mapas."
    why_here_by: claude
    publication_pref: pub--princeton--stars-and-planets--2017

  - movement: "V. A Terra"
    purpose: "O planeta por dentro e por fora: a sua estrutura, os seus materiais e o tempo geológico."
    purpose_by: claude
    regions: [terra]

  - work: teixeira-toledo--decifrando-a-terra
    role: reference
    demand: moderado
    why_here: "O manual brasileiro de geologia."
    why_here_by: claude
    publication_pref: pub--companhia-editora-nacional--decifrando-a-terra--2007

  - movement: "VI. A vida"
    purpose: "Como surgem as espécies e como a herança passa de geração a geração."
    purpose_by: claude
    regions: [vida]

  - work: darwin--on-the-origin-of-species
    role: foundational
    demand: denso
    why_here: "A obra central da biologia: a evolução por seleção natural."
    why_here_by: claude
    publication_pref: pub--penguin-companhia--a-origem-das-especies--2024

  - work: dawkins--the-selfish-gene
    role: primary-source
    demand: moderado
    why_here: "A evolução vista a partir do gene."
    why_here_by: claude
    publication_pref: pub--companhia-das-letras--o-gene-egoista--2007

  - work: mukherjee--the-gene
    role: supplementary
    demand: leve
    why_here: "A história da genética, de Mendel à edição de genes."
    why_here_by: claude
    publication_pref: pub--companhia-das-letras--o-gene--2016

  - movement: "VII. O acaso e as grandes perguntas"
    purpose: "O acaso, que está em toda ciência, e o que a ciência tem a dizer sobre o sentido e sobre Deus."
    purpose_by: claude
    regions: [acaso, sentido]

  - work: mlodinow--the-drunkards-walk
    role: supplementary
    demand: leve
    why_here: "O acaso e a probabilidade, que estão em toda ciência."
    why_here_by: claude
    publication_pref: pub--zahar--o-andar-do-bebado--2018

  - work: hawking--brief-answers-to-the-big-questions
    role: supplementary
    demand: leve
    why_here: "O que um cientista pensa sobre Deus, o futuro e a humanidade."
    why_here_by: claude
    publication_pref: pub--intrinseca--breves-respostas-para-grandes-questoes--2018

  - work: sagan--the-varieties-of-scientific-experience
    role: supplementary
    demand: moderado
    why_here: "A ciência diante da ideia de Deus: o fecho da coleção."
    why_here_by: claude
    publication_pref: pub--companhia-das-letras--variedades-da-experiencia-cientifica--2008

updated: 2026-12-23
---
