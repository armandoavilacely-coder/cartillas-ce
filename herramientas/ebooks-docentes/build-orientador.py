import json,re,html,sys
sys.path.insert(0,'/tmp/cce/ruta'); from eb_vis import *
R='/tmp/cce/ruta/'
css=open(R+'base.css').read(); logo=open(R+'logo.svg').read()
PIC=[open(R+f'pic{i}.svg').read() for i in range(15)]
o=json.load(open(R+'ori.json'));B={b['id']:b for b in o['bloques']}
S='https://www.concursosdelestado.com'
WA='https://wa.me/573166982472?text=Hola%2C%20vi%20el%20ebook%20del%20docente%20orientador'
CANAL='https://whatsapp.com/channel/0029VbECnRe8qJ02MemQ2246'
TIT='Docente orientador'; G=S+'/concursos/doc-guia-orientador'
def L(bid,i): return B[bid]['lecciones'][i]['p']
def tbl(p): t=re.search(r'(<table.*?</table>)',p,re.S).group(1); return re.sub(r'<table[^>]*>','<table class="sm">',t)
def bq(p):
    m=re.search(r'<b>(.*?)</b><i>“?(.*?)”?</i>',p,re.S); return m.group(1),m.group(2)
def strip(lbl,p): return re.sub(r'^(<p>)?<b>'+re.escape(lbl)+r'\.?</b>\s*','',p).replace('</p>','')
pages=[];TOC=[]
def page(n,hdr,kick,h1,body,pic=0,link=G,toc=None,cap=''):
    if toc: TOC.append((n,cap,toc))
    lk=f'<a class="vp" href="{link}">Ver en la página →</a>'
    pages.append(f'''<section class="pg" id="p{n}">{lk}<div class="hd"><span><b>{TIT}</b> · Concurso docente 2026</span><span>{hdr}</span></div><div class="pic">{PIC[pic%15]}</div><p class="kick">{kick}</p><h1>{h1}</h1>{body}
<div class="ft"><span><a href="{S}/">concursosdelestado.com</a> · <a href="#p2">Volver al índice</a></span><span><a class="wa" href="{WA}">WhatsApp 316 698 2472</a> · {n}</span></div></section>''')
def norma(src,txt): return f'<div class="box norma"><span class="src">{src}</span><q>{txt}</q></div>'
def simple(lbl,txt,cls='simple'): return f'<div class="box {cls}"><span class="lbl">{lbl}</span>{txt}</div>'
def caso(k,q):
    ops=''.join(f'<li>{html.escape(x)}</li>' for x in q['o'])
    return f'<div class="case"><div class="q">Caso {k}. {html.escape(q["q"])}</div><ol>{ops}</ol><p class="ans"><b>Respuesta: {"ABCD"[q["a"]]}.</b> {html.escape(q["e"])}</p></div>'
pages.append(f'''<section class="pg cover" id="p1"><div class="br"><div class="ic">{logo}</div><div><b>CONCURSOS</b><em>DEL ESTADO</em></div></div>
<div class="badge">EBOOK GRATIS</div>
<h1>Concurso docente 2026<br><span>Docente orientador</span></h1>
<p class="sub">Tu cargo explicado con la norma: las 15 funciones del manual, el plan anual de orientación, la ruta de atención, la reserva de la información, los límites del cargo y casos resueltos.</p>
<div class="chips"><span>Orientación escolar</span><span>Convivencia</span><span>Ruta de atención</span><span>Proyecto de vida</span></div>
<div class="ill"><span>🧭</span><span>🤝</span><span>🛡️</span><span>📋</span><span>👪</span><span>🎓</span></div>
<div class="stats"><div><b>2.150</b>vacantes de docente orientador</div><div><b>15</b>funciones específicas en el manual</div><div><b>55 %</b>pesa la prueba eliminatoria</div></div>
<div class="foot"><a class="u" href="{G}">concursos<span>delestado</span>.com</a><div class="d"><a href="{WA}">WhatsApp 316 698 2472</a><br>Revisado el 13 de diciembre de 2026</div></div></section>''')
pages.append('__TOC__')
page(3,'El concurso','Antes de empezar','Tu cargo en el concurso',f'''
<p class="lead">El docente orientador es un cargo docente: en la OPEC hay 2.150 vacantes. Se califica con los pesos de los docentes.</p>
<h2>Cómo se arma tu puntaje (100 %)</h2>
{bar([('Aptitudes y competencias básicas',55,' %','#1E5AA8'),('Psicotécnica',5,' %','#6B4FBB'),('Antecedentes',30,' %','#0E8A8C'),('Entrevista',10,' %','#D99A12')],'Solo la prueba de aptitudes es eliminatoria: necesitas 60 de 100 para seguir. Faltar a la entrevista da 0 puntos.')}
<h2>Los cuatro componentes de la prueba eliminatoria</h2>
{tiles([('📖','Lectura crítica',''),('🔢','Razonamiento cuantitativo',''),('🤝','Competencias blandas','Liderazgo, ética, equipo y ciudadanía'),('🎓','Saber disciplinar y pedagógico','Orientación, convivencia y rutas')])}
{norma('Anexo técnico 2026, numeral 2.1','contendrá los componentes de: 1. Lectura crítica; 2. Razonamiento cuantitativo; 3. Valoración de competencias blandas como liderazgo, ética, trabajo en equipo y ciudadanía; 4. Conocimientos disciplinares de la formación requerida para el empleo, y las competencias pedagógicas para evaluar, formar y enseñar.')}
{simple('Fechas','Inscripciones en vacantes <b>con reserva</b> para personas con discapacidad: del 23 de noviembre de 2026 al 15 de enero de 2027 (Resolución 11673 de 2026 de la CNSC). Las vacantes <b>sin reserva</b> aún no tienen fecha oficial; la CNSC la publica en su sitio y en SIMO.','term')}
<p class="tip">Vacantes: OPEC certificada en SIMO, corte 19/11/2026. Pesos: acuerdos de convocatoria, art. 13, y Anexo técnico, num. 6.1.</p>''',0,S+'/concursos/doc-guia-concurso','Tu cargo en el concurso docente 2026','Inicio')
M=lambda i: L('man-ori',i)
page(4,'Manual de funciones','Capítulo 1','Qué es el docente orientador',f'''
<div class="box term"><span class="lbl">Lo que dice el manual</span>{M(0)[0]} {M(0)[1]}</div>
<h2>Tres áreas de gestión, ocho competencias</h2>
{tiles([('📚','Gestión académica','4 competencias: proyectos de orientación, saberes, atención a estudiantes y familias, y protocolos de atención integral'),('🗂️','Gestión administrativa','2 competencias: recursos pedagógicos, y normas, rutas de atención y procesos participativos'),('🏘️','Gestión comunitaria','2 competencias: comunicación institucional e interacción con la comunidad y el entorno')],3)}
<h2>Requisitos de formación</h2>
<div class="grid2"><div class="card"><p>{M(3)[0]}</p></div><div class="card"><p>{M(3)[1]}</p></div></div>
<p class="tip">El título profesional en derecho no habilita el cargo de orientador. Resumen de la Resolución 3842 de 2022, Anexo Técnico I.</p>''',1,S+'/concursos/doc-guia-manual','Qué es el orientador y qué requisitos pide','Capítulo 1')
src,txt=bq(M(4)[1])
page(5,'Manual de funciones','Capítulo 1','Las 15 funciones en cuatro verbos',f'''
<p>{M(2)[0]}</p><p>{M(2)[1]}</p>
{tiles([('🧑‍🏫','Orientar','A directivos, docentes y administrativos en los derechos humanos de los estudiantes'),('🚨','Promover','La activación oportuna del sistema de alertas tempranas'),('🧭','Diseñar y evaluar','La orientación vocacional, profesional y socio-ocupacional'),('🤝','Atender y asesorar','A estudiantes y familias en lo psicosocial, socioemocional y escolar')],4)}
{norma(src,txt)}''',2,S+'/concursos/doc-guia-orientador','Las 15 funciones en cuatro verbos')
page(6,'Antecedentes','Capítulo 1','Cómo se puntúan tus antecedentes',f'''
{bar([('Título mínimo',5,'','#1E5AA8'),('Educación afín',25,'','#0E8A8C'),('Otras áreas',10,'','#B23A5E'),('Saber Pro y lengua',15,'','#6B4FBB'),('Cursos',5,'','#D9622B'),('Experiencia',40,'','#2F9E5B')],'Los seis factores suman 100 puntos y pesan 30 % de tu resultado.')}
{M(6)[0].replace('<ul>','<ul class="ant">')}
{simple('Para sacarle provecho',M(7)[0]+' '+M(7)[1])}''',3,S+'/concursos/doc-guia-antecedentes','Cómo se puntúan tus antecedentes')
F4=L('fun-ori',4)
steps=re.findall(r'<li><b>(.*?)</b>(.*?)</li>',F4[4])
s1,t1=bq(F4[5])
page(7,'Plan anual','Capítulo 2 · Tu trabajo','Tu año: del diagnóstico al plan',f'''
<p>{strip('La idea central',F4[2])}</p>
<div class="steps">{''.join(f'<div><i>{k+1}</i><b>{a}</b><span>{b}</span></div>' for k,(a,b) in enumerate(steps))}</div>
<h2>Tres líneas que todo plan debe traer</h2>{tbl(F4[7])}
{simple('Clave de examen',strip('Clave de examen',F4[-1]),'exam')}''',4,G,'Tu año: del diagnóstico al plan operativo','Capítulo 2')
F5=L('fun-ori',5)
s2,t2=bq(F5[7])
page(8,'Ruta de atención','Capítulo 2 · Tu trabajo','La ruta: primero clasificas',f'''
<p>{strip('Tu atención es de orientación, no clínica',F5[2])}</p>
<div class="tipos"><div style="background:#12A05A"><b>Tipo I</b><span>Conflictos y hechos esporádicos, sin daño al cuerpo ni a la salud</span><em>Lo maneja el docente con mediación pedagógica. Tú apoyas y formas en mediación.</em></div>
<div style="background:#D99A12"><b>Tipo II</b><span>Agresión, acoso o ciberacoso repetidos, o con daño sin incapacidad, que no son delito</span><em>Comité escolar de convivencia con el protocolo. Tú propones medidas y haces seguimiento.</em></div>
<div style="background:#C2334A"><b>Tipo III</b><span>Hechos que pueden ser delito</span><em>El rector informa de inmediato a la autoridad. Tú proteges a la víctima, no investigas.</em></div></div>
{norma(s2,t2)}
<p>{F5[9].replace('<p>','')}</p>''',5,G,'La ruta de atención: tipos I, II y III')
s3,t3=bq(F5[10]); s4,t4=bq(F5[11])
page(9,'Registro y reserva','Capítulo 2 · Tu trabajo','Registrar y guardar la reserva',f'''
{norma(s3,t3)}{norma(s4,t4)}
{F5[13]}
<div class="case"><div class="q">{F5[14].replace('<p>','').replace('</p>','')}</div><p class="ans">{F5[15].replace('<p>','').replace('</p>','')}</p></div>
{simple('Clave de examen',strip('Clave de examen',F5[-1]),'exam')}''',6,G,'Registrar y guardar la reserva')
F6=L('fun-ori',6)
rows=re.findall(r'<tr><td>(.*?)</td><td>(Sí|No)</td><td>(.*?)</td></tr>',F6[3])
s5,t5=bq(F6[2])
page(10,'Límites del cargo','Capítulo 2 · Tu trabajo','Lo que haces y lo que no',f'''
{norma(s5,t5)}
<div class="sino">{''.join(f'<div class="{"si" if v=="Sí" else "no"}"><i>{"✔" if v=="Sí" else "✖"}</i><b>{a}</b><span>{c}</span></div>' for a,v,c in rows)}</div>
<p>{strip('Cómo decir que no sin romper la relación',F6[5]).replace('<p>','')}</p>
{simple('Clave de examen',strip('Clave de examen',F6[-1]),'exam')}''',7,G,'Lo que el orientador hace y lo que no')
s6,t6=bq(F6[4]); members=t6.split('<br>')
page(11,'Comité y red','Capítulo 2 · Tu trabajo','Tu comité y tu red de apoyo',f'''
<h2>El comité escolar de convivencia</h2><p class="tip">{s6}</p>
{tiles([(e,m,'') for e,m in zip(['🏫','🗳️','🧭','📋','👪','🎒','🤝'],members)],4,'tiles sm')}
<p>Tú haces parte del comité como docente con función de orientación (función 4 del manual).</p>
<h2>Tu red de apoyo</h2>
{tiles([('🏥','Sector salud','EPS, IPS y red de salud mental'),('⚖️','Comisaría de familia',''),('🛡️','ICBF','Defensoría de familia'),('👮','Policía de Infancia y Adolescencia',''),('🏛️','Personería',''),('🏘️','Programas del municipio','')],3,'tiles sm')}
<p>{strip('Tu red de apoyo',F6[7]).replace('<p>','')}</p>''',8,G,'Tu comité escolar y tu red de apoyo')
E=lambda i: L('esp-ori',i)
page(12,'Casos especiales','Capítulo 3','Salud mental, protección y permanencia',f'''
<div class="grid3"><div class="card"><h3>🧠 Salud mental</h3>{''.join('<p>'+x+'</p>' for x in E(0)[:3])}</div>
<div class="card"><h3>🛡️ Protección de derechos</h3>{''.join('<p>'+x+'</p>' for x in E(1)[:3])}</div>
<div class="card"><h3>🎒 Permanencia e inclusión</h3>{''.join('<p>'+x+'</p>' for x in E(2)[:4])}</div></div>''',9,G,'Salud mental, protección y permanencia','Capítulo 3')
Q=B['fun-ori']['preguntas']
page(13,'Casos','Capítulo 4 · Practica','Casos resueltos (1)',caso(1,Q[0])+caso(2,Q[1]),10,S+'/guias/simulacro-docentes','Casos resueltos','Capítulo 4')
page(14,'Casos','Capítulo 4 · Practica','Casos resueltos (2)',caso(3,Q[3])+caso(4,Q[16])+f'<p class="tip">¿Quieres más? En la página tienes un <a href="{S}/guias/simulacro-docentes">simulacro gratis</a>.</p>',11,S+'/guias/simulacro-docentes','Más casos resueltos')
seen=[];F=[]
for bid in ['fun-ori','esp-ori']:
    for f in B[bid]['fuentes']:
        if f['t'] not in seen: seen.append(f['t']);F.append(f)
fl=''.join(f'<li><a href="{html.escape(f["u"])}">{html.escape(f["t"])}</a></li>' for f in F)
page(15,'Fuentes','Fuentes','Dónde leer la norma completa',f'''<p class="lead">Toca cualquier fuente para abrir el documento oficial.</p><ul class="src">{fl}</ul>
<h2>Sigue con estas guías gratis</h2><ul class="src"><li><a href="{S}/guias/ebook-concurso-docente">Concurso docente 2026: tu ruta, paso a paso</a></li><li><a href="{S}/guias/ebook-soportes-docente">Tus documentos también compiten</a></li><li><a href="{S}/guias/simulacro-docentes">Simulacro gratis para docentes</a></li><li><a href="{S}/concursos/docentes-empleo-docente-orientador">Vacantes de docente orientador por entidad</a></li></ul>''',12,S+'/concursos/docentes','Dónde leer las normas completas','Fuentes')
n=16
end=f'''<section class="pg end" id="p{n}"><div class="br" style="display:flex;align-items:center;gap:4mm"><div style="width:20mm;height:19mm;background:#fff;border-radius:4mm;display:grid;place-items:center">{logo.replace('width="70" height="66"','width="58" height="54"')}</div><div><b style="font:700 18pt/1 S;display:block">CONCURSOS</b><em style="font:600 9pt M;letter-spacing:.42em;color:#2DD4BF;font-style:normal">DEL ESTADO</em></div></div>
<h1 style="margin-top:9mm;font-size:27pt">Estudia lo que le toca<br>a tu cargo</h1>
<p class="lead">Somos un proyecto colombiano e independiente. Hacemos cartillas interactivas por cargo para concursos de méritos de la CNSC, en lenguaje claro y con casos donde aplicas la norma.</p>
<div class="cta">Cartilla del docente orientador: las 15 funciones, la ruta de atención, casos de orientación y simulacro con cronómetro</div>
<table><tr><th>Concursos con cartilla</th><th>Qué encuentras</th></tr>
<tr><td><a href="{S}/concursos/docentes">Docentes y directivos docentes 2026</a></td><td>Preescolar y primaria, secundaria y media por área, orientador y directivos</td></tr>
<tr><td><a href="{S}/concursos/guia-procuraduria-2026">Procuraduría 2026</a></td><td>Cartilla por cargo, nivel y empleo</td></tr>
<tr><td><a href="{S}/concursos/corporaciones-autonomas-regionales">CAR, corporaciones autónomas regionales</a></td><td>Cartilla por empleo con el manual de cada corporación</td></tr>
<tr><td><a href="{S}/concursos/ese-2">ESE 2, empresas sociales del Estado</a></td><td>Cartilla por empleo de salud</td></tr></table>
<div class="grid2 links">
<a href="{S}/acceso/?registro=1">Crear cuenta gratis</a><a href="{S}/guias/simulacro-docentes">Simulacro gratis</a>
<a href="{S}/pagar">Comprar mi cartilla</a><a href="{S}/">concursosdelestado.com</a>
<a class="w" href="{WA}">WhatsApp 316 698 2472</a><a class="w" href="{CANAL}">Canal de WhatsApp (avisos)</a>
<a href="mailto:info@concursosdelestado.com">info@concursosdelestado.com</a><a href="https://www.facebook.com/concursosdelestado">Facebook: Concursos del Estado</a></div>
<p style="margin-top:4mm;color:#C9D4EA">Consulta el valor vigente de la cartilla en la página o escríbenos por WhatsApp. Pagas en línea y el acceso se activa con tu cuenta.</p>
<p class="legal">Material de apoyo académico independiente. Concursos del Estado no está afiliado a la CNSC ni al Ministerio de Educación Nacional y no garantiza resultados. Fechas y reglas: verifica siempre en www.cnsc.gov.co y en SIMO. Revisado el 13 de diciembre de 2026.</p></section>'''
pages.append(end); TOC.append((n,'Final','Concursos del Estado: cartillas y contacto'))
toc=''.join(f'<a class="toc-r{" toc-cap" if c else ""}" href="#p{k}"><span class="c">{c}</span><span class="t">{t}</span><span class="dots"></span><span class="n">{k}</span></a>' for k,c,t in TOC)
pages[1]=f'''<section class="pg" id="p2"><div class="hd"><span><b>{TIT}</b> · Concurso docente 2026</span><span>Índice</span></div><div class="pic">{PIC[13]}</div><p class="kick">Índice</p><h1>Tabla de contenido</h1>
<p class="lead">Toca cualquier tema para ir directo a su página. Cada página tiene arriba «Ver en la página» con más información del tema.</p><div class="toc">{toc}</div>
<div class="ft"><span><a href="{S}/">concursosdelestado.com</a></span><span><a class="wa" href="{WA}">WhatsApp 316 698 2472</a> · 2</span></div></section>'''
more='''
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:2.5mm;margin:2mm 0 3mm}.steps div{background:#F6F8FC;border:1px solid #DCE2EE;border-radius:3mm;padding:2.5mm 3mm;font-size:9.4pt;line-height:1.3}.steps i{display:inline-grid;place-items:center;width:7mm;height:7mm;border-radius:50%;background:#1E5AA8;color:#fff;font:700 10pt PS;font-style:normal;margin-right:1.5mm}.steps b{font:700 10.4pt PS;color:#0B1B3F}.steps span{display:block;margin-top:1mm;color:#33415C}
.tipos{display:grid;grid-template-columns:repeat(3,1fr);gap:2.5mm;margin:2mm 0 3mm}.tipos div{color:#fff;border-radius:3.5mm;padding:3mm;box-shadow:0 2mm 4mm rgba(11,27,63,.15)}.tipos b{display:block;font:700 15pt PS}.tipos span{display:block;font-size:9.4pt;line-height:1.25;margin:1mm 0 2mm;opacity:.95}.tipos em{display:block;font-style:normal;font-size:9.2pt;line-height:1.25;background:rgba(255,255,255,.18);border-radius:2mm;padding:1.6mm 2mm}
.sino{display:grid;grid-template-columns:1fr 1fr;gap:2mm;margin:2mm 0 3mm}.sino div{display:grid;grid-template-columns:auto 1fr;column-gap:2mm;border-radius:2.5mm;padding:2mm 3mm;font-size:9.4pt;line-height:1.25}.sino i{grid-row:1/3;font-style:normal;font-size:13pt;font-weight:700}.sino b{font:700 10pt PS;color:#0B1B3F}.sino span{color:#33415C}
.sino .si{background:#EAF7EF;border:1px solid #BFE6CF}.sino .si i{color:#12A05A}.sino .no{background:#FDECEE;border:1px solid #F3C2C9}.sino .no i{color:#C2334A}
.grid3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:3mm}.grid3 .card p{font-size:9.8pt;line-height:1.35;margin-bottom:2mm}.grid3 h3{font-size:11.5pt}
ul.ant{font-size:10.4pt}ul.ant li{margin-bottom:1.6mm}
'''
doc=f'<!doctype html><html lang="es"><meta charset="utf-8"><title>Docente orientador · Concurso docente 2026</title><style>{css}{extra}{more}</style><body>'+'\n'.join(pages)+'</body></html>'
open(R+'ori/ori.html','w').write(doc); print('ok',len(pages))
