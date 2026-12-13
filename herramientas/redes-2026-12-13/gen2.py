import re
F='file:///tmp/cce/fonts/'
logo=open('/tmp/cce/fix9/logo.svg').read()
def lg(w,h): return re.sub(r'width="\d+" height="\d+"','width="%d" height="%d"'%(w,h),logo)
FONTS='''@font-face{font-family:I;src:url(%sinter.woff2)}@font-face{font-family:PS;font-weight:700;src:url(%sps700.woff2)}@font-face{font-family:PS6;src:url(%sps600.woff2)}@font-face{font-family:S;font-weight:700;src:url(%sserif7.woff2)}@font-face{font-family:M;font-weight:600;src:url(%smono6.woff2)}*{margin:0;box-sizing:border-box}'''%(F,F,F,F,F)
BASE='''body{width:1080px;height:1350px;overflow:hidden;font-family:I;color:#fff;position:relative;
background:radial-gradient(620px 520px at 980px 120px,rgba(45,212,191,.35),transparent 70%),radial-gradient(700px 600px at 60px 1250px,rgba(246,196,69,.22),transparent 70%),linear-gradient(160deg,#0A1636 0%,#0E2A66 55%,#0A1636 100%)}
body:before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.09) 1.6px,transparent 1.7px);background-size:34px 34px;mask-image:linear-gradient(180deg,#000 0%,transparent 75%)}
.top{position:relative;display:flex;align-items:center;gap:18px;padding:48px 60px 0}.top .ic{width:96px;height:90px;background:#fff;border-radius:20px;display:grid;place-items:center;box-shadow:0 10px 30px rgba(0,0,0,.35)}
.top b{font:700 40px/1 S;letter-spacing:.03em;display:block}.top em{font:600 17px M;letter-spacing:.42em;color:#2DD4BF;font-style:normal;display:block;margin-top:9px}
.tag{position:relative;display:inline-block;margin:44px 0 0 60px;background:#F6C445;color:#0B1B3F;font:700 30px/1 PS;padding:12px 20px;border-radius:12px;box-shadow:0 8px 0 #B8891A}
h1{position:relative;margin:26px 60px 0;font:700 98px/.98 PS;letter-spacing:-.01em;text-shadow:0 6px 24px rgba(0,0,0,.35)}h1 span{color:#2DD4BF}
.ft{position:absolute;left:0;right:0;bottom:0;background:#F6C445;color:#0B1B3F;padding:24px 60px;display:flex;justify-content:space-between;align-items:center;box-shadow:0 -10px 30px rgba(0,0,0,.25)}
.ft .u{font:700 42px S}.ft .u span{color:#0F6E68}.ft .d{display:flex;align-items:center;gap:12px;font:700 30px PS}.ft .d i{width:50px;height:50px;border-radius:50%;background:#12A05A;display:grid;place-items:center;font-style:normal}
'''
WA='<i><svg width="30" height="30" viewBox="0 0 24 24" fill="#fff"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.3.5-.4.4c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.2.1.8-.1 1.4z"/></svg></i>'
head='<div class="top"><div class="ic">%s</div><div><b>CONCURSOS</b><em>DEL ESTADO</em></div></div>'%lg(70,66)
foot='<div class="ft"><div class="u">concursosdelestado<span>.com</span></div><div class="d">%s316 698 2472</div></div>'%WA

doc='''<!doctype html><meta charset="utf-8"><style>%s%s
.stage{position:absolute;left:0;right:0;top:560px;height:640px}
.card{position:absolute;left:70px;top:30px;width:560px;background:#fff;color:#0B1B3F;border-radius:26px;padding:30px 34px 34px;transform:rotate(-4deg);box-shadow:0 40px 70px rgba(0,0,0,.45),0 0 0 8px rgba(255,255,255,.12)}
.card .bar{display:flex;align-items:center;gap:10px;font:700 20px M;letter-spacing:.16em;color:#0F8F86}.card .bar i{width:14px;height:14px;border-radius:50%%;background:#F6C445;display:inline-block}
.card h3{font:700 54px/1 PS;margin-top:16px}.card h3 span{color:#0F8F86}
.row{display:flex;justify-content:space-between;border-top:2px dashed #D5DCEA;margin-top:22px;padding-top:18px;font:600 26px I;color:#44506B}.row b{font:700 30px PS;color:#0B1B3F}
.btn{margin-top:26px;background:#0B1B3F;color:#fff;border-radius:16px;padding:18px;text-align:center;font:700 28px PS}
.card2{position:absolute;left:120px;top:0;width:520px;height:420px;background:#2DD4BF;border-radius:26px;transform:rotate(5deg);opacity:.9}
.card3{position:absolute;left:150px;top:-20px;width:500px;height:420px;background:#F6C445;border-radius:26px;transform:rotate(11deg);opacity:.85}
.stamp{position:absolute;right:58px;top:20px;width:330px;height:330px;border-radius:50%%;background:#E8443A;display:grid;place-items:center;text-align:center;transform:rotate(10deg);box-shadow:0 24px 50px rgba(0,0,0,.4),inset 0 0 0 10px rgba(255,255,255,.25)}
.stamp div{font:700 34px/1.05 PS;color:#fff}.stamp b{display:block;font:700 150px/0.9 PS}
.chk{position:absolute;right:60px;top:380px;width:360px}
.chk div{display:flex;align-items:center;gap:14px;background:rgba(255,255,255,.1);border:2px solid rgba(255,255,255,.22);border-radius:18px;padding:16px 18px;margin-bottom:14px;font:700 27px/1.15 PS;backdrop-filter:blur(4px)}
.chk i{flex:none;width:44px;height:44px;border-radius:50%%;background:#12A05A;display:grid;place-items:center;font:700 26px PS;font-style:normal}
</style>%s<span class="tag">CONCURSO DOCENTE 2026</span><h1>¿Ya escogiste<br><span>tu OPEC?</span></h1>
<div class="stage"><div class="card3"></div><div class="card2"></div>
<div class="card"><div class="bar"><i></i>SIMO · OPEC</div><h3>Docente de <span>primaria</span></h3>
<div class="row">Entidad territorial<b>Tu municipio</b></div><div class="row">Vacantes<b>Revisa cuántas</b></div><div class="btn">Inscribirme a este empleo</div></div>
<div class="stamp"><div>SOLO<b>1</b>EMPLEO</div></div>
<div class="chk"><div><i>✓</i>Tu cargo exacto</div><div><i>✓</i>Tu entidad</div><div><i>✓</i>Las vacantes</div></div></div>
%s'''%(FONTS,BASE,head,foot)

pgn='''<!doctype html><meta charset="utf-8"><style>%s%s
.q{position:relative;margin:34px 60px 0;background:rgba(255,255,255,.08);border-left:8px solid #2DD4BF;border-radius:0 20px 20px 0;padding:22px 26px;font:600 33px/1.3 I}.q b{font-family:PS;color:#F6C445}
.ops{position:absolute;left:60px;right:60px;top:790px;display:flex;gap:24px}
.op{flex:1;background:#fff;color:#0B1B3F;border-radius:26px;padding:22px 0 24px;text-align:center;box-shadow:0 22px 40px rgba(0,0,0,.4)}
.op:nth-child(1){transform:rotate(-4deg) translateY(12px)}.op:nth-child(2){transform:translateY(-14px)}.op:nth-child(3){transform:rotate(4deg) translateY(12px)}
.op b{display:inline-block;width:54px;height:54px;border-radius:50%%;background:#0B1B3F;color:#F6C445;font:700 30px/54px PS}.op span{display:block;font:700 112px/1 PS;margin-top:8px}.op small{font:700 26px PS;color:#44506B}

.cal{position:absolute;right:90px;top:250px;width:230px;transform:rotate(8deg);filter:drop-shadow(0 20px 30px rgba(0,0,0,.45))}
.hint{position:absolute;left:0;right:0;top:1100px;text-align:center;font:700 34px PS;color:#F6C445}
.ring{position:absolute;right:-60px;top:170px;width:420px;height:420px;border-radius:50%%;border:40px solid rgba(45,212,191,.15)}
</style>%s<div class="ring"></div><span class="tag">PROCURADURÍA 2026 · CASO TIPO EXAMEN</span><h1>¿10, 15 o<br><span>30 días?</span></h1>
<svg class="cal" viewBox="0 0 200 210"><rect x="6" y="26" width="188" height="178" rx="22" fill="#fff"/><rect x="6" y="26" width="188" height="56" rx="22" fill="#E8443A"/><rect x="6" y="60" width="188" height="22" fill="#E8443A"/><rect x="46" y="8" width="16" height="44" rx="8" fill="#0B1B3F"/><rect x="138" y="8" width="16" height="44" rx="8" fill="#0B1B3F"/><text x="100" y="72" font-family="PS" font-size="28" fill="#fff" text-anchor="middle" font-weight="700">PLAZO</text><text x="100" y="178" font-family="PS" font-size="96" fill="#0B1B3F" text-anchor="middle" font-weight="700">?</text></svg>
<p class="q">Eres sustanciador. Un ciudadano pide <b>copias de un expediente</b> sin reserva legal. ¿Cuál es el plazo para responder?</p>
<div class="ops"><div class="op"><b>A</b><span>15</span><small>días hábiles</small></div><div class="op"><b>B</b><span>10</span><small>días hábiles</small></div><div class="op"><b>C</b><span>30</span><small>días hábiles</small></div></div>
<p class="hint">👇 Déjanos tu respuesta en los comentarios</p>
%s'''%(FONTS,BASE,head,foot)
open('doc.html','w').write(doc);open('pgn.html','w').write(pgn)
