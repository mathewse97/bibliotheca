# A interface — mapa para mexer sem quebrar

Escrito em 2026-12-22, a pedido do Mathews. Agora o foco são as funcionalidades
e a experiência de uso. O ajuste geral do visual virá depois, e este arquivo
prepara esse trabalho: diz onde cada coisa mora e como saber que nada quebrou.

## 1 · Onde cada coisa mora

| Arquivo | O que tem |
|---|---|
| `tools/ui.styles.css` | **Todo o visual:** cores, fontes, espaçamentos e componentes. Trocar o visual é trocar este arquivo. |
| `tools/ui.template.html` | Estrutura e comportamento: telas, navegação, busca e o que cada tela mostra. |
| `tools/build.py` | Junta os dois arquivos com os dados em `_generated/bibliotheca.html`. |
| `tools/smoke.js` | O teste que percorre a interface inteira (§4). |
| `config/interface-rules.md` | As decisões do Mathews sobre a interface. Elas valem para qualquer visual novo. |

## 2 · Arquitetura da informação

**Acervo**
- **Visão geral:** números, coleções e conversas.
- **Catálogo:** todas as obras, com filtros.
- **Coleções → Coleção:** um argumento em sequência, organizado em movimentos.
- **Conversas → Conversa:** uma pergunta com obras de coleções diferentes, sem sequência (§21 das regras).
- **Autores → Autor**
- **Publicações → Publicação:** edições, capas e compra.

**Você**
- Leitura e acervo.
- Guia do ano.
- Estado pessoal.

**Curadoria**
- Decisões.

**Página da obra**, nesta ordem:
1. Sobre a obra.
2. Antes de ler (§20).
3. Como ler.
4. Nas coleções.
5. Nas conversas.
6. Edições.
7. Relações.
8. Sua leitura.

**Fluxos que precisam continuar funcionando em qualquer visual:**
- **Da obra para fora:** a obra leva às coleções e às conversas onde está. Leva também ao que precisa ter lido e ao que ajuda ter lido. Cada edição leva à compra.
- **Da coleção para dentro:** a coleção leva às obras e às conversas que passam por ela.
- **Da conversa para os dois lados:** a conversa leva às obras e às coleções onde cada obra mora.
- **Busca:** acha obras, coleções, conversas, autores e edições.
- **Navegação:** a trilha e o "Voltar" são da Bibliotheca, não do navegador. Por isso nunca levam para fora da página.

## 3 · Componentes

Cada componente é uma função no template mais as classes no arquivo de estilos. Para mudar a aparência, mexa nas classes. Mude a função só se a informação mudar.

| Componente | Função | Classes |
|---|---|---|
| Cabeçalho de página | (em cada tela) | `.ph`, `.eyebrow`, `.sub` |
| Linha de lista | `rowWork` | `.rows`, `.row`, `.n`, `.t`, `.meta` |
| Capa | `thumbWork`, `coverImg` | `.cover`, `.nothumb` |
| Selo | (vários) | `.b`, `.b.ok`, `.b.core`, `.b.lit` |
| Cartão de coleção | `collCard` | `.cgrid`, `.ccard` |
| Cartão de conversa | `convCard` | `.cvlist`, `.cvl` |
| Página da conversa | `vConversa` | `.cvh`, `.cvgrp`, `.cvcards`, `.cvcard` |
| Antes de ler | `antesBlock` | `.deplbl`, `.row.dep.must` |
| Painel lateral | `railObra`, `railColecao`, `railHome` | `.rail`, `.rcard` |
| Trilha e Voltar | `ctxBar` | `.ctx`, `.back`, `.crumb` |
| Menu e barra do celular | `nav`, `tabbar` | `.side`, `.tabbar` |
| Guia do ano (proposta C) | `vPlano`, `gpHero`, `gpColumn`, `gpFios`, `gpTimeline`, `gpEdit` | `.gp2`, `.ghx`, `.gtrio2`, `.gcolumn`, `.gvia` |
| Cabeçalho das telas de lista, autor, edição | `pageHead`, `vAutor`, `vPub` | `.phd`, `.agrid`, `.acard`, `.pubhead` |
| Início (visual escuro e dourado) | `vHome`, `bustCard` | `.hhero`, `.bgrid`, `.bcard` |
| Alto da coleção e nichos | `collHero`, `collNichos` | `.chero`, `.cinfo`, `.nichos`, `.nicho` |
| Galeria dos movimentos | `galOpen`, `galRender`, `galSlide`, `galRuler` | `.gal`, `.gsala`, `.gobra`, `.gruler` |
| Página da obra (alto, leitura, relações) | `obraHero`, `obraLer`, `lerItens`, `obraRels` | `.ohero`, `.ostage`, `.ofact`, `.oread`, `.orels` |

**Visual escuro e dourado (2026-12-26):** a última camada de `tools/ui.styles.css` redefine as variáveis e acrescenta o Início, o alto da coleção, os nichos e a galeria (`config/interface-rules.md` §22).

**Cores e fontes** são variáveis CSS (`--ink`, `--surface`, `--accent`, `--serif` e as outras). Elas estão definidas no bloco `:root` do arquivo de estilos, com uma versão para o tema escuro e outra para o claro.

**Ainda não está pronto:** restam cerca de 100 cores escritas direto nas regras, fora das variáveis. Elas vêm de camadas antigas do visual. Passá-las para variáveis é a primeira tarefa do ajuste geral. Depois disso, um design system novo passa a ser só um bloco `:root` novo.

## 4 · Como saber que nada quebrou

```bash
python3 tools/build.py && python3 tools/check.py && node tools/smoke.js
```

O `smoke.js` abre todas as telas em computador e em celular: as telas fixas e todas as obras, coleções, conversas, autores e publicações. Hoje são cerca de 1.500 telas, em 15 segundos. Ele reprova quando:
- uma tela dá erro ou fica vazia;
- um link interno aponta para algo que não existe;
- uma tela do celular passa da largura da janela.

Ele também roda no GitHub a cada PR. Um visual que quebre qualquer tela não entra.
