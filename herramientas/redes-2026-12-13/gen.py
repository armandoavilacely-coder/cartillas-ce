import re
F='file:///tmp/cce/fonts/'
logo=open('/tmp/cce/fix9/logo.svg').read()
def lg(w,h): return re.sub(r'width="\d+" height="\d+"','width="%d" height="%d"'%(w,h),logo)
FONTS='''@font-face{font-family:I;src:url(%sinter.woff2)}@font-face{font-family:PS;font-weight:700;src:url(%sps700.woff2)}@font-face{font-family:S;font-weight:700;src:url(%sserif7.woff2)}@font-face{font-family:M;font-weight:600;src:url(%smono6.woff2)}*{margin:0;box-sizing:border-box}'''%(F,F,F,F)
BASE='''body{width:1080px;height:1350px;overflow:hidden;background:#fff;font-family:I;color:#0B1B3F;position:relative}
.top{display:flex;align-items:center;gap:22px;padding:56px 64px 0}.top b{font:700 46px/1 S;letter-spacing:.03em;display:block}.top em{font:600 20px M;letter-spacing:.42em;color:#0F8F86;font-style:normal;display:block;margin-top:10px}
.band{margin:40px 0 0;background:#0B1B3F;padding:34px 64px 40px}
.tag{display:inline-block;background:#F6C445;color:#0B1B3F;font:700 34px/1 PS;padding:12px 22px;border-radius:12px;letter-spacing:.02em}
.band h1{color:#fff;font:700 84px/1.02 PS;margin-top:26px}.band h1 span{color:#2DD4BF}
.ft{position:absolute;left:0;right:0;bottom:0;background:#F6C445;padding:26px 64px;display:flex;justify-content:space-between;align-items:center}
.ft .u{font:700 44px S}.ft .u span{color:#0F6E68}.ft .d{font:700 28px PS;text-align:right}
'''
head='<div class="top">%s<div><b>CONCURSOS</b><em>DEL ESTADO</em></div></div>'%lg(118,110)
foot='<div class="ft"><div class="u">concursosdelestado<span>.com</span></div><div class="d">WhatsApp<br>316 698 2472</div></div>'
doc='''<!doctype html><meta charset="utf-8"><style>%s%s
.big{margin:50px 64px 0;display:flex;align-items:center;gap:34px}
.one{flex:none;width:260px;height:260px;border-radius:50%%;background:#2DD4BF;display:grid;place-items:center;font:700 200px/1 PS;color:#0B1B3F;box-shadow:12px 12px 0 #0B1B3F}
.big p{font:700 50px/1.12 PS}.big p span{color:#C0392B}
ul{list-style:none;margin:48px 64px 0;padding:0}li{display:flex;gap:18px;font:600 36px/1.25 I;margin-bottom:26px}li i{flex:none;width:50px;height:50px;border-radius:50%%;background:#12A05A;color:#fff;font:700 30px/50px PS;text-align:center;font-style:normal}
</style>%s<div class="band"><span class="tag">CONCURSO DOCENTE 2026</span><h1>¿Ya escogiste<br><span>tu OPEC?</span></h1></div>
<div class="big"><div class="one">1</div><p>Solo puedes inscribirte a <span>UN</span> empleo.<br>Escógelo bien.</p></div>
<ul><li><i>✓</i>Que el cargo sea el tuyo</li><li><i>✓</i>Tu entidad territorial</li><li><i>✓</i>Cuántas vacantes ofrece</li></ul>
%s'''%(FONTS,BASE,head,foot)
pgn='''<!doctype html><meta charset="utf-8"><style>%s%s
.q{margin:44px 64px 0;font:600 38px/1.3 I}.q b{font-family:PS}
.ops{display:flex;gap:26px;margin:44px 64px 0}.op{flex:1;border:5px solid #0B1B3F;border-radius:22px;padding:26px 0 22px;text-align:center}.op b{display:block;font:700 34px/1 PS;color:#0F8F86}.op span{display:block;font:700 92px/1.05 PS;margin-top:10px}.op small{font:600 28px I}
.hint{margin:40px 64px 0;font:700 36px/1.2 PS;color:#C0392B}
</style>%s<div class="band"><span class="tag">PROCURADURÍA 2026 · CASO TIPO EXAMEN</span><h1>¿10, 15 o<br><span>30 días?</span></h1></div>
<p class="q">Eres sustanciador. Un ciudadano pide <b>copias de un expediente</b> sin reserva legal. ¿Cuál es el plazo para responder?</p>
<div class="ops"><div class="op"><b>A</b><span>15</span><small>días hábiles</small></div><div class="op"><b>B</b><span>10</span><small>días hábiles</small></div><div class="op"><b>C</b><span>30</span><small>días hábiles</small></div></div>
<p class="hint">👇 La respuesta está en la publicación</p>
%s'''%(FONTS,BASE,head,foot)
open('doc.html','w').write(doc);open('pgn.html','w').write(pgn)
