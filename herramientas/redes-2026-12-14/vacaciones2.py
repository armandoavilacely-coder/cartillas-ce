# v2 «No lo dejes todo para última hora»: jerarquía clara, volumen 3D, calendarios volando, menos cajas (14-dic-2026)
import re
N='/tmp/cce/node_modules/@fontsource/'; I='/home/claude/cartillas-ce/herramientas/piezas-3d/iconos/'
logo=re.sub(r'width="\d+" height="\d+"','width="58" height="54"',open('/tmp/cce/logo.svg').read(),count=1)
F=f'''@font-face{{font-family:I;src:url(file://{N}inter/files/inter-latin-500-normal.woff2)}}@font-face{{font-family:I;font-weight:700;src:url(file://{N}inter/files/inter-latin-700-normal.woff2)}}
@font-face{{font-family:PS;font-weight:800;src:url(file://{N}plus-jakarta-sans/files/plus-jakarta-sans-latin-800-normal.woff2)}}@font-face{{font-family:PS;font-weight:700;src:url(file://{N}plus-jakarta-sans/files/plus-jakarta-sans-latin-700-normal.woff2)}}
@font-face{{font-family:S;font-weight:700;src:url(file://{N}source-serif-4/files/source-serif-4-latin-700-normal.woff2)}}@font-face{{font-family:M;font-weight:600;src:url(file://{N}jetbrains-mono/files/jetbrains-mono-latin-600-normal.woff2)}}'''
def ext(col,n=9): return ','.join(f'0 {i}px 0 {col}' for i in range(1,n+1))+',0 22px 34px rgba(0,0,0,.45)'
def cal(mes,dias,x,y,rot,z,col):
    cells=''.join(f'<i class="{"x" if d<=dias else ""}">{d}</i>' for d in range(1,29))
    return f'''<div class="cal" style="left:{x}px;top:{y}px;transform:rotate({rot}deg);z-index:{z}"><div class="ch" style="background:{col}">{mes}</div><div class="cg">{cells}</div></div>'''
def pieza(fn,word,a,b,c,acc,size):
    h=f'''<!doctype html><meta charset="utf-8"><style>{F}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:I;color:#fff;
background:radial-gradient(520px 420px at 830px 420px,rgba(255,255,255,.22),transparent 70%),radial-gradient(600px 520px at 300px 860px,{c},transparent 72%),linear-gradient(160deg,{a} 0%,{b} 100%)}}
.rays{{position:absolute;left:830px;top:420px;width:1800px;height:1800px;margin:-900px 0 0 -900px;background:repeating-conic-gradient(rgba(255,255,255,.06) 0 6deg,transparent 6deg 18deg);mask-image:radial-gradient(circle,#000 0,transparent 60%);-webkit-mask-image:radial-gradient(circle,#000 0,transparent 60%)}}
.bk{{position:absolute;border-radius:50%;background:rgba(255,255,255,.10);filter:blur(2px)}}
.top{{position:absolute;left:72px;top:56px;display:flex;align-items:center;gap:16px;z-index:5}}.ic{{width:72px;height:72px;background:#fff;border-radius:16px;display:grid;place-items:center;box-shadow:0 8px 0 rgba(0,0,0,.18)}}
.nm b{{font:700 31px/1 S;letter-spacing:.03em;display:block}}.nm em{{font:600 13px M;letter-spacing:.45em;color:#7FF0DA;font-style:normal;display:block;margin-top:9px}}
.word{{position:absolute;left:66px;top:150px;font:800 {size}px/1 PS;color:{acc};letter-spacing:-.01em;text-shadow:{ext('rgba(0,0,0,.22)')};z-index:4}}
h1{{position:absolute;left:72px;width:560px;top:{170+size}px;font:800 66px/1.04 PS;z-index:4;text-shadow:0 4px 14px rgba(0,0,0,.25)}}
h1 em{{font-style:normal;position:relative;color:{b};padding:0 10px;margin-left:-4px;background:linear-gradient(transparent 8%,{acc} 8%,{acc} 92%,transparent 92%);border-radius:8px;box-shadow:0 6px 0 rgba(0,0,0,.2)}}
.sub{{position:absolute;left:72px;width:520px;top:{170+size+160}px;font:500 30px/1.35 I;color:rgba(255,255,255,.9);z-index:4}}
.cal{{position:absolute;width:205px;background:#fff;border-radius:22px;overflow:hidden;box-shadow:0 14px 0 #C9D2DF,0 34px 50px rgba(0,0,0,.45)}}
.ch{{color:#fff;text-align:center;font:800 30px PS;letter-spacing:.08em;padding:10px 0}}
.cg{{display:grid;grid-template-columns:repeat(7,1fr);gap:4px;padding:10px}}.cg i{{font:700 12px I;font-style:normal;color:#9AA4B5;text-align:center;height:20px;line-height:20px;border-radius:6px}}.cg i.x{{color:#fff;background:#E5484D;opacity:.9}}
.sp{{position:absolute;height:10px;border-radius:6px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.55));z-index:2}}
.hero{{position:absolute;left:72px;top:{170+size+285}px;display:flex;align-items:center;gap:34px;z-index:4}}
.orb{{position:relative;width:290px;height:290px;border-radius:50%;background:radial-gradient(circle at 35% 28%,#fff 0,#F2F5FA 38%,#C9D3E2 100%);box-shadow:0 18px 0 rgba(0,0,0,.18),0 40px 60px rgba(0,0,0,.45),inset 0 -14px 24px rgba(0,0,0,.12);display:grid;place-items:center;text-align:center;color:{b}}}
.orb:before{{content:"";position:absolute;inset:-18px;border-radius:50%;background:conic-gradient({acc} 0 50%,rgba(255,255,255,.18) 50%);z-index:-1;box-shadow:0 0 50px {acc}66}}
.orb b{{display:block;font:800 140px/.86 PS;text-shadow:0 6px 0 rgba(0,0,0,.12)}}.orb span{{display:block;font:800 30px PS;letter-spacing:.06em}}
.orb img{{position:absolute;right:-46px;top:-40px;width:140px;transform:rotate(14deg);filter:drop-shadow(0 16px 16px rgba(0,0,0,.4))}}
.eq{{font:800 58px PS;color:{acc};text-shadow:0 4px 0 rgba(0,0,0,.2)}}
.tot b{{display:block;font:800 120px/.9 PS;color:#fff;text-shadow:{ext('rgba(0,0,0,.2)',6)}}}.tot span{{display:block;font:800 34px PS;margin-top:6px}}.tot small{{display:block;font:500 23px/1.35 I;color:rgba(255,255,255,.85);margin-top:8px;width:300px}}
.ben{{position:absolute;left:72px;right:72px;top:{170+size+620}px;display:flex;justify-content:space-between;z-index:4}}
.bn{{width:290px;text-align:center}}.bn .t{{width:92px;height:92px;margin:0 auto 12px;border-radius:30px;display:grid;place-items:center;background:linear-gradient(160deg,rgba(255,255,255,.95),rgba(255,255,255,.75));box-shadow:0 9px 0 rgba(0,0,0,.18),0 20px 30px rgba(0,0,0,.3)}}.bn img{{width:64px}}
.bn b{{display:block;font:800 26px/1.15 PS}}.bn span{{display:block;font:500 20px/1.3 I;color:rgba(255,255,255,.82);margin-top:4px}}
.btn{{position:absolute;left:50%;transform:translateX(-50%);top:1122px;white-space:nowrap;background:linear-gradient(#FFE97A,#FFC800);color:#1C2230;border-radius:44px;padding:20px 42px;font:800 32px PS;box-shadow:0 9px 0 #B98C00,0 24px 34px rgba(0,0,0,.35);z-index:4}}
.btn:after{{content:"";position:absolute;left:24px;right:24px;top:6px;height:40%;border-radius:30px;background:linear-gradient(rgba(255,255,255,.7),transparent)}}
.ft{{position:absolute;left:0;right:0;bottom:0;height:112px;background:#fff;color:{b};display:flex;justify-content:space-between;align-items:center;padding:0 60px;z-index:5}}.ft .u{{font:700 36px S}}.ft .d{{font:800 30px PS}}
</style>
<div class="rays"></div><div class="bk" style="left:940px;top:760px;width:90px;height:90px"></div><div class="bk" style="left:40px;top:1040px;width:60px;height:60px"></div><div class="bk" style="left:600px;top:330px;width:34px;height:34px"></div>
<div class="top"><div class="ic">{logo}</div><div class="nm"><b>CONCURSOS</b><em>DEL ESTADO</em></div></div>
<div class="word">{word}</div>
<div class="sp" style="left:560px;top:{240+size}px;width:150px"></div><div class="sp" style="left:600px;top:{275+size}px;width:110px"></div><div class="sp" style="left:700px;top:{450+size}px;width:110px"></div>
{cal('DIC',31,700,168+size,-12,3,'#E5484D')}{cal('ENE',0,830,382+size,9,2,'#3E63DD')}
<h1>No lo dejes todo para <em>última hora</em></h1>
<p class="sub">Diciembre y enero pasan volando. Aprovecha las vacaciones.</p>
<div class="hero"><div class="orb"><img src="file://{I}hourglass_not_done_3d.png"><div><b>30</b><span>MIN AL DÍA</span></div></div>
<div class="eq">=</div><div class="tot"><b>+30</b><span>horas de estudio</span><small>del 15 de diciembre al 15 de febrero</small></div></div>
<div class="ben">
<div class="bn"><div class="t"><img src="file://{I}books_3d.png"></div><b>Solo lo de tu cargo</b><span>sin perder tiempo</span></div>
<div class="bn"><div class="t"><img src="file://{I}brain_3d.png"></div><b>Casos tipo examen</b><span>como en la prueba</span></div>
<div class="bn"><div class="t"><img src="file://{I}trophy_3d.png"></div><b>Mide tu avance</b><span>con el simulacro gratis</span></div></div>
<div class="btn">Empieza hoy gratis →</div>
<div class="ft"><div class="u">www.concursosdelestado.com</div><div class="d">WhatsApp 316 698 2472</div></div>'''
    open(fn+'.html','w').write(h)
pieza('vac-procuraduria','PROCURADURÍA','#9B2233','#3A0A13','rgba(232,176,75,.30)','#F2C05A',112)
pieza('vac-docentes','DOCENTES','#2F78D6','#0B2A5E','rgba(255,212,59,.22)','#FFD43B',130)
pieza('vac-car','CAR','#3C8A33','#0F3314','rgba(155,211,74,.28)','#B6EA5C',130)
pieza('vac-ese2','ESE 2','#0E8C7B','#053E37','rgba(127,240,218,.25)','#8FF5E2',130)
