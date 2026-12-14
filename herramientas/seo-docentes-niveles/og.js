const {chromium}=require('playwright');const fs=require('fs');
const L=[['dpp','Preescolar','y primaria','Concurso docente 2026: tu cargo explicado con la norma'],['dsm','Secundaria','y media','Concurso docente 2026: las 12 áreas, una por página'],['dor','Docente','orientador','Concurso docente 2026: funciones, ruta y casos'],['ddi','Directivos','docentes','Rector, coordinador y director rural: concurso 2026']];
const logo=fs.readFileSync('/tmp/cce/ruta/logo.svg','utf8');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:630}});
for(const [k,a,c,s] of L){const img='data:image/png;base64,'+fs.readFileSync(`og-ebook-${k}-portada.png`).toString('base64');
fs.writeFileSync(`/tmp/cce/seo/img/og-${k}.html`,`<html><head><style>@font-face{font-family:I;src:url(file:///tmp/cce/fonts/inter.woff2)}@font-face{font-family:PS;font-weight:700;src:url(file:///tmp/cce/fonts/ps700.woff2)}@font-face{font-family:S;font-weight:700;src:url(file:///tmp/cce/fonts/serif7.woff2)}@font-face{font-family:M;font-weight:600;src:url(file:///tmp/cce/fonts/mono6.woff2)}
body{margin:0;width:1200px;height:630px;background:radial-gradient(520px 420px at 900px 120px,rgba(45,212,191,.28),transparent 70%),linear-gradient(150deg,#0B1B3F,#0A2A63 60%,#0B1B3F);color:#fff;font-family:I;position:relative;overflow:hidden}
.br{position:absolute;left:70px;top:56px;display:flex;align-items:center;gap:22px}.ic{width:80px;height:80px;background:#fff;border-radius:16px;display:grid;place-items:center}.br b{font:700 30px/1 S;letter-spacing:.03em;display:block}.br em{font:600 16px M;letter-spacing:.42em;color:#2DD4BF;font-style:normal;display:block;margin-top:10px}
.bd{position:absolute;left:70px;top:176px;background:#F6C445;color:#0B1B3F;font:700 40px PS;padding:10px 22px;border-radius:12px}
h1{position:absolute;left:70px;top:262px;margin:0;font:700 66px/1.05 PS}h1 span{color:#F6C445}
.s{position:absolute;left:70px;top:418px;font-size:23px;color:#C9D4EA;width:640px}
.u{position:absolute;left:70px;bottom:46px;font:700 30px S}.u span{color:#2DD4BF}
img{position:absolute;right:92px;top:56px;width:330px;border-radius:10px;box-shadow:14px 14px 0 #2DD4BF,0 20px 50px rgba(0,0,0,.4);transform:rotate(3deg)}</style></head><body>
<div class="br"><div class="ic">${logo.replace('width="70" height="66"','width="60" height="56"')}</div><div><b>CONCURSOS</b><em>DEL ESTADO</em></div></div><div class="bd">EBOOK GRATIS</div><h1>${a}<br><span>${c}</span></h1><div class="s">${s}</div><div class="u">concursos<span>delestado</span>.com</div><img src="${img}"></body></html>`);await p.goto(`file:///tmp/cce/seo/img/og-${k}.html`);
await p.waitForTimeout(500);await p.screenshot({path:`og-ebook-${k}.png`});}
await b.close();})();
