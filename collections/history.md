---
id: history
image:                      # escultura do cartão — interface-rules.md §5
  file: "images/collections/history.webp"
  subject: "Busto de Heródoto (cópia romana de original grego), Nova York"
  position: "30%"
  supplied_by: claude
  chosen_by: voce             # escolha dele, 2026-12-25 (review/referencias-visuais-2026-12-24.md)
  added: 2026-12-26
title_pt: "História"
title_by: claude
title_approved_by: voce
question: "Como a humanidade chegou até aqui: as civilizações, os seus
           encontros e as suas guerras?"
question_by: claude
question_status: aprovada
question_approved_by: voce
question_approved_on: 2026-12-24
source:
  origin: pedido-seu
  created: 2026-12-24
  note: "Criada por decisão do Mathews em 2026-12-24, a partir da triagem de
         livros de civilizações, de história e de navegações. Ver
         review/history.md."
sequence_kind: chronological

provisional:
  inferred_by_claude: [inclusion_criteria, scope_map, sequence,
                       movement.purpose, role, demand, why_here]
  authored_by_you: []
  approved_by_you: [title_pt, question, membership, movement.titles]
  pending_confirmation: true
  see: review/history.md

inclusion_criteria:
  by: claude
  status: proposta
  criteria:
    - "Obras que contam ou explicam a história, organizadas por época, com
       um panorama no começo e o futuro no fim."
    - "Em cada época, um relato de base e, quando houver, uma leitura de
       outra linha, para comparar interpretações."
    - "Fontes de época entram quando iluminam o período."
  out_of_scope:
    - "A Grécia, Roma, o Oriente Próximo e o Egito: têm coleções próprias."
    - "A história das ideias políticas: está em Política."

scope_map:
  by: claude
  map_status: proposta
  regions:
    - {id: panorama, coverage: covered, pursuit: open,
       held_by: [roberts-westad--the-penguin-history-of-the-world, grataloup--atlas-historique-mondial, diamond--guns-germs-and-steel, acemoglu-robinson--why-nations-fail, diamond--collapse, diamond--upheaval, keegan--a-history-of-warfare],
       note: "A história do mundo inteiro e as grandes teorias."}
    - {id: origens, coverage: covered, pursuit: open,
       held_by: [harari--sapiens, graeber-wengrow--the-dawn-of-everything],
       note: "A pré-história e as primeiras sociedades."}
    - {id: antiguidade, coverage: thin, pursuit: open,
       held_by: [brown-peter--the-world-of-late-antiquity],
       note: "Fora da Grécia, de Roma e do Oriente Próximo (que têm coleções próprias): faltam a China e a Índia."}
    - {id: idade-media, coverage: thin, pursuit: open,
       held_by: [bloch--la-societe-feodale, wickham--medieval-europe],
       note: "A Europa medieval; faltam as Cruzadas e o mundo islâmico medieval."}
    - {id: renascimento-navegacoes, coverage: covered, pursuit: open,
       held_by: [burckhardt--die-kultur-der-renaissance-in-italien, frankopan--the-silk-roads, parry--the-age-of-reconnaissance, boxer--the-portuguese-seaborne-empire, cordingly--under-the-black-flag, johnson--a-general-history-of-the-pyrates],
       note: "O Renascimento e a expansão marítima, com Portugal no centro."}
    - {id: revolucoes, coverage: covered, pursuit: open,
       held_by: [hobsbawm--the-age-of-revolution, schama--citizens, burke--reflections-france, roberts--napoleon-the-great],
       note: "A Revolução Francesa, a Industrial e Napoleão."}
    - {id: seculo-xix, coverage: thin, pursuit: open,
       held_by: [hobsbawm--the-age-of-capital, hobsbawm--the-age-of-empire],
       note: "O capitalismo e os impérios."}
    - {id: guerras-mundiais, coverage: covered, pursuit: open,
       held_by: [stevenson--1914-1918, ferguson--the-pity-of-war, eksteins--rites-of-spring, arendt--origins-of-totalitarianism, beevor--the-second-world-war, kulski--the-color-of-courage],
       note: "As duas guerras e o totalitarismo; falta a Revolução Russa."}
    - {id: guerra-fria, coverage: covered, pursuit: open,
       held_by: [gaddis--the-cold-war, judt--postwar],
       note: "A Guerra Fria e a Europa depois de 1945."}
    - {id: futuro, coverage: covered, pursuit: open,
       held_by: [carlin--the-end-is-always-near, ord--the-precipice],
       note: "Os riscos à frente."}
    - {id: brasil-portugal, coverage: thin, pursuit: open,
       held_by: [burckhardt--die-kultur-der-renaissance-in-italien, frankopan--the-silk-roads, parry--the-age-of-reconnaissance, boxer--the-portuguese-seaborne-empire, cordingly--under-the-black-flag, johnson--a-general-history-of-the-pyrates],
       note: "Atravessa os movimentos, por decisão do Mathews; por ora, Boxer nas navegações. Um movimento próprio fica para quando houver livros de história do Brasil."}

excluded:
  - work: null
    title: "Peter Frankopan, The New Silk Roads; Marcus Rediker, Villains of
            All Nations; Alexandre Exquemelin, The Buccaneers of America;
            George Modelski e William R. Thompson, Seapower in Global
            Politics"
    decided_by: voce
    date: 2026-12-24
    reason: "Frankopan é análise de atualidade, que envelhece rápido. A
             pirataria fica com dois livros, por ser assunto secundário da
             época; Modelski sai com eles. Decisão do Mathews."

sequence:

  - movement: "I. O panorama e as grandes teorias"
    purpose: "A história do mundo inteiro e as grandes explicações de por que as civilizações prosperam e caem: o mapa de toda a coleção."
    purpose_by: claude
    regions: [panorama]

  - work: roberts-westad--the-penguin-history-of-the-world
    role: foundational
    demand: moderado
    why_here: "A história do mundo em um volume: a espinha da coleção, para voltar a ela a cada época."
    why_here_by: claude
    publication_pref: pub--penguin--the-penguin-history-of-the-world--2014

  - work: grataloup--atlas-historique-mondial
    role: reference
    demand: leve
    why_here: "A história em mapas: para abrir ao lado de qualquer livro da coleção."
    why_here_by: claude
    publication_pref: pub--ediciones-peninsula--la-historia-del-mundo-un-atlas--2025

  - work: diamond--guns-germs-and-steel
    role: foundational
    demand: moderado
    why_here: "Por que algumas sociedades dominaram outras: a resposta pela geografia."
    why_here_by: claude
    publication_pref: pub--record--armas-germes-e-aco--2017

  - work: acemoglu-robinson--why-nations-fail
    role: critical-response
    demand: moderado
    why_here: "A resposta oposta à de [[pessoa:diamond|Jared Diamond]]: as nações prosperam ou fracassam pelas instituições."
    why_here_by: claude
    publication_pref: pub--intrinseca--por-que-as-nacoes-fracassam--2022

  - work: diamond--collapse
    role: supplementary
    demand: moderado
    why_here: "Por que sociedades desapareceram, e por que outras sobreviveram."
    why_here_by: claude
    publication_pref: pub--penguin--collapse--2011

  - work: diamond--upheaval
    role: supplementary
    demand: moderado
    why_here: "Como nações saíram de crises graves."
    why_here_by: claude
    publication_pref: pub--record--reviravolta--2019

  - work: keegan--a-history-of-warfare
    role: foundational
    demand: moderado
    why_here: "A guerra ao longo de toda a história, como expressão da cultura: o pano de fundo de vários movimentos."
    why_here_by: claude
    publication_pref: pub--companhia-de-bolso--uma-historia-da-guerra--2006

  - movement: "II. As origens"
    purpose: "De onde viemos: a pré-história e as primeiras sociedades, e o debate sobre como elas se organizaram."
    purpose_by: claude
    regions: [origens]

  - work: harari--sapiens
    role: foundational
    demand: leve
    why_here: "A grande síntese da história humana em três revoluções."
    why_here_by: claude
    publication_pref: pub--companhia-das-letras--sapiens-edicao-comemorativa--2021

  - work: graeber-wengrow--the-dawn-of-everything
    role: critical-response
    demand: moderado
    why_here: "A arqueologia recente contra a narrativa linear: as primeiras sociedades experimentaram muitas formas de vida."
    why_here_by: claude
    publication_pref: pub--companhia-das-letras--o-despertar-de-tudo--2022

  - movement: "III. A Antiguidade"
    purpose: "A passagem do mundo antigo para a Idade Média. A Grécia, Roma e o Oriente Próximo têm coleções próprias; aqui entra o que falta delas."
    purpose_by: claude
    regions: [antiguidade]

  - work: brown-peter--the-world-of-late-antiquity
    role: foundational
    demand: leve
    why_here: "De [[pessoa:marco-aurelio|Marco Aurélio]] a [[pessoa:maome|Maomé]]: o fim do mundo clássico como transformação, e não como decadência."
    why_here_by: claude
    publication_pref: pub--thames-hudson--the-world-of-late-antiquity--2024

  - movement: "IV. A Idade Média"
    purpose: "Mil anos de Europa: como a sociedade medieval funcionava e como ela mudou."
    purpose_by: claude
    regions: [idade-media]

  - work: bloch--la-societe-feodale
    role: foundational
    demand: denso
    why_here: "O clássico sobre como a sociedade feudal funcionava, pelos laços entre os homens."
    why_here_by: claude
    publication_pref: pub--edipro--a-sociedade-feudal--2016

  - work: wickham--medieval-europe
    role: supplementary
    demand: moderado
    why_here: "A Idade Média inteira, de 500 a 1500, pelos momentos de mudança."
    why_here_by: claude
    publication_pref: pub--yale-up--medieval-europe--2017

  - movement: "V. O Renascimento e as navegações"
    purpose: "O Renascimento e a expansão marítima dos reinos europeus, com Portugal no centro; a pirataria como capítulo lateral."
    purpose_by: claude
    regions: [renascimento-navegacoes, brasil-portugal]

  - work: burckhardt--die-kultur-der-renaissance-in-italien
    role: foundational
    demand: denso
    why_here: "O livro que definiu o que entendemos por Renascimento."
    why_here_by: claude
    publication_pref: pub--companhia-de-bolso--a-cultura-do-renascimento-na-italia--2009

  - work: frankopan--the-silk-roads
    role: supplementary
    demand: moderado
    why_here: "O mundo visto a partir das rotas da seda, que ligavam o Oriente ao Ocidente antes e depois das navegações."
    why_here_by: claude
    publication_pref: pub--critica--o-coracao-do-mundo--2019

  - work: parry--the-age-of-reconnaissance
    role: foundational
    demand: moderado
    why_here: "A expansão marítima europeia vista em conjunto: os navios, a navegação e as viagens."
    why_here_by: claude
    publication_pref: pub--university-of-california-press--the-age-of-reconnaissance--1982

  - work: boxer--the-portuguese-seaborne-empire
    role: foundational
    demand: moderado
    why_here: "O império marítimo português, de Ceuta à independência do Brasil: as navegações vistas de Portugal."
    why_here_by: claude
    publication_pref: pub--companhia-das-letras--o-imperio-maritimo-portugues--2002

  - work: cordingly--under-the-black-flag
    role: supplementary
    demand: leve
    why_here: "A pirataria entre o mito e a realidade."
    why_here_by: claude
    publication_pref: pub--random-house--under-the-black-flag--2006

  - work: johnson--a-general-history-of-the-pyrates
    role: primary-source
    demand: leve
    why_here: "A fonte de época que criou a imagem dos piratas."
    why_here_by: claude
    publication_pref: pub--dover--a-general-history-of-the-pyrates--1999

  - movement: "VI. A era das revoluções"
    purpose: "A Revolução Francesa, a Industrial e Napoleão: como nasceu o mundo moderno."
    purpose_by: claude
    regions: [revolucoes]

  - work: hobsbawm--the-age-of-revolution
    role: foundational
    demand: moderado
    why_here: "A Revolução Francesa e a Industrial num só livro, de uma perspectiva marxista."
    why_here_by: claude
    publication_pref: pub--paz-e-terra--a-era-das-revolucoes--2012

  - work: schama--citizens
    role: critical-response
    demand: moderado
    why_here: "A Revolução Francesa narrada de perto, por um historiador de outra linha."
    why_here_by: claude
    publication_pref: pub--vintage--citizens--1990

  - work: burke--reflections-france
    role: primary-source
    demand: denso
    why_here: "A crítica da Revolução escrita enquanto ela acontecia."
    why_here_by: claude
    publication_pref: pub--vide--reflexoes-sobre-a-revolucao-na-franca--2017

  - work: roberts--napoleon-the-great
    role: supplementary
    demand: moderado
    why_here: "Napoleão, o general, o legislador e o imperador que refez a Europa."
    why_here_by: claude
    publication_pref: pub--penguin--napoleon-a-life--2015

  - movement: "VII. O século XIX e os impérios"
    purpose: "O triunfo do capitalismo e dos impérios europeus, até a guerra que encerrou a época."
    purpose_by: claude
    regions: [seculo-xix]

  - work: hobsbawm--the-age-of-capital
    role: foundational
    demand: moderado
    why_here: "O triunfo do capitalismo e da burguesia, de 1848 a 1875."
    why_here_by: claude
    publication_pref: pub--paz-e-terra--a-era-do-capital--2012

  - work: hobsbawm--the-age-of-empire
    role: foundational
    demand: moderado
    why_here: "O mundo dos impérios, de 1875 a 1914, e o caminho para a Grande Guerra."
    why_here_by: claude
    publication_pref: pub--paz-e-terra--a-era-dos-imperios--2012

  - movement: "VIII. As guerras mundiais"
    purpose: "As duas guerras mundiais e o totalitarismo entre elas."
    purpose_by: claude
    regions: [guerras-mundiais]

  - work: stevenson--1914-1918
    role: foundational
    demand: moderado
    why_here: "A Primeira Guerra Mundial em um volume: causas, escalada, fim e legado."
    why_here_by: claude
    publication_pref: pub--penguin--1914-1918--2005

  - work: ferguson--the-pity-of-war
    role: critical-response
    demand: moderado
    why_here: "Uma leitura polêmica da mesma guerra: ela não era inevitável."
    why_here_by: claude
    publication_pref: pub--basic-books--the-pity-of-war--2000

  - work: eksteins--rites-of-spring
    role: supplementary
    demand: moderado
    why_here: "A Grande Guerra como acontecimento cultural e o nascimento da sensibilidade moderna."
    why_here_by: claude
    publication_pref: pub--vide--a-sagracao-da-primavera--2021

  - work: arendt--origins-of-totalitarianism
    role: supplementary
    demand: denso
    why_here: "Como nasceram os regimes totalitários que levaram à Segunda Guerra."
    why_here_by: claude
    publication_pref: pub--companhia-de-bolso--origens-do-totalitarismo--2013

  - work: beevor--the-second-world-war
    role: foundational
    demand: moderado
    why_here: "A Segunda Guerra Mundial em um volume, da Europa ao Pacífico."
    why_here_by: claude
    publication_pref: pub--record--a-segunda-guerra-mundial--2015

  - work: kulski--the-color-of-courage
    role: primary-source
    demand: leve
    why_here: "A guerra vista por um menino na Varsóvia ocupada."
    why_here_by: claude
    publication_pref: pub--aquila-polonica--the-color-of-courage--2014

  - movement: "IX. A Guerra Fria e o mundo atual"
    purpose: "O mundo dividido depois de 1945 e a Europa que se refez."
    purpose_by: claude
    regions: [guerra-fria]

  - work: gaddis--the-cold-war
    role: foundational
    demand: leve
    why_here: "A Guerra Fria em um volume curto e claro."
    why_here_by: claude
    publication_pref: pub--penguin--the-cold-war--2007

  - work: judt--postwar
    role: supplementary
    demand: moderado
    why_here: "A Europa de 1945 a 2005: reconstrução, divisão e reunificação."
    why_here_by: claude
    publication_pref: pub--objetiva--pos-guerra--2008

  - movement: "X. O futuro"
    purpose: "Depois da história, o que ela ensina sobre os riscos à frente."
    purpose_by: claude
    regions: [futuro]

  - work: carlin--the-end-is-always-near
    role: supplementary
    demand: leve
    why_here: "Os momentos em que a civilização esteve perto do fim, e o que eles dizem sobre o presente."
    why_here_by: claude
    publication_pref: pub--harper--the-end-is-always-near--2020

  - work: ord--the-precipice
    role: supplementary
    demand: moderado
    why_here: "Os riscos que ameaçam o futuro da humanidade, e o que devemos a ele."
    why_here_by: claude
    publication_pref: pub--grand-central--the-precipice--2021

updated: 2026-12-24
---
