# Publicidad de los 4 ebooks gratis docentes (formato aprobado del ebook Procuraduría, 14-dic-2026)
import re,os
N='/tmp/cce/node_modules/@fontsource/'; I='/home/claude/cartillas-ce/herramientas/piezas-3d/iconos/'; E=os.path.abspath('eb')+'/'
logo=re.sub(r'width="\d+" height="\d+"','width="58" height="54"',open('/tmp/cce/logo.svg').read(),count=1)
F=f'''@font-face{{font-family:I;src:url(file://{N}inter/files/inter-latin-500-normal.woff2)}}
@font-face{{font-family:PS;font-weight:700;src:url(file://{N}plus-jakarta-sans/files/plus-jakarta-sans-latin-700-normal.woff2)}}@font-face{{font-family:PS;font-weight:800;src:url(file://{N}plus-jakarta-sans/files/plus-jakarta-sans-latin-800-normal.woff2)}}
@font-face{{font-family:S;font-weight:700;src:url(file://{N}source-serif-4/files/source-serif-4-latin-700-normal.woff2)}}@font-face{{font-family:M;font-weight:600;src:url(file://{N}jetbrains-mono/files/jetbrains-mono-latin-600-normal.woff2)}}'''
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:I;color:#fff;
background:radial-gradient(700px 520px at 900px 520px,rgba(80,150,255,.28),transparent 70%),linear-gradient(165deg,#0E2F63 0%,#123F80 50%,#0B2550 100%)}
body:before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.07) 1.6px,transparent 1.7px);background-size:34px 34px}
.top{position:absolute;left:72px;top:56px;display:flex;align-items:center;gap:16px}.ic{width:72px;height:72px;background:#fff;border-radius:16px;display:grid;place-items:center}
.nm b{font:700 31px/1 S;letter-spacing:.03em;display:block}.nm em{font:600 13px M;letter-spacing:.45em;color:#2DD4BF;font-style:normal;display:block;margin-top:9px}
.pill{position:absolute;right:72px;top:68px;background:#fff;color:#0E2F63;border-radius:30px;padding:12px 22px;font:800 21px PS;letter-spacing:.12em;display:flex;align-items:center;gap:10px}.pill i{width:16px;height:16px;border-radius:50%;background:#E53935;box-shadow:0 0 0 4px rgba(229,57,53,.2)}
.word{position:absolute;left:68px;top:150px;font:800 132px/1 PS;color:#FFD43B;letter-spacing:-.01em;text-shadow:0 6px 0 #B98F00,0 18px 30px rgba(0,0,0,.35)}
.ln{position:absolute;left:72px;top:290px;display:flex;gap:12px}.ln i{height:7px;border-radius:4px}
h1{position:absolute;left:72px;width:500px;top:324px;font:800 50px/1.1 PS}h1 span{color:#FFD43B}
.sub{position:absolute;left:72px;width:480px;font:500 26px/1.4 I;color:#C9D8F2}
.btn{position:absolute;left:72px;background:linear-gradient(#FFE25A,#FFCC00);color:#0E2F63;border-radius:40px;padding:18px 30px;font:800 29px PS;box-shadow:0 8px 0 #C79A00,0 18px 30px rgba(0,0,0,.3)}
.bk{position:absolute;left:585px;top:300px;width:420px;height:440px;perspective:1400px}
.pg{position:absolute;width:290px;border-radius:6px;box-shadow:0 18px 30px rgba(0,0,0,.35)}
.pg1{left:110px;top:0;transform:rotate(7deg)}.pg2{left:140px;top:30px;transform:rotate(11deg)}
.cv{position:absolute;left:0;top:26px;width:290px;height:410px;transform:rotateY(-18deg) rotateZ(-1deg);transform-origin:left center;border-radius:4px 10px 10px 4px;overflow:hidden;box-shadow:-14px 0 0 #081a3a,0 30px 50px rgba(0,0,0,.55)}
.cv img{width:100%;height:100%;object-fit:cover}.cv:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.35) 0,transparent 10%,rgba(255,255,255,.12) 60%,transparent)}
.grid{position:absolute;left:72px;right:72px;top:822px;display:grid;grid-template-columns:1fr 1fr;gap:22px}
.cd{display:flex;align-items:center;gap:22px;background:rgba(255,255,255,.08);border:1.5px solid rgba(255,255,255,.18);border-radius:26px;padding:16px 24px;min-height:128px}
.tl{flex:none;width:86px;height:86px;border-radius:22px;display:grid;place-items:center;box-shadow:inset 0 -6px 0 rgba(0,0,0,.18),0 10px 18px rgba(0,0,0,.3)}.tl img{width:62px;height:62px}
.cd b{display:block;font:800 30px/1.15 PS}.cd span{display:block;font:500 23px/1.3 I;color:#D6E2F7;margin-top:6px}
.disc{position:absolute;left:72px;top:1136px;font:500 20px I;color:#9DB3D9}
.lpc{position:absolute;left:76px;font:800 30px PS;color:#fff}
.ft{position:absolute;left:0;right:0;bottom:0;height:168px;background:#FFDD3C;color:#0E2F63;text-align:center;padding-top:34px}.ft p{font:800 28px PS}.ft b{display:block;font:800 52px/1.3 PS}
'''
TL=['linear-gradient(#FFE97A,#F5C400)','linear-gradient(#7DB7FF,#2A6FC4)','linear-gradient(#FF8A80,#E53935)','linear-gradient(#FFFFFF,#DDE6F2)']
def card(i,ic,t,s): return f'<div class="cd"><div class="tl" style="background:{TL[i]}"><img src="file://{I}{ic}_3d.png"></div><div><b>{t}</b><span>{s}</span></div></div>'
TEMAS={
 'dpp':('#7C2D12','#C2410C','#9A3412','rgba(255,170,90,.35)','#FFE2CC','PREESCOLAR Y PRIMARIA'),
 'dsm':('#0E2F63','#1F5FB8','#0B2550','rgba(80,150,255,.30)','#C9D8F2','SECUNDARIA Y MEDIA'),
 'dor':('#3B0F6B','#6D28D9','#2E0B57','rgba(190,140,255,.32)','#E4D6FF','DOCENTE ORIENTADOR'),
 'ddi':('#053B30','#0F766E','#042E26','rgba(70,220,180,.28)','#CDEFE6','DIRECTIVOS DOCENTES')}
def pieza(c,nivel,sub,cards,hsub):
    a,b,d,glow,subc,etq=TEMAS[c]
    h=f'''<!doctype html><meta charset="utf-8"><style>{F}{CSS}.sub{{top:{hsub}px;color:{subc}}}.btn{{top:{hsub+120}px}}.cd span{{color:{subc}}}.disc{{color:{subc};opacity:.75}}
body{{background:radial-gradient(700px 520px at 900px 520px,{glow},transparent 70%),linear-gradient(165deg,{a} 0%,{b} 50%,{d} 100%)}}.pill{{color:{a}}}</style>
<div class="top"><div class="ic">{logo}</div><div class="nm"><b>CONCURSOS</b><em>DEL ESTADO</em></div></div><div class="pill"><i></i>{etq}</div>
<div class="word">DOCENTES</div><div class="ln"><i style="width:150px;background:#FFD43B"></i><i style="width:150px;background:#E53935"></i></div>
<h1><span>Ebook gratis:</span> {nivel}</h1><p class="sub">{sub}</p><div class="btn">📥 Descarga gratis</div><p class="lpc" style="top:{hsub+222}px">👇 Link en el primer comentario</p>
<div class="bk"><img class="pg pg2" src="file://{E}{c}-p2.png"><img class="pg pg1" src="file://{E}{c}-p1.png"><div class="cv"><img src="file://{E}{c}-portada.png"></div></div>
<div class="grid">{''.join(card(i,*x) for i,x in enumerate(cards))}</div>
<p class="disc">Material independiente · No afiliado a la CNSC ni al Ministerio de Educación</p>
<div class="ft"><p>Descárgalo gratis en</p><b>www.concursosdelestado.com</b></div>'''
    open(f'ebook-{c}.html','w').write(h)
pieza('dpp','preescolar y primaria','8.953 vacantes de primaria y 4.066 de preescolar: estudia lo que te toca',
 [('memo','Tu cargo','funciones según la Resolución 3842'),('trophy','100 puntos','requisitos y antecedentes'),('teddy_bear','Aula diversa','DUA, PIAR y multigrado'),('brain','6 casos','resueltos con su explicación')],535)
pieza('dsm','secundaria y media','13.997 vacantes en 17 empleos de área: estudia lo que te toca',
 [('books','12 áreas','una página por cada área'),('memo','Tu cargo','funciones y dirección de grupo'),('graduation_cap','¿No eres licenciado?','lo que te exige la 3842'),('brain','12 casos','uno resuelto por área')],500)
pieza('dor','docente orientador','2.150 vacantes de orientador: estudia lo que te toca',
 [('clipboard','15 funciones','resumidas en 4 verbos'),('compass','Plan anual','del diagnóstico al plan operativo'),('shield','Ruta de atención','situaciones tipo I, II y III'),('brain','Casos resueltos','salud mental y protección')],500)
pieza('ddi','directivos docentes','1.997 vacantes: 1.280 de coordinador, 677 de rector y 40 de director rural',
 [('school','3 cargos','rector, coordinador y director rural'),('balance_scale','Ley 715','y el gobierno escolar'),('seedling','Guía 34','y la escuela rural'),('brain','Casos resueltos','situaciones de gestión')],500)
