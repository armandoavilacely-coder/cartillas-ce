import re,base64
exec(open('gen2.py').read().split("doc='''")[0])
cov='data:image/png;base64,'+base64.b64encode(open('cover_crop.png','rb').read()).decode()
eb='''<!doctype html><meta charset="utf-8"><style>%s%s
.eb{position:relative;display:inline-block;margin:40px 0 0 52px;background:#F6C445;color:#0B1B3F;font:700 128px/1 PS;padding:16px 34px 22px;border-radius:22px;transform:rotate(-3deg);box-shadow:0 12px 0 #B8891A,0 30px 50px rgba(0,0,0,.35)}
h1{margin-top:34px;font-size:80px}h1 span{color:#F6C445}
.sub{position:relative;margin:16px 60px 0;font:600 30px I;color:#BFD0F0}
.bk{position:absolute;left:60px;top:690px;width:400px;transform:rotate(-6deg);filter:drop-shadow(0 34px 50px rgba(0,0,0,.55))}
.bk img{width:100%%;display:block;border-radius:12px}
.bk:before{content:"";position:absolute;inset:0;transform:translate(22px,18px) rotate(4deg);background:#2DD4BF;border-radius:14px;z-index:-1}
ul{position:absolute;left:500px;right:50px;top:700px;list-style:none;padding:0}
li{display:flex;gap:14px;align-items:flex-start;background:rgba(255,255,255,.09);border:2px solid rgba(255,255,255,.2);border-radius:18px;padding:16px 18px;margin-bottom:16px;font:700 27px/1.2 PS}
li i{flex:none;width:42px;height:42px;border-radius:50%%;background:#12A05A;display:grid;place-items:center;font:700 24px PS;font-style:normal}
.pdf{position:absolute;left:70px;top:1150px;background:#E8443A;color:#fff;font:700 26px PS;padding:10px 18px;border-radius:12px;transform:rotate(-4deg)}
</style>%s<span class="eb">EBOOK GRATIS</span><h1>Tus documentos<br><span>también compiten</span></h1><p class="sub">Concurso docente 2026: soportes, SIMO y antecedentes</p>
<div class="bk"><img src="%s"></div>
<ul><li><i>✓</i>La fecha de corte: qué cuenta y qué no</li><li><i>✓</i>Qué debe decir cada certificado</li><li><i>✓</i>Cuántos puntos da cada cosa, por cargo</li><li><i>✓</i>Lista de chequeo y 12 errores a evitar</li></ul>
<div class="pdf">17 páginas · PDF</div>
%s'''%(FONTS,BASE,head,cov,foot)
open('ebook.html','w').write(eb)
