---
id: initiation
image:                      # escultura do cartão — interface-rules.md §5
  file: "images/collections/initiation.webp"
  subject: "Hermes com o menino Dioniso, de Praxíteles, Olímpia"
  position: "20%"
  supplied_by: claude
  chosen_by: voce             # escolha dele, 2026-12-25 (review/referencias-visuais-2026-12-24.md)
  added: 2026-12-26
title_pt: "Iniciação"
title_by: claude
title_approved_by: voce
question: "Por onde começar a conhecer o mundo, as ciências, os números e a
           história?"
question_by: claude
question_status: aprovada
question_approved_by: voce
question_approved_on: 2026-12-23
source:
  origin: pedido-seu
  created: 2026-12-23
  note: "Criada por decisão do Mathews em 2026-12-23: os livros do Manual do
         Mundo, para ele e para os filhos. Os grandes livros de ciências e os
         50 Experimentos estão também na base da coleção Ciências. Ver
         review/initiation.md."
sequence_kind: thematic

provisional:
  inferred_by_claude: [inclusion_criteria, scope_map, sequence,
                       movement.purpose, role, demand, why_here]
  authored_by_you: []
  approved_by_you: [title_pt, question, membership, movement.titles]
  pending_confirmation: true
  see: review/initiation.md

inclusion_criteria:
  by: claude
  status: proposta
  criteria:
    - "Livros de iniciação para ler, sozinho ou com os filhos: os do Manual do
       Mundo e os que servem ao mesmo fim."
  out_of_scope:
    - "Cadernos para escrever dentro (caligrafia, atividades): ficam fora da
       Bibliotheca por enquanto, por decisão do Mathews."

scope_map:
  by: claude
  map_status: proposta
  regions:
    - {id: ciencias, coverage: covered, pursuit: open,
       held_by: [workman--big-fat-notebook-science, workman--big-fat-notebook-chemistry, workman--big-fat-notebook-biology, gater--os-misterios-do-universo, chinsamy-turan--o-livro-dos-dinossauros, dorling-kindersley--o-que-tem-dentro],
       note: "As ciências naturais."}
    - {id: numeros, coverage: thin, pursuit: open,
       held_by: [workman--big-fat-notebook-math],
       note: "A matemática."}
    - {id: historia-geografia, coverage: thin, pursuit: open,
       held_by: [workman--big-fat-notebook-world-history, dorling-kindersley--atlas-do-manual-do-mundo],
       note: "A história e a geografia."}
    - {id: pratica, coverage: covered, pursuit: open,
       held_by: [thenorio-mateus--manual-do-mundo-50-experimentos, dorling-kindersley--experimentos-ao-ar-livre, ames--desenhe-50-animais, canterbury--bushcraft-101],
       note: "Aprender fazendo."}
    - {id: curiosidades, coverage: covered, pursuit: open,
       held_by: [fulfaro-thenorio--duvida-cruel, fulfaro-thenorio--almanaque-do-manual-do-mundo-mini],
       note: "Curiosidades e passatempos."}

excluded:
  - work: null
    title: "Cadernos de caligrafia (Primeiros Passos para Escrever Letras e
            Números; Caligrafia para Crianças) e Meu Caderno de Atividades do
            Corpo Humano"
    decided_by: voce
    date: 2026-12-23
    reason: "Cadernos para escrever dentro: ficam fora da Bibliotheca por
             enquanto, por decisão do Mathews."

sequence:

  - movement: "I. As ciências"
    purpose: "Os fundamentos das ciências e os primeiros livros sobre o universo, a vida pré-histórica e a matéria."
    purpose_by: claude
    regions: [ciencias]

  - work: workman--big-fat-notebook-science
    role: foundational
    demand: leve
    why_here: "O essencial das ciências num só caderno."
    why_here_by: claude
    publication_pref: pub--sextante--o-grande-livro-de-ciencias--2019

  - work: workman--big-fat-notebook-chemistry
    role: supplementary
    demand: leve
    why_here: "Átomos, tabela periódica e reações."
    why_here_by: claude
    publication_pref: pub--sextante--o-grande-livro-de-quimica--2023

  - work: workman--big-fat-notebook-biology
    role: supplementary
    demand: leve
    why_here: "Célula, genética, evolução e corpo humano."
    why_here_by: claude
    publication_pref: pub--sextante--o-grande-livro-de-biologia--2025

  - work: gater--os-misterios-do-universo
    role: supplementary
    demand: leve
    why_here: "O universo objeto por objeto, ilustrado."
    why_here_by: claude
    publication_pref: pub--sextante--os-misterios-do-universo--2024

  - work: chinsamy-turan--o-livro-dos-dinossauros
    role: supplementary
    demand: leve
    why_here: "Os dinossauros e a vida pré-histórica, por uma paleontóloga."
    why_here_by: claude
    publication_pref: pub--sextante--o-livro-dos-dinossauros--2026

  - work: dorling-kindersley--o-que-tem-dentro
    role: supplementary
    demand: leve
    why_here: "Do que são feitas as coisas do dia a dia."
    why_here_by: claude
    publication_pref: pub--sextante--o-que-tem-dentro--2026

  - movement: "II. Os números"
    purpose: "A matemática que é preciso dominar."
    purpose_by: claude
    regions: [numeros]

  - work: workman--big-fat-notebook-math
    role: foundational
    demand: leve
    why_here: "Números, álgebra, geometria e probabilidade num só caderno."
    why_here_by: claude
    publication_pref: pub--sextante--o-grande-livro-de-matematica--2022

  - movement: "III. A história e o mundo"
    purpose: "Os grandes acontecimentos da história e o mapa do mundo."
    purpose_by: claude
    regions: [historia-geografia]

  - work: workman--big-fat-notebook-world-history
    role: foundational
    demand: leve
    why_here: "A história do mundo, da pré-história ao século XX."
    why_here_by: claude
    publication_pref: pub--sextante--o-grande-livro-de-historia--2020

  - work: dorling-kindersley--atlas-do-manual-do-mundo
    role: reference
    demand: leve
    why_here: "O mundo, continente por continente."
    why_here_by: claude
    publication_pref: pub--sextante--atlas-do-manual-do-mundo--2025

  - movement: "IV. Mãos à obra"
    purpose: "Aprender fazendo: experimentos, desenho e vida ao ar livre."
    purpose_by: claude
    regions: [pratica]

  - work: thenorio-mateus--manual-do-mundo-50-experimentos
    role: supplementary
    demand: leve
    why_here: "Experimentos de física e química com materiais de casa."
    why_here_by: claude
    publication_pref: pub--sextante--manual-do-mundo-50-experimentos--2021

  - work: dorling-kindersley--experimentos-ao-ar-livre
    role: supplementary
    demand: leve
    why_here: "Experimentos de ciência na natureza."
    why_here_by: claude
    publication_pref: pub--sextante--experimentos-ao-ar-livre--2021

  - work: ames--desenhe-50-animais
    role: supplementary
    demand: leve
    why_here: "Desenhar a partir de formas simples, passo a passo."
    why_here_by: claude
    publication_pref: pub--sextante--desenhe-50-animais--2026

  - work: canterbury--bushcraft-101
    role: supplementary
    demand: moderado
    why_here: "As habilidades básicas para a vida ao ar livre; está também em Sobrevivência."
    why_here_by: claude
    publication_pref: pub--sextante--guia-de-sobrevivencia-na-natureza--2022

  - movement: "V. Curiosidades"
    purpose: "Perguntas do dia a dia respondidas com ciência, e passatempos."
    purpose_by: claude
    regions: [curiosidades]

  - work: fulfaro-thenorio--duvida-cruel
    role: supplementary
    demand: leve
    why_here: "Oitenta perguntas curiosas respondidas com ciência."
    why_here_by: claude
    publication_pref: pub--sextante--duvida-cruel--2018

  - work: fulfaro-thenorio--almanaque-do-manual-do-mundo-mini
    role: supplementary
    demand: leve
    why_here: "Passatempos, experiências e desafios para as crianças."
    why_here_by: claude
    publication_pref: pub--sextante--almanaque-do-manual-do-mundo-mini--2020

updated: 2026-12-23
---
