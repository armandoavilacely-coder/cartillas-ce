# v3 «No lo dejes todo para última hora» en el formato del ebook Procuraduría (azul petróleo y amarillo), poco texto
import re
N='/tmp/cce/node_modules/@fontsource/'; I='/home/claude/cartillas-ce/herramientas/piezas-3d/iconos/'
logo=re.sub(r'width="\d+" height="\d+"','width="58" height="54"',open('/tmp/cce/logo.svg').read(),count=1)
lg2=re.sub(r'width="\d+" height="\d+"','width="26" height="24"',open('/tmp/cce/logo.svg').read(),count=1)
F=f'''@font-face{{font-family:I;src:url(file://{N}inter/files/inter-latin-500-normal.woff2)}}@font-face{{font-family:I;font-weight:700;src:url(file://{N}inter/files/inter-latin-700-normal.woff2)}}
@font-face{{font-family:PS;font-weight:800;src:url(file://{N}plus-jakarta-sans/files/plus-jakarta-sans-latin-800-normal.woff2)}}@font-face{{font-family:PS;font-weight:700;src:url(file://{N}plus-jakarta-sans/files/plus-jakarta-sans-latin-700-normal.woff2)}}
@font-face{{font-family:S;font-weight:700;src:url(file://{N}source-serif-4/files/source-serif-4-latin-700-normal.woff2)}}@font-face{{font-family:M;font-weight:600;src:url(file://{N}jetbrains-mono/files/jetbrains-mono-latin-600-normal.woff2)}}'''
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:I;color:#fff;
background:radial-gradient(640px 520px at 860px 470px,rgba(70,160,220,.28),transparent 70%),linear-gradient(170deg,#0B3A5C 0%,#0C3050 55%,#0A2540 100%)}
body:before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.06) 1.6px,transparent 1.7px);background-size:34px 34px}
.top{position:absolute;left:72px;top:56px;display:flex;align-items:center;gap:16px}.ic{width:72px;height:72px;background:#fff;border-radius:16px;display:grid;place-items:center}
.nm b{font:700 31px/1 S;letter-spacing:.03em;display:block}.nm em{font:600 13px M;letter-spacing:.45em;color:#2DD4BF;font-style:normal;display:block;margin-top:9px}
.pill{position:absolute;right:72px;top:68px;background:#fff;color:#0B3A5C;border-radius:30px;padding:12px 22px;font:800 21px PS;letter-spacing:.12em;display:flex;align-items:center;gap:10px}.pill i{width:16px;height:16px;border-radius:50%;background:#E53935}
.word{position:absolute;left:68px;top:150px;font:800 var(--s)/1 PS;color:#F5E03A;text-shadow:0 6px 0 #A8961A,0 18px 30px rgba(0,0,0,.35)}
.ln{position:absolute;left:72px;top:var(--ln);display:flex;gap:12px}.ln i{height:7px;width:150px;border-radius:4px}
h1{position:absolute;left:72px;width:520px;top:var(--h1);font:800 56px/1.08 PS}h1 span{color:#F5E03A}
.sub{position:absolute;left:72px;width:470px;top:var(--sub);font:500 28px/1.4 I;color:#C6D7E8}
.btn{position:absolute;left:72px;top:var(--btn);background:linear-gradient(#FFF07A,#F5E03A);color:#0B2540;border-radius:46px;padding:22px 44px;font:800 40px PS;box-shadow:0 8px 0 #B9A616,0 18px 30px rgba(0,0,0,.3)}
.ph{position:absolute;left:640px;top:var(--ph);width:330px;height:470px;border-radius:44px;background:#0E1626;padding:14px;transform:perspective(1400px) rotateY(-16deg) rotateZ(3deg);box-shadow:-12px 0 0 #1F2B40,0 40px 60px rgba(0,0,0,.55)}
.sc{width:100%;height:100%;border-radius:36px;background:#F2F5FA;overflow:hidden;color:#0E1A33;font-family:I}
.sh{background:#0E1A33;color:#fff;display:flex;align-items:center;gap:8px;padding:20px 16px 12px;font:700 15px S}.sh span{color:#2DD4BF}
.sb{padding:14px}.ch{display:inline-block;background:#FFF3C4;color:#7A5B00;font:800 12px PS;letter-spacing:.06em;padding:5px 9px;border-radius:7px}
.q{font:700 15.5px/1.38 I;margin:10px 0 12px}.o{background:#fff;border:2px solid #DCE3EE;border-radius:12px;padding:10px 11px;font:600 13.5px/1.3 I;margin-bottom:8px;display:flex;gap:9px}.o b{flex:none;width:22px;height:22px;border-radius:50%;background:#E7ECF4;display:grid;place-items:center;font:800 12px PS}
.o.ok{border-color:#12A05A;background:#EAF8F0}.o.ok b{background:#12A05A;color:#fff}
.pr{margin-top:12px;font:700 12px I;color:#5B6475}.bar{height:9px;border-radius:6px;background:#E1E7F0;margin-top:6px;overflow:hidden}.bar i{display:block;height:100%;width:100%;background:linear-gradient(90deg,#12A05A,#2DD4BF)}
.grid{position:absolute;left:72px;right:72px;top:860px;display:grid;grid-template-columns:1fr 1fr;gap:22px}
.cd{display:flex;align-items:center;gap:22px;background:rgba(255,255,255,.07);border:1.5px solid rgba(255,255,255,.16);border-radius:26px;padding:20px 24px;height:118px}
.tl{flex:none;width:80px;height:80px;border-radius:22px;display:grid;place-items:center;box-shadow:inset 0 -6px 0 rgba(0,0,0,.18),0 10px 18px rgba(0,0,0,.3)}.tl img{width:58px;height:58px}
.cd b{display:block;font:800 29px/1.1 PS}.cd span{display:block;font:500 22px/1.25 I;color:#C6D7E8;margin-top:4px}
.lpc{position:absolute;left:76px;font:800 33px PS;color:#fff}
.ft{position:absolute;left:0;right:0;bottom:0;height:160px;background:#F5E03A;color:#0B2540;text-align:center;padding-top:30px}.ft p{font:800 28px PS}.ft b{display:block;font:800 52px/1.3 PS}
'''
TL=['linear-gradient(#FFF07A,#F5C400)','linear-gradient(#7DB7FF,#2A6FC4)','linear-gradient(#FF8A80,#E53935)','linear-gradient(#FFFFFF,#DDE6F2)']
CARDS=[('hourglass_not_done','30 min al día','en vacaciones'),('books','Solo tu cargo','lo que te preguntan'),('brain','Casos tipo examen','con su explicación'),('trophy','Simulacro gratis','de 30 preguntas')]
TEMA={'vac-procuraduria':('#0B3A5C','#0C3050','#0A2540','rgba(70,160,220,.28)','#F5E03A','#A8961A','#FFF07A'),
 'vac-docentes':('#1E56B0','#1A4594','#0F2E6B','rgba(120,180,255,.30)','#FFB020','#B87400','#FFD27A'),
 'vac-car':('#1F6B33','#17552A','#0D3A1C','rgba(150,230,120,.25)','#B8F04A','#6E9A1C','#DDFF8F'),
 'vac-ese2':('#0C7A70','#09625A','#06433D','rgba(120,240,220,.25)','#7FF5E0','#2E9C88','#C8FFF4')}
def pieza(fn,word,size,q,ops,ok):
    a,b,c,glow,acc,dk,lt=TEMA[fn]
    lnt=150+size+14; h1=lnt+36; sub=h1+130; btn=sub+100; ph=lnt+30
    o=''.join(f'<div class="o{" ok" if i==ok else ""}"><b>{"ABC"[i]}</b>{t}</div>' for i,t in enumerate(ops))
    cards=''.join(f'<div class="cd"><div class="tl" style="background:{TL[i]}"><img src="file://{I}{ic}_3d.png"></div><div><b>{t}</b><span>{s}</span></div></div>' for i,(ic,t,s) in enumerate(CARDS))
    h=f'''<!doctype html><meta charset="utf-8"><style>{F}{CSS}:root{{--s:{size}px;--ln:{lnt}px;--h1:{h1}px;--sub:{sub}px;--btn:{btn}px;--ph:{ph}px}}body{{background:radial-gradient(640px 520px at 860px 470px,{glow},transparent 70%),linear-gradient(170deg,{a} 0%,{b} 55%,{c} 100%)}}
.word{{color:{acc};text-shadow:0 6px 0 {dk},0 18px 30px rgba(0,0,0,.35)}}h1 span{{color:{acc}}}
.btn{{background:linear-gradient({lt},{acc});box-shadow:0 8px 0 {dk},0 18px 30px rgba(0,0,0,.3);color:{c}}}.ft{{background:{acc};color:{c}}}.pill{{color:{a}}}</style>
<div class="top"><div class="ic">{logo}</div><div class="nm"><b>CONCURSOS</b><em>DEL ESTADO</em></div></div><div class="pill"><i></i>VACACIONES</div>
<div class="word">{word}</div><div class="ln"><i style="background:{acc}"></i><i style="background:#E53935"></i></div>
<h1>No lo dejes todo para <span>última hora</span></h1>
<p class="sub">Diciembre y enero pasan volando: 30 minutos al día bastan.</p>
<div class="btn">⏳ Empieza gratis</div><p class="lpc" style="top:{btn+122}px">👇 Link en el primer comentario</p>
<div class="ph"><div class="sc"><div class="sh">{lg2}Concursos <span>del Estado</span></div><div class="sb"><span class="ch">CASO TIPO EXAMEN</span><p class="q">{q}</p>{o}<p class="pr">Hoy: 30 min de estudio ✓</p><div class="bar"><i></i></div></div></div></div>
<div class="grid">{cards}</div>
<div class="ft"><p>Empieza gratis en</p><b>www.concursosdelestado.com</b></div>'''
    open(fn+'.html','w').write(h)
pieza('vac-procuraduria','PROCURADURÍA',118,'Un servidor firmó un contrato sabiendo que no cumplía los requisitos: falta gravísima dolosa. ¿Qué sanción corresponde?',['Suspensión e inhabilidad especial','Destitución e inhabilidad general de 10 a 20 años','Destitución e inhabilidad de 5 a 10 años'],1)
pieza('vac-docentes','DOCENTES',150,'Una estudiante con discapacidad necesita apoyos y ajustes en clase. ¿Qué instrumento los organiza?',['El Proyecto Educativo Institucional (PEI)','El Plan Individual de Ajustes Razonables (PIAR)','El manual de convivencia'],1)
pieza('vac-car','CAR',150,'Un campesino quiere tomar agua de una quebrada para regar. ¿Qué necesita y quién lo otorga?',['Licencia ambiental, de la ANLA','Concesión de aguas, de la CAR','Permiso de vertimientos, de la alcaldía'],1)
pieza('vac-ese2','ESE 2',150,'Llega a urgencias un paciente con dolor torácico y la EPS no ha autorizado. ¿Qué hace el hospital?',['Espera la autorización de la EPS','Lo remite a su hospital de afiliación','Lo atiende de inmediato, sin autorización previa'],2)
