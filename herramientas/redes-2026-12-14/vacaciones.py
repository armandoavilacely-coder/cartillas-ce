# Pieza «No lo dejes para última hora: 30 min al día en vacaciones» por concurso (14-dic-2026)
import re
N='/tmp/cce/node_modules/@fontsource/'; I='/home/claude/cartillas-ce/herramientas/piezas-3d/iconos/'
logo=re.sub(r'width="\d+" height="\d+"','width="58" height="54"',open('/tmp/cce/logo.svg').read(),count=1)
F=f'''@font-face{{font-family:I;src:url(file://{N}inter/files/inter-latin-500-normal.woff2)}}@font-face{{font-family:I;font-weight:700;src:url(file://{N}inter/files/inter-latin-700-normal.woff2)}}
@font-face{{font-family:PS;font-weight:800;src:url(file://{N}plus-jakarta-sans/files/plus-jakarta-sans-latin-800-normal.woff2)}}@font-face{{font-family:PS;font-weight:700;src:url(file://{N}plus-jakarta-sans/files/plus-jakarta-sans-latin-700-normal.woff2)}}
@font-face{{font-family:S;font-weight:700;src:url(file://{N}source-serif-4/files/source-serif-4-latin-700-normal.woff2)}}@font-face{{font-family:M;font-weight:600;src:url(file://{N}jetbrains-mono/files/jetbrains-mono-latin-600-normal.woff2)}}'''
def pieza(fn,word,a,b,acc,size):
    h=f'''<!doctype html><meta charset="utf-8"><style>{F}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:I;color:#fff;
background:radial-gradient(620px 520px at 820px 700px,rgba(255,255,255,.16),transparent 70%),radial-gradient(700px 500px at 100px 1200px,rgba(0,0,0,.25),transparent 70%),linear-gradient(165deg,{a} 0%,{b} 100%)}}
body:before{{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.07) 1.6px,transparent 1.7px);background-size:34px 34px}}
.top{{position:absolute;left:72px;top:56px;display:flex;align-items:center;gap:16px}}.ic{{width:72px;height:72px;background:#fff;border-radius:16px;display:grid;place-items:center}}
.nm b{{font:700 31px/1 S;letter-spacing:.03em;display:block}}.nm em{{font:600 13px M;letter-spacing:.45em;color:#2DD4BF;font-style:normal;display:block;margin-top:9px}}
.pill{{position:absolute;right:72px;top:68px;background:#fff;color:{b};border-radius:30px;padding:12px 22px;font:800 21px PS;letter-spacing:.1em}}
.word{{position:absolute;left:68px;top:150px;font:800 {size}px/1 PS;color:{acc};text-shadow:0 6px 0 rgba(0,0,0,.28),0 18px 30px rgba(0,0,0,.3)}}
h1{{position:absolute;left:72px;right:72px;top:300px;font:800 64px/1.05 PS}}
.sub{{position:absolute;left:72px;right:72px;top:450px;font:500 31px/1.35 I;color:rgba(255,255,255,.86)}}.sub b{{color:{acc};font-weight:700}}
.reloj{{position:absolute;left:72px;top:560px;width:380px;height:380px;border-radius:50%;background:conic-gradient({acc} 0 50%,rgba(255,255,255,.14) 50% 100%);box-shadow:0 24px 50px rgba(0,0,0,.4)}}
.reloj:after{{content:"";position:absolute;inset:34px;border-radius:50%;background:linear-gradient(160deg,#fff,#E9EEF6);box-shadow:inset 0 6px 14px rgba(0,0,0,.15)}}
.rt{{position:absolute;left:72px;top:560px;width:380px;height:380px;display:grid;place-items:center;text-align:center;z-index:2;color:{b}}}
.rt b{{display:block;font:800 150px/.9 PS}}.rt span{{display:block;font:800 34px PS;letter-spacing:.04em}}.rt small{{display:block;font:700 24px I;color:#5B6475;margin-top:6px}}
.hg{{position:absolute;left:372px;top:540px;width:130px;z-index:3;filter:drop-shadow(0 16px 18px rgba(0,0,0,.4));transform:rotate(12deg)}}
.lst{{position:absolute;left:530px;right:72px;top:585px;display:grid;gap:18px}}
.it{{display:flex;align-items:center;gap:18px;background:rgba(255,255,255,.1);border:1.5px solid rgba(255,255,255,.2);border-radius:22px;padding:16px 18px}}
.it img{{width:64px;height:64px;flex:none;filter:drop-shadow(0 6px 8px rgba(0,0,0,.3))}}.it b{{display:block;font:800 27px/1.15 PS}}.it span{{display:block;font:500 21px/1.3 I;color:rgba(255,255,255,.8);margin-top:3px}}
.dato{{position:absolute;left:72px;right:72px;top:990px;background:rgba(0,0,0,.22);border-radius:22px;padding:20px 26px;font:500 27px/1.35 I;text-align:center}}.dato b{{color:{acc};font-weight:800}}
.btn{{position:absolute;left:50%;transform:translateX(-50%);top:1124px;white-space:nowrap;background:linear-gradient(#FFE25A,#FFCC00);color:#1C2230;border-radius:40px;padding:18px 34px;font:800 30px PS;box-shadow:0 8px 0 #C79A00,0 18px 30px rgba(0,0,0,.3)}}
.ft{{position:absolute;left:0;right:0;bottom:0;height:118px;background:#fff;color:{b};display:flex;justify-content:space-between;align-items:center;padding:0 60px}}.ft .u{{font:700 36px S}}.ft .d{{font:800 30px PS}}
h1{{top:{150+size+28}px}}.sub{{top:{150+size+178}px}}
</style>
<div class="top"><div class="ic">{logo}</div><div class="nm"><b>CONCURSOS</b><em>DEL ESTADO</em></div></div><div class="pill">VACACIONES</div>
<div class="word">{word}</div>
<h1>No lo dejes todo<br>para última hora</h1>
<p class="sub">Diciembre y enero pasan volando. <b>Aprovecha las vacaciones.</b></p>
<div class="reloj"></div><div class="rt"><div><b>30</b><span>MINUTOS</span><small>al día</small></div></div>
<img class="hg" src="file://{I}hourglass_not_done_3d.png">
<div class="lst">
<div class="it"><img src="file://{I}books_3d.png"><div><b>Solo lo de tu cargo</b><span>sin perder tiempo en lo que no te preguntan</span></div></div>
<div class="it"><img src="file://{I}brain_3d.png"><div><b>Casos tipo examen</b><span>practica como te van a evaluar</span></div></div>
<div class="it"><img src="file://{I}trophy_3d.png"><div><b>Mide tu avance</b><span>con el simulacro gratis de 30 preguntas</span></div></div>
</div>
<p class="dato">Del 15 de diciembre al 15 de febrero son <b>más de 30 horas de estudio</b> con solo media hora diaria</p>
<div class="btn">Empieza hoy: simulacro gratis</div>
<div class="ft"><div class="u">www.concursosdelestado.com</div><div class="d">WhatsApp 316 698 2472</div></div>'''
    open(fn+'.html','w').write(h)
pieza('vac-procuraduria','PROCURADURÍA','#8A1F2B','#4A0F18','#E8B04B',118)
pieza('vac-docentes','DOCENTES','#2A6FC4','#0E2F63','#FFD43B',150)
pieza('vac-car','CAR','#2F6D2A','#123D17','#9BD34A',150)
pieza('vac-ese2','ESE 2','#0B7A6C','#064A42','#7FF0DA',150)
