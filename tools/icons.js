// Gera os ícones PNG do aplicativo a partir de images/favicon.svg. Rodar só
// quando o favicon mudar:  node tools/icons.js
// Usa o Chromium do Playwright; os PNG ficam em images/ e entram no
// repositório, para a build não depender de navegador.
//
// Abertura do aplicativo (decisão do Mathews, 2026-12-05): o Android pinta a
// tela de abertura com UMA cor lisa (background_color do manifesto) e o ícone
// "any" no centro. Por isso há dois desenhos:
//   icon-192/512.png  ("any")      o desenho branco sobre o azul liso SPLASH,
//                                  sem cantos: some no fundo e só o desenho aparece;
//   icon-maskable-512.png          o degradê ocupando tudo, desenho na área segura;
//                                  é o ícone da tela inicial, que o Android recorta.
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
const SPLASH = '#093E9C';   // o tom do meio do degradê (#012F67 → #114ED1); igual em tools/pages.py
(async () => {
  const root = path.dirname(__dirname);
  const svg = fs.readFileSync(path.join(root, 'images/favicon.svg'), 'utf8');
  const d = svg.match(/<path[^>]* d="([^"]+)"/)[1];
  const grad = '<linearGradient id="g" x1="0" y1="12" x2="24" y2="12" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#012f67"/><stop offset="1" stop-color="#114ed1"/></linearGradient>';
  const flat = n => `<svg width="${n}" height="${n}" viewBox="0 0 24 24"><rect width="24" height="24" fill="${SPLASH}"/><path fill="#fff" d="${d}"/></svg>`;
  const mask = n => `<svg width="${n}" height="${n}" viewBox="0 0 24 24"><defs>${grad}</defs><rect width="24" height="24" fill="url(#g)"/><g transform="translate(12 12) scale(.8) translate(-12 -12)"><path fill="#fff" d="${d}"/></g></svg>`;
  const b = await chromium.launch();
  for (const [name, n, f] of [['icon-192', 192, flat], ['icon-512', 512, flat], ['icon-maskable-512', 512, mask]]) {
    const p = await b.newPage({viewport: {width: n, height: n}});
    await p.setContent(`<html><body style="margin:0">${f(n)}</body></html>`);
    await p.screenshot({path: path.join(root, `images/${name}.png`)});
    console.log(`images/${name}.png`);
  }
  await b.close();
})();
