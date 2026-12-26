---
id: culture
image:                      # escultura do cartão — interface-rules.md §5
  file: "images/collections/culture.webp"
  subject: "Apolo do Belvedere, Museus Vaticanos"
  position: "25%"
  supplied_by: claude
  chosen_by: voce             # escolha dele, 2026-12-25 (review/referencias-visuais-2026-12-24.md)
  added: 2026-12-26
title_pt: "Cultura"
question: "O que é a cultura, que valor ela tem, como se transmite, se degrada
           ou se perde — e o que as próprias obras de cultura, e a história
           delas, mostram sobre isso?"
question_by: claude
question_status: aprovada        # decisão sua de 2026-09-19 (culture--sp01)

source:
  origin: sua-lista
  imported: 2026-09-05
  archived_at: sources/lists/cultura.md
  note: "Você não nomeou esta coleção nesta mensagem. Estou lendo-a como a
         coleção 'Culture' que você enumerou na primeira mensagem do projeto,
         ao lado de Política, Greco-Romana, Educação e Religião. Se a intenção
         era outra, é uma linha para corrigir."
sequence_kind: intellectual

lineage:
  - event: refined
    from: culture
    to: culture
    proposal: culture--sp01
    approved_by: voce
    date: 2026-09-19
    reason: "Escopo declarado: a coleção passa a reivindicar a reflexão sobre a
             cultura E as obras e a história dela, com três alas internas."
    reversible_by: "Restaurar a pergunta e os critérios anteriores (visíveis em
                    review/structural/culture.yaml, e o texto original em
                    review/culture.md §2) e remover o scope_map. Nenhum membro
                    foi movido, então nada mais precisa ser desfeito."

  - event: refined
    from: culture
    to: culture
    proposal: culture--sp02
    approved_by: voce
    date: 2026-09-19
    reason: "Sequência reordenada em três movimentos: fundação, diagnóstico e
             prolongamento contemporâneo. A fundação deixou de vir depois do
             que funda."
    reversible_by: "Remover os três cabeçalhos de movimento e devolver as sete
                    participações às posições listadas em `order_changes`."

provisional:
  inferred_by_claude: [role, demand]
  approved_by_you: [question, inclusion_criteria, scope_map]   # 2026-09-19
  authored_by_you: [sequence, perspective, subjects_stated, why_here]
  pending_confirmation: true      # ainda: role e demand
  see: review/culture.md

# ---------------------------------------------------------------------------
# COLEÇÃO PEQUENA POR DESENHO.
# Quatro obras não são um defeito nem um começo por completar: são a seleção
# que você tem hoje. Em 2026-09-19, com o escopo decidido, a coleção passou a
# ter scope_map e lacunas registradas (review/gaps/culture.yaml) — o que NÃO
# torna as regiões vazias uma lista de compras (curation-rules.md §I).
# Três vieram da sua lista de 2026-09-05; a quarta foi acrescentada a seu
# pedido em 2026-09-06. Ver a entrada dela na sequência.
# ---------------------------------------------------------------------------

inclusion_criteria:            # derivados da PERGUNTA, não dos quatro membros
  by: claude
  status: aprovada             # decisão sua de 2026-09-19 (culture--sp01)
  criteria:
    - "Obras que argumentam sobre o que é a cultura, que valor tem, e como se
       transmite, se degrada ou se perde."
    - "Filosofia da arte e da cultura, crítica cultural, história e
       antropologia da cultura — qualquer tradição, qualquer época."
    - "Defesas e críticas de uma tradição cultural pertencem ambas à coleção."
    - "As próprias obras de cultura — literatura, arte, música — e a história
       delas, quando lidas como objeto de reflexão desta coleção e não como
       leitura literária avulsa."
    - "Estética filosófica, incluindo a fundação moderna do juízo de gosto."
  answered_question: "Cultura é a REFLEXÃO sobre a cultura ou também as obras e
                      a história dela? Resposta sua, 2026-09-19: as duas
                      coisas, com subdivisão interna declarada. O texto da
                      pergunta em aberto, como ela existia até aqui, está em
                      review/structural/culture.yaml e em review/culture.md §2."

# ---------------------------------------------------------------------------
# SCOPE_MAP — criado em 2026-09-19, depois de o escopo ser decidido, e não
# antes. As três ALAS são a subdivisão interna que a decisão exigiu
# (curation-rules.md §4): sem elas, um escopo largo faria a cobertura medir
# contra um território que a seleção nunca reivindicou.
#
# `coverage` é detecção; `pursuit: open` em todas porque NENHUMA foi declarada
# fora de perseguição — essa decisão é sua e não foi tomada aqui. Região vazia
# não é tarefa de compra (curation-rules.md §I).
# ---------------------------------------------------------------------------
scope_map:
  by: claude
  map_status: aprovada          # confirmado por você em 2026-09-19
  approved:
    by: voce
    date: 2026-09-19
    note: "As três alas e as nove regiões foram escritas por mim e confirmadas
           por você sem alteração. A partir daqui a análise de cobertura de
           Cultura mede contra um território seu, e não contra uma hipótese
           minha."

  wings:
    - {id: reflexao-sobre-a-cultura,
       note: "O que a cultura é e o que ela vale."}
    - {id: critica-da-cultura-moderna,
       note: "O diagnóstico da degradação — e as causas rivais que lhe são
              atribuídas. É onde estão os quatro membros atuais."}
    - {id: obras-e-historia-da-cultura,
       note: "As próprias obras e a história delas, lidas como objeto desta
              coleção. Ala B da decisão de 2026-09-19."}
  regions:
    - {id: estetica-filosofica, wing: reflexao-sobre-a-cultura,
       coverage: covered, pursuit: open,
       held_by: [suassuna--iniciacao-a-estetica, aristoteles--poietike,
                 hume--of-the-standard-of-taste,
                 burke--philosophical-enquiry-sublime-beautiful,
                 kant--kritik-der-urteilskraft],
       note: "O que é o belo e o que é a arte. Suassuna entra por aqui, mas a
              fundação moderna do juízo de gosto — a virada que põe o juízo no
              espectador e não no objeto — não está representada."}
    - {id: teoria-da-cultura, wing: reflexao-sobre-a-cultura,
       coverage: covered, pursuit: open,
       held_by: [nietzsche--zur-genealogie-der-moral,
                 freud--das-unbehagen-in-der-kultur,
                 weber--die-protestantische-ethik,
                 henrich--the-weirdest-people-in-the-world,
                 eliot--notes-towards-the-definition-of-culture],
       note: "O conceito de cultura como tal: antropologia, transmissão,
              tradição como mecanismo. Distinto de julgá-la."}
    - {id: critica-conservadora, wing: critica-da-cultura-moderna,
       coverage: covered, pursuit: open,
       held_by: [scruton--culture-counts, lobo--entre-a-honra-e-o-nada],
       note: "A degradação explicada pelo abandono da tradição e do código
              moral herdado."}
    - {id: critica-liberal-e-do-espetaculo, wing: critica-da-cultura-moderna,
       coverage: covered, pursuit: open,
       held_by: [vargas-llosa--la-civilizacion-del-espectaculo],
       note: "A degradação explicada pelo entretenimento e pela banalização do
              debate público."}
    - {id: critica-de-esquerda-e-industria-cultural, wing: critica-da-cultura-moderna,
       coverage: covered, pursuit: open,
       held_by: [adorno-horkheimer--dialektik-der-aufklaerung],
       note: "A degradação explicada pela mercadoria e pela produção industrial
              da cultura. Mesmo diagnóstico das duas regiões acima, causa
              oposta — por isso a ausência aqui é assimetria de argumento, e
              não falta de volume."}
    - {id: cultura-e-tecnica-contemporanea, wing: critica-da-cultura-moderna,
       coverage: covered, pursuit: open,
       held_by: [han--muedigkeitsgesellschaft, han--die-krise-der-narration],
       note: "O prolongamento contemporâneo do diagnóstico: desempenho,
              esgotamento, narrativa, atenção."}
    - {id: literatura-e-arte-como-objeto, wing: obras-e-historia-da-cultura,
       coverage: absent, pursuit: open,
       note: "Obras de literatura, arte e música lidas como objeto desta
              coleção."}
    - {id: historia-da-arte-e-da-cultura, wing: obras-e-historia-da-cultura,
       coverage: absent, pursuit: open,
       note: "A história dessas obras e dos seus períodos."}
    - {id: cultura-brasileira, wing: obras-e-historia-da-cultura,
       coverage: thin, pursuit: open,
       held_by: [suassuna--iniciacao-a-estetica,
                 vieira-de-mello--desenvolvimento-e-cultura],
       coverage_note: "2026-09-23: Mello é a primeira obra da coleção cujo
                       objeto É a cultura brasileira. `coverage` continua
                       `thin` até você revisar — detecção, não decisão.",
       note: "Suassuna sustenta esta região apenas de raspão, e por ser quem é
              — o livro dele é de estética, não de cultura brasileira."}

excluded: []

# ===========================================================================
# SEQUÊNCIA — sua ordem, sem alteração. Sem movimentos: com três obras,
# um movimento seria um título com legenda. Ver review/culture.md §3.
# ===========================================================================
# ===========================================================================
# SEQUÊNCIA — reordenada em 2026-09-19 pela proposta culture--sp02, aprovada
# por você. Três movimentos, correspondentes às três alas do scope_map.
#
# Nenhum membro entrou ou saiu. Os `why_here` seus continuam literais, e a
# ordem relativa das suas três obras de diagnóstico não mudou. O que mudou
# está em `order_changes`, obra a obra, reversível.
# ===========================================================================
sequence:

  - movement: "I. O que é a cultura, e o que ela vale"
    purpose: "A fundação da coleção: o que se julga quando se julga uma obra, e
              de onde vêm os valores que se julgam — incluindo a suspeita, que
              é moderna, de que eles têm história e interesse por trás."
    purpose_by: claude
    regions: [estetica-filosofica, teoria-da-cultura]


  - work: suassuna--iniciacao-a-estetica
    role: foundational
    demand: moderado
    why_here: "Introdução à filosofia da arte escrita pelo dramaturgo Ariano Suassuna, que alia erudição e clareza. Leia buscando o mapa das grandes perguntas da estética (o que é o belo, o que é a arte) antes de ir aos autores que as formularam."
    why_here_by: claude
    why_here_previous: "É um excelente ponto de entrada para a filosofia da arte, escrito por um autor que alia erudição e clareza."
    perspective: "Teoria da arte e estética."
    subjects_stated: [beleza, arte, experiencia-estetica, criacao-artistica,
                      tradicao-ocidental, cultura-brasileira]


  # -------------------------------------------------------------------------
  # PARTICIPAÇÃO NOVA sobre registro existente — 2026-09-19, aprovada por você.
  # A Poética já estava na biblioteca, em Greco-Romana, e continua lá: um
  # arquivo, duas participações, papéis distintos (curation-rules.md §2.7).
  # Não é compra. Entra para reduzir o salto apontado em culture--g03.
  # -------------------------------------------------------------------------
  - work: aristoteles--poietike
    role: foundational
    core: true                  # ★ 2026-10-27, ver review/culture.md
    demand: moderado
    why_here: "A primeira teoria sistemática da arte do Ocidente. Sem ela, o
               movimento começa como se a reflexão sobre a arte nascesse na
               modernidade — e [[obra:kant--kritik-der-urteilskraft|Immanuel Kant]], que reorganiza o campo, passaria a
               parecer o início de uma discussão que na verdade ele herda com
               dois milênios de idade."
    why_here_by: claude
    scope: "Aqui ela é lida como fundação da reflexão sobre o que a arte é e
            por que ela importa; em Greco-Romana é fonte primária para voltar
            às tragédias que você leu, e a justificativa de lá é sua."
    inserted_by: claude          # ver order_changes

  - work: hume--of-the-standard-of-taste
    role: foundational
    demand: leve
    why_here: "O problema do gosto, enunciado antes de ser resolvido: se o
               juízo estético nasce do sentimento, como pode haver padrão? É a pergunta que [[obra:kant--kritik-der-urteilskraft|Immanuel Kant]] herda, e é também o degrau de leitura que
               faltava entre a introdução e a terceira Crítica — um ensaio
               curto no lugar de um salto."
    why_here_by: claude
    closes_gap: culture--g03
    inserted_by: claude          # ver order_changes
    publication_pref: pub--edicoes-70--do-padrao-do-gosto--2023   # decisão sua, 2026-10-10: coletânea organizada em torno do ensaio (substitui a Iluminuras); pesquisa na obra

  - work: burke--philosophical-enquiry-sublime-beautiful
    role: foundational
    demand: moderado
    why_here: "Traz o sublime, que [[obra:hume--of-the-standard-of-taste|David Hume]] não trata e que [[obra:kant--kritik-der-urteilskraft|Immanuel Kant]] vai reformular:
               o belo nasce do prazer, o sublime do terror mantido a distância
               segura. Entra também como ponte entre coleções — é o mesmo Burke das [[obra:burke--reflections-france|*Reflexões sobre a Revolução na França*]], trinta e
               três anos mais novo."
    why_here_by: claude
    inserted_by: claude          # ver order_changes
    publication_pref: pub--unicamp--uma-investigacao-filosofica-sobre-o-sublime-e-o-belo--2013   # escolhida em 2026-10-10 (Etapa 1): tradução brasileira com apresentação e notas; pesquisa na obra

  - work: kant--kritik-der-urteilskraft
    role: foundational
    core: true                  # ★ 2026-10-27, ver review/culture.md
    demand: exigente
    why_here: "A virada que funda a estética moderna: o juízo sobre o belo
               deixa de descrever o objeto e passa a descrever o estado do
               sujeito que contempla, desinteressado e reivindicando validade
               universal sem conceito. É daqui que vem a ideia de autonomia da
               arte, que a coleção inteira pressupõe sem nunca enunciar."
    why_here_by: claude
    closes_gap: culture--g02
    publication_pref: pub--vozes--critica-da-faculdade-de-julgar--2016   # decisão sua, 2026-10-10 (d-ed-kant-juizo)


  - work: nietzsche--zur-genealogie-der-moral
    role: foundational
    core: true                  # ★ 2026-10-27, ver review/culture.md
    demand: exigente
    why_here: "A origem da suspeita: valores morais têm proveniência, e é
               possível perguntar a serviço de quem foram formados. Sem esta
               obra, a crítica da cultura do século XX parece arbitrária —
               ela é, em boa medida, aplicação deste método a outro objeto."
    why_here_by: claude
    placement_status: a-confirmar
    publication_pref: pub--companhia-de-bolso--genealogia-da-moral--2009   # escolhida em 2026-10-10 (Etapa 1): tradução de referência (Paulo César de Souza); pesquisa na obra


  - work: weber--die-protestantische-ethik
    role: foundational
    demand: exigente
    why_here: "O caso demonstrado de que uma ética religiosa moldou uma ordem
               econômica: cultura com consequência material, e não apenas
               reflexo dela. É a outra metade do enxerto, e explica como se
               chegou ao mundo desencantado que [[obra:weber--wissenschaft-als-beruf|a conferência sobre a ciência]] descreve."
    why_here_by: claude
    placement_status: a-confirmar

  # PARTICIPAÇÃO NOVA — sugestão e aprovação do Mathews, 2026-12-20: logo
  # depois de Weber, que ele retoma.
  - work: henrich--the-weirdest-people-in-the-world
    role: critical-response
    demand: exigente
    why_here: "Como a cultura se transmite e molda a própria mente: as regras
               da Igreja medieval sobre casamento desfizeram os clãs e, com o
               tempo, produziram o ocidental que pensa a partir de si. Retoma
               a pergunta de [[obra:weber--die-protestantische-ethik|Max Weber]] com outra base, e
               conversa com [[obra:siedentop--inventing-the-individual|Larry Siedentop]], que conta a mesma origem
               pelas ideias."
    why_here_by: claude
    inserted_by: claude
    publication_pref: pub--picador--the-weirdest-people-in-the-world--2021

  # -------------------------------------------------------------------------
  # ENTRADAS POR LACUNA APROVADA — 2026-09-19. Você aprovou os candidatos de
  # culture--g01 e culture--g02. As obras entram na coleção; as EDIÇÕES não
  # existem e não foram pesquisadas — ter participação não é ter livro.
  #
  # Kant vem antes de Suassuna? NÃO. A sua ordem não foi tocada: Suassuna
  # abre a coleção porque foi você quem o pôs ali, e reordenar a sua sequência
  # exigiria order_changes e aprovação própria. Kant entra depois dos quatro,
  # e a relação de fundação fica registrada em `requires`, que é o mecanismo
  # certo para dizer "leia aquilo antes" sem mexer na ordem.
  # -------------------------------------------------------------------------


  - work: freud--das-unbehagen-in-der-kultur
    role: foundational
    core: true                  # ★ 2026-10-27, ver review/culture.md
    demand: moderado
    why_here: "A civilização exige renúncia, e a renúncia cobra um preço que
               nenhum progresso técnico paga. É metade do enxerto que a [[termo:escola-de-frankfurt|Escola de Frankfurt]] opera sobre [[pessoa:marx|Karl Marx]] — a outra metade é [[obra:weber--die-protestantische-ethik|Max Weber]]."
    why_here_by: claude
    placement_status: a-confirmar
    publication_pref: pub--penguin-companhia--o-mal-estar-na-civilizacao--2011   # decisão sua, 2026-10-10 (d-ed-freud)


  # ACRÉSCIMO — decisão sua de 2026-10-30 (cartão d-cult-adler-eliot, opção A).
  - work: eliot--notes-towards-the-definition-of-culture
    role: foundational
    core: true                  # ★ 2026-10-30, ver review/culture.md
    demand: moderado
    why_here: "O livro que responde de frente à pergunta da coleção: a
               cultura como modo de vida inteiro, transmitido pela família,
               pelas classes e pelas regiões, e o que acontece quando essa
               transmissão se rompe. Os diagnósticos do movimento II
               dialogam com ele."
    why_here_by: claude
    publication_pref: pub--e-realizacoes--notas-para-a-definicao-de-cultura--2011
  - movement: "II. O diagnóstico da degradação, e a disputa pela causa"
    purpose: "Todos concordam que algo se perdeu; discordam do que causou a
              perda. É essa discordância que faz da coleção um argumento e não um coro."
    purpose_by: claude
    regions: [critica-conservadora, critica-liberal-e-do-espetaculo,
              critica-de-esquerda-e-industria-cultural]


  - work: vargas-llosa--la-civilizacion-del-espectaculo
    role: critical-response
    demand: leve
    why_here: "Ensaio do escritor peruano Mario Vargas Llosa, mais acessível e jornalístico que os outros diagnósticos da coleção. Leia buscando a tese de que a cultura virou entretenimento, e o que ele acha que se perde com isso."
    why_here_by: claude
    why_here_previous: "É uma leitura mais acessível e jornalística, embora também provoque reflexão."
    perspective: "Ensaio cultural e crítica social."
    subjects_stated: [cultura-como-entretenimento, midia, banalizacao-da-arte,
                      debate-publico]
    publication_pref: pub--objetiva--a-civilizacao-do-espetaculo--2013   # decisão sua, 2026-09-23: a edição em português


  - work: scruton--culture-counts
    role: critical-response
    demand: moderado
    why_here: "Defesa filosófica da tradição cultural ocidental pelo filósofo Roger Scruton. Leia buscando o argumento de que a alta cultura transmite um modo de sentir e de julgar que não se aprende de outro jeito, e confronte-o com o diagnóstico de [[obra:vargas-llosa--la-civilizacion-del-espectaculo|Mario Vargas Llosa]]."
    why_here_by: claude
    why_here_previous: "Indicado para quem deseja compreender uma defesa filosófica da tradição cultural ocidental."
    perspective: "Filosofia da cultura e conservadorismo."
    subjects_stated: [alta-cultura, religiao, beleza, tradicao,
                      identidade-cultural, critica-ao-relativismo]

  # -------------------------------------------------------------------------
  # ACRESCENTADA DEPOIS DO IMPORT — 2026-09-06, a seu pedido.
  # `original_order` NÃO foi tocada: a sua lista tinha três livros, e continua
  # a ter. A interface mostra as duas coisas em separado, e a diferença entre
  # `sequence` e `original_order` é o registro da adição. Não há campo
  # declarado para "obra acrescentada depois" — `order_changes` regista desvios
  # de ordem e `structural_changes` regista cardinalidade (split, merge,
  # deduplicação), e isto não é nenhum dos dois. Proveniência da adição fica no
  # `derived_from` do registro da obra.
  #
  # Colocada no fim por ser a escolha mais conservadora: não afirma nada sobre
  # ler-se entre Vargas Llosa e Scruton, e não mexe na ordem relativa dos três.
  # -------------------------------------------------------------------------


  - work: lobo--entre-a-honra-e-o-nada
    role: critical-response
    demand: moderado
    why_here: "Terceiro diagnóstico da coleção, e o primeiro que não passa
               pela arte. Onde [[obra:vargas-llosa--la-civilizacion-del-espectaculo|Mario Vargas Llosa]] descreve a banalização do debate público e [[obra:scruton--culture-counts|Roger Scruton]] defende a alta cultura contra o relativismo,
               este ensaio pergunta o que sobra do indivíduo quando as
               referências comuns se dissolvem. Entra pela metade 'como se
               degrada ou se perde' da pergunta da coleção, e pelo critério de
               crítica cultural."
    why_here_by: claude          # seu não: você não escreveu um porquê para ela
    publication_pref: pub--julio-cheda--entre-a-honra-e-o-nada--2026   # registrada em 2026-10-10 a partir do seu exemplar (ficha CIP): única edição impressa
    # Sem `perspective` nem `subjects_stated`: nas outras três esses campos são
    # literalmente seus, transcritos da sua lista. Preenchê-los aqui a partir
    # da sinopse seria pôr palavras suas onde elas não estão.

  # -------------------------------------------------------------------------
  # PARTICIPAÇÃO NOVA — 2026-09-23, incluída por decisão sua. A POSIÇÃO foi
  # proposta minha e CONFIRMADA por você em 2026-10-05 (cartão d-pos-mello;
  # review/culture.md §13.2): logo depois das vozes que atribuem a perda ao
  # abandono de um fundamento moral, e antes da causa rival.
  # -------------------------------------------------------------------------
  - work: vieira-de-mello--desenvolvimento-e-cultura
    role: critical-response
    demand: moderado
    why_here: "O diagnóstico aplicado ao Brasil: a cultura do país teria sido
               organizada sobre o estético e não sobre o ético, e por isso
               tropeça em todo projeto de desenvolvimento. É a voz da
               crítica conservadora que fala do lugar onde você está — e a
               primeira obra da coleção cujo objeto é a cultura brasileira."
    why_here_by: claude
    inserted_by: claude

  # -------------------------------------------------------------------------
  # PARTICIPAÇÕES NOVAS — 2026-09-19. As duas obras JÁ estavam registradas no
  # acervo, sem coleção: os próprios registros nomeavam `culture` como
  # candidata, condicionada à pergunta de escopo. A pergunta foi respondida
  # (culture--sp01) e a condição cumpriu-se. Não são compras.
  #
  # Colocadas no fim, sem mexer na ordem dos quatro: elas continuam o
  # diagnóstico por um quarto caminho, e nada afirma que se leiam no meio.
  # -------------------------------------------------------------------------
  # -------------------------------------------------------------------------
  # OS TRÊS ELOS DE FUNDO — 2026-09-19, aprovados por você.
  #
  # COLOCAÇÃO A CONFIRMAR. Estes três não são obras sobre a cultura no mesmo
  # sentido que as anteriores: são as obras de onde vem a suspeita moderna
  # sobre os valores, sobre a civilização e sobre a racionalização. Cabem no
  # critério declarado ("filosofia da cultura, qualquer tradição, qualquer
  # época") e na ala `reflexao-sobre-a-cultura`, mas numa coleção de Filosofia
  # — que não existe — Nietzsche e Freud estariam igualmente bem. Ver
  # review/culture.md §10, onde o argumento e a alternativa estão escritos.
  #
  # Colocados no fim, e não antes de Suassuna: a sua ordem é sua, e uma
  # reordenação desta coleção é proposta própria, não efeito colateral de uma
  # inclusão.
  # -------------------------------------------------------------------------


  # PARTICIPAÇÃO NOVA — decisão sua de 2026-10-13. Posição minha: logo antes
  # de Adorno e Horkheimer, como a outra causa proposta.
  - work: gregory--the-unintended-reformation
    role: critical-response
    demand: exigente
    why_here: "Uma causa diferente para o mesmo diagnóstico: não o
               espetáculo nem a indústria cultural, mas a [[termo:reforma|Reforma]], que ao romper a unidade cristã teria deixado a cultura sem acordo
               sobre a verdade e sem bem comum."
    why_here_by: claude
    inserted_by: claude

  - work: adorno-horkheimer--dialektik-der-aufklaerung
    role: critical-response
    core: true                  # ★ 2026-10-27, ver review/culture.md
    demand: exigente
    why_here: "A explicação rival. As outras vozes atribuem a degradação da
               cultura ao abandono da tradição ou ao espetáculo; esta a
               atribui à produção industrial da cultura como mercadoria.
               Mesmo diagnóstico, causa oposta — e é o interlocutor contra
               quem a defesa conservadora foi escrita."
    why_here_by: claude
    closes_gap: culture--g01
    publication_pref: pub--zahar--dialetica-do-esclarecimento--1985   # escolhida em 2026-10-10 (Etapa 1): única tradução brasileira; pesquisa na obra


  - movement: "III. O prolongamento contemporâneo"
    purpose: "O mesmo diagnóstico levado ao presente: desempenho, esgotamento,
              e o que acontece com a narrativa quando a informação a
              substitui."
    purpose_by: claude
    regions: [cultura-e-tecnica-contemporanea]


  - work: han--muedigkeitsgesellschaft
    role: critical-response
    demand: moderado
    why_here: "Quarto diagnóstico da coleção, e o primeiro que não acusa nem a
               perda da tradição nem o espetáculo: aqui o desgaste vem do
               próprio sujeito que se explora a si mesmo em nome do
               desempenho. Entra pela metade 'como se degrada' da pergunta."
    why_here_by: claude


  - work: han--die-krise-der-narration
    role: critical-response
    demand: moderado
    why_here: "Continuação direta do anterior, agora sobre a transmissão: o
               que se perde quando a narrativa cede lugar à informação. Toca a
               metade 'como se transmite' da pergunta, que nenhuma outra obra
               da coleção aborda de frente."
    why_here_by: claude

# ---------------------------------------------------------------------------
# ORDER_CHANGES — criado em 2026-09-19 pela proposta culture--sp02, aprovada.
# Cada entrada diz de onde a obra veio; desfazer é devolver cada uma à posição
# `from`. `original_order` continua a guardar a sua lista de três obras.
# ---------------------------------------------------------------------------
order_changes:
  - work: gregory--the-unintended-reformation
    kind: insert
    from: "não estava na biblioteca"
    to: "movimento II, logo antes de Adorno e Horkheimer"
    approved_by: voce
    date: 2026-10-13
    reason: "Inclusão aprovada por você; posição minha."
  - work: hume--of-the-standard-of-taste
    kind: insert
    from: "não estava na biblioteca"
    to: "movimento I, posição 3, entre aristoteles--poietike e
         kant--kritik-der-urteilskraft"
    approved_by: voce
    date: 2026-09-19
    reason: "Ordem cronológica do movimento (335 a.C., 1757, 1757, 1790) e
             ordem do argumento: o problema do gosto antes da resposta de
             Kant. Fecha culture--g03."
    reversible_by: "Remover a participação e o registro da obra."

  - work: burke--philosophical-enquiry-sublime-beautiful
    kind: insert
    from: "não estava na biblioteca"
    to: "movimento I, posição 4, depois de hume--of-the-standard-of-taste"
    approved_by: voce
    date: 2026-09-19
    reason: "Mesmo ano de Hume (1757), e depende dele na ordem de leitura: o
             problema do gosto vem antes da distinção entre belo e sublime.
             Complementar na lacuna, não a fecha sozinho."
    reversible_by: "Remover a participação e o registro da obra."

  - work: aristoteles--poietike
    kind: insert
    from: "não era membro desta coleção — já estava no acervo, em greco-roman"
    to: "movimento I, posição 2, entre suassuna--iniciacao-a-estetica e
         kant--kritik-der-urteilskraft"
    approved_by: voce
    date: 2026-09-19
    reason: "Participação nova de um registro existente, não compra. Reduz o
             salto de culture--g03 pela antiguidade: o movimento deixa de
             começar como se a reflexão sobre a arte nascesse em 1790. A
             lacuna CONTINUA aberta — o que falta ali é a discussão do século
             XVIII de que Kant é a resposta, e a Poética não a cobre."
    reversible_by: "Remover a participação; o registro canônico e a
                    participação em greco-roman não são afetados."

  - work: kant--kritik-der-urteilskraft
    kind: move
    from: "posição 5, depois dos quatro diagnósticos"
    to: "movimento I, posição 2, depois de suassuna--iniciacao-a-estetica"
    approved_by: voce
    date: 2026-09-19
    reason: "A virada que funda a estética moderna vem antes das obras que a
             pressupõem. Ordem cronológica dentro do movimento I: 1790."
  - work: nietzsche--zur-genealogie-der-moral
    kind: move
    from: "fim da sequência"
    to: "movimento I, posição 3"
    approved_by: voce
    date: 2026-09-19
    reason: "1887. A origem da suspeita sobre a proveniência dos valores."
  - work: weber--die-protestantische-ethik
    kind: move
    from: "fim da sequência"
    to: "movimento I, posição 4"
    approved_by: voce
    date: 2026-09-19
    reason: "1905. Cultura com consequência material, demonstrada."
  - work: freud--das-unbehagen-in-der-kultur
    kind: move
    from: "fim da sequência"
    to: "movimento I, posição 5"
    approved_by: voce
    date: 2026-09-19
    reason: "1930. Fecha a fundação e abre para o diagnóstico."
  - work: vargas-llosa--la-civilizacion-del-espectaculo
    kind: move
    from: "posição 2 da sua lista"
    to: "movimento II, posição 6 da sequência"
    approved_by: voce
    date: 2026-09-19
    reason: "Desce por efeito da fundação entrar antes. A ordem RELATIVA entre
             as suas três obras de diagnóstico não mudou."
  - work: scruton--culture-counts
    kind: move
    from: "posição 3 da sua lista"
    to: "movimento II, posição 7 da sequência"
    approved_by: voce
    date: 2026-09-19
    reason: "Mesma razão. Ordem relativa preservada."
  - work: lobo--entre-a-honra-e-o-nada
    kind: move
    from: "posição 4"
    to: "movimento II, posição 8 da sequência"
    approved_by: voce
    date: 2026-09-19
    reason: "Mesma razão. Ordem relativa preservada."
  - work: adorno-horkheimer--dialektik-der-aufklaerung
    kind: move
    from: "fim da sequência"
    to: "movimento II, posição 9 — imediatamente depois das três vozes"
    approved_by: voce
    date: 2026-09-19
    reason: "A causa rival vem logo depois das vozes com que está em tensão
             registrada, e não separada delas por dois livros."

paths: []                      # onze obras — a compressão começa a fazer sentido;
                               # ver review/culture.md §10

# TENSÕES — questões em disputa, à maneira da leitura sintópica de Mortimer
# Adler (Como Ler Livros, parte IV): a questão em termos neutros e a
# resposta de cada obra. `a` e `b` são as duas obras centrais (as checagens
# da build leem esses dois campos); `positions` traz a resposta de cada
# obra que toma posição, inclusive outras além de a e b. Respostas escritas
# pelo agente em 2026-10-14; ver config/curation-rules.md §2.10.
tensions:
  - a: vargas-llosa--la-civilizacion-del-espectaculo
    b: adorno-horkheimer--dialektik-der-aufklaerung
    about: "O que causa a degradação da cultura?"
    positions:
      - {work: vargas-llosa--la-civilizacion-del-espectaculo, answer: "O entretenimento, que tomou o lugar da cultura como valor central da sociedade."}
      - {work: adorno-horkheimer--dialektik-der-aufklaerung, answer: "A indústria cultural: a lógica da mercadoria e da produção em série aplicada à arte, que padroniza e domestica."}
      - {work: scruton--culture-counts, answer: "O abandono da tradição e o relativismo, sobretudo nas universidades, que deixaram de transmitir a alta cultura."}
      - {work: gregory--the-unintended-reformation, answer: "A ruptura da Reforma, que sem querer acabou com o acordo sobre a verdade e deixou o pluralismo sem um bem comum."}
      - {work: han--muedigkeitsgesellschaft, answer: "A sociedade do desempenho, em que cada um se explora e se esgota, e a informação toma o lugar da narração."}
  - a: weber--die-protestantische-ethik      # 2026-12-20, com a entrada de Henrich
    b: henrich--the-weirdest-people-in-the-world
    about: "O que fez o Ocidente moderno pensar e trabalhar como pensa?"
    positions:
      - {work: weber--die-protestantische-ethik, answer: "Uma ética religiosa: o protestantismo ascético, que fez do trabalho metódico um sinal da graça."}
      - {work: henrich--the-weirdest-people-in-the-world, answer: "A família: a Igreja medieval desfez os clãs com as regras de casamento, e a mente individualista veio daí; a Reforma só acelerou, pela leitura."}
  - a: hume--of-the-standard-of-taste
    b: kant--kritik-der-urteilskraft
    about: "O juízo sobre a beleza é só pessoal, ou pode valer para todos?"
    positions:
      - {work: hume--of-the-standard-of-taste, answer: "Nasce do sentimento, mas há um padrão: o juízo dos críticos de gosto apurado, pela prática, pela comparação e pela ausência de preconceito."}
      - {work: burke--philosophical-enquiry-sublime-beautiful, answer: "Vale para todos porque se apoia em sensações comuns a todos os homens; as diferenças vêm do conhecimento e da atenção."}
      - {work: kant--kritik-der-urteilskraft, answer: "É subjetivo, mas exige o acordo de todos, porque não depende de interesse nem de conceito: quem diz \"é belo\" fala como se falasse por todos."}
# 2026-10-14: a coleção tinha tensions: [] com a nota de que, com quatro obras,
# não havia amostra para tensões. Com dezesseis, há duas questões em disputa.

original_order: [suassuna--iniciacao-a-estetica,
                 vargas-llosa--la-civilizacion-del-espectaculo,
                 scruton--culture-counts]

structural_changes: []

updated: 2026-10-05
---

## Por que esta ordem

A coleção vai do fundamento ao diagnóstico, e do diagnóstico ao presente.

**Primeiro, o que é a cultura e o que ela vale (I).** Suassuna abre porque
responde à pergunta de base, o que é a arte, que as outras obras pressupõem.
Aristóteles, Hume, Burke e Kant dão os instrumentos clássicos para julgar uma
obra: forma, gosto, belo e sublime, juízo. Nietzsche, Weber e Freud fecham o
movimento com a suspeita moderna: de onde vêm esses valores, e o que a
cultura custa a quem vive nela.

**Depois, a disputa pela causa da perda (II).** Vargas Llosa, Scruton, Lobo,
Mello e Adorno concordam que algo se degradou, mas discordam sobre o porquê.
É essa discordância que dá sentido a lê-los juntos. Vargas Llosa descreve o
fenômeno; os seguintes argumentam por que ele importa e o atribuem a causas
diferentes.

**Por fim, o mesmo diagnóstico levado ao presente (III).** Han mostra o que o
cansaço e o excesso de informação fazem com a experiência e com a narrativa.

Vale saber: quase todas as obras refletem *sobre* a cultura. A coleção ainda
não tem obras de cultura propriamente ditas, nem histórias de uma cultura.

## Avaliação curatorial

Ver `review/culture.md`. Nenhuma lacuna foi registrada e nenhuma obra foi
proposta: com escopo em aberto, não há território declarado contra o qual medir
uma ausência. A obra acrescentada em 2026-09-06 traz duas observações
estruturais — o alargamento do eixo para além da arte, e a terceira voz
declinista sem contestação. Estão em `review/culture.md` §8, como observações,
não como lacunas.
