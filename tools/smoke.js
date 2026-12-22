// ---------------------------------------------------------------------------
// tools/smoke.js — percorre a interface inteira e reprova se algo quebrou.
//
//     node tools/smoke.js            (depois de python3 tools/build.py)
//
// É a rede de segurança para mexer na interface (estilos, componentes,
// telas): roda em segundos e diz exatamente onde quebrou.
//
// O que confere, em computador (1280px) e celular (390px):
//   1. Toda tela abre sem erro de JavaScript e sem "Erro ao renderizar".
//      São as telas fixas e todas as obras, coleções, conversas, autores e
//      publicações, mais uma busca.
//   2. Todo link interno (#/...) aponta para algo que existe.
//   3. No celular, nenhuma tela passa da largura da janela.
//   4. Os temas claro e escuro abrem nas telas principais.
//
// Precisa do Playwright (npm i playwright; npx playwright install chromium).
// ---------------------------------------------------------------------------
const path = require('path');
const { chromium } = require('playwright');

const FILE = 'file://' + path.resolve(__dirname, '..', '_generated', 'bibliotheca.html');
const FIXED = ['', 'catalogo', 'colecoes', 'conversas', 'autores', 'publicacoes',
               'leitura', 'plano', 'estado', 'revisao', 'busca/republica'];

(async () => {
  const browser = await chromium.launch();
  const problems = [];
  let visited = 0;
  for (const [label, viewport] of [['computador', { width: 1280, height: 900 }],
                                   ['celular', { width: 390, height: 844 }]]) {
    const page = await browser.newPage({ viewport });
    let jsErr = [];
    page.on('pageerror', e => jsErr.push(e.message));
    page.on('dialog', d => d.dismiss());
    await page.goto(FILE + '#/');
    await page.waitForFunction(() => typeof D !== 'undefined' && document.querySelector('#view'));
    const routes = await page.evaluate(fixed => {
      const enc = encodeURIComponent;
      return [...fixed,
        ...Object.keys(D.works).map(id => 'obra/' + enc(id)),
        ...Object.keys(D.collections).map(id => 'colecao/' + enc(id)),
        ...Object.keys(D.conversations || {}).map(id => 'conversa/' + enc(id)),
        ...Object.values(D.authors).filter(a => (a.works || []).length).map(a => 'autor/' + enc(a.id)),
        ...Object.keys(D.publications).map(id => 'publicacao/' + enc(id))];
    }, FIXED);
    for (const r of routes) {
      jsErr = [];
      const res = await page.evaluate(r => {
        location.hash = '#/' + r;
        if (typeof render === 'function') render();
        const v = document.querySelector('#view');
        const txt = v ? v.innerText : '';
        const bad = [];
        if (!txt.trim()) bad.push('tela vazia');
        for (const m of ['Erro ao renderizar', 'Rota desconhecida', 'não encontrad'])
          if (txt.includes(m)) bad.push('mostra "' + m + '"');
        const ex = {obra: D.works, colecao: D.collections, conversa: D.conversations || {},
                    autor: D.authors, publicacao: D.publications};
        for (const a of document.querySelectorAll('#view a[href^="#/"]')) {
          const [k, ...rest] = a.getAttribute('href').slice(2).split('/');
          const id = decodeURIComponent(rest.join('/'));
          if (ex[k] && !ex[k][id]) bad.push('link quebrado: ' + a.getAttribute('href'));
        }
        if (innerWidth < 500 && document.documentElement.scrollWidth > innerWidth + 1)
          bad.push('passa da largura da tela (' + document.documentElement.scrollWidth + 'px)');
        return bad;
      }, r);
      if (jsErr.length) res.push('erro de JavaScript: ' + jsErr[0]);
      for (const b of [...new Set(res)]) problems.push(`${label} · #/${decodeURIComponent(r)} → ${b}`);
      visited++;
    }
    for (const theme of ['light', 'dark']) {
      for (const r of ['', 'colecoes', 'conversas', 'plano']) {
        jsErr = [];
        await page.evaluate(([t, r]) => { document.documentElement.dataset.theme = t; location.hash = '#/' + r; render(); }, [theme, r]);
        if (jsErr.length) problems.push(`${label} · tema ${theme} · #/${r} → erro de JavaScript: ${jsErr[0]}`);
      }
    }
    await page.close();
  }
  await browser.close();
  if (problems.length) {
    console.log('✖ interface: %d problema(s) em %d telas visitadas', problems.length, visited);
    for (const p of problems.slice(0, 60)) console.log('   !', p);
    if (problems.length > 60) console.log('   … e mais %d', problems.length - 60);
    process.exit(1);
  }
  console.log('✓ interface: %d telas visitadas, nenhum erro, nenhum link quebrado', visited);
})().catch(e => { console.error(e); process.exit(1); });
