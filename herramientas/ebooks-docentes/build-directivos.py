import json,re,html,sys
sys.path.insert(0,'/tmp/cce/ruta'); from eb_vis import *
R='/tmp/cce/ruta/'
css=open(R+'base.css').read(); logo=open(R+'logo.svg').read()
PIC=[open(R+f'pic{i}.svg').read() for i in range(15)]
o=json.load(open(R+'dir.json'));B={b['id']:b for b in o['bloques']}
S='https://www.concursosdelestado.com'
WA='https://wa.me/573166982472?text=Hola%2C%20vi%20el%20ebook%20de%20directivos%20docentes'
CANAL='https://whatsapp.com/channel/0029VbECnRe8qJ02MemQ2246'
TIT='Directivos docentes'; G=S+'/concursos/doc-guia-directivos'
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

pages.append(f"""<section class="pg cover" id="p1"><div class="br"><div class="ic">{logo}</div><div><b>CONCURSOS</b><em>DEL ESTADO</em></div></div>
<div class="badge">EBOOK GRATIS</div>
<h1>Concurso docente 2026<br><span>Directivos docentes</span></h1>
<p class="sub">Rector, coordinador y director rural explicados con la norma: funciones del manual y de la Ley 715, gobierno escolar, asignación académica, Guía 34, puntos de antecedentes y casos resueltos.</p>
<div class="chips"><span>Rector</span><span>Coordinador</span><span>Director rural</span><span>Gestión escolar</span></div>
<div class="ill"><span>🏫</span><span>🧭</span><span>📊</span><span>⚖️</span><span>🌄</span><span>🤝</span></div>
<div class="stats"><div><b>1.997</b>vacantes de directivo: 1.280 coordinador, 677 rector y 40 director rural</div><div><b>70/100</b>mínimo en la prueba eliminatoria</div><div><b>55 %</b>pesa esa prueba</div></div>
<div class="foot"><a class="u" href="{G}">concursos<span>delestado</span>.com</a><div class="d"><a href="{WA}">WhatsApp 316 698 2472</a><br>Revisado el 13 de diciembre de 2026</div></div></section>""")
pages.append('__TOC__')
page(3,'El concurso','Antes de empezar','Tu cargo en el concurso',f"""
<p class="lead">Los directivos docentes tienen pesos propios y un mínimo más alto en la prueba eliminatoria: 70 de 100.</p>
<h2>Cómo se arma tu puntaje (100 %)</h2>
{bar([('Aptitudes y competencias básicas',55,' %','#1E5AA8'),('Psicotécnica',10,' %','#6B4FBB'),('Antecedentes',25,' %','#0E8A8C'),('Entrevista',10,' %','#D99A12')],'Solo la prueba de aptitudes es eliminatoria: los directivos necesitan 70 de 100 para seguir. Faltar a la entrevista da 0 puntos.')}
<h2>Los cuatro componentes de la prueba eliminatoria</h2>
{tiles([('📖','Lectura crítica',''),('🔢','Razonamiento cuantitativo',''),('🤝','Competencias blandas','Liderazgo, ética, equipo y ciudadanía'),('🎓','Saber disciplinar y pedagógico','Gestión directiva, académica, administrativa y comunitaria')])}
{norma('Anexo técnico 2026, numeral 2.1','contendrá los componentes de: 1. Lectura crítica; 2. Razonamiento cuantitativo; 3. Valoración de competencias blandas como liderazgo, ética, trabajo en equipo y ciudadanía; 4. Conocimientos disciplinares de la formación requerida para el empleo, y las competencias pedagógicas para evaluar, formar y enseñar.')}
{simple('Fechas','Inscripciones en vacantes <b>con reserva</b> para personas con discapacidad: del 23 de noviembre de 2026 al 15 de enero de 2027 (Resolución 11673 de 2026 de la CNSC). Las vacantes <b>sin reserva</b> aún no tienen fecha oficial; la CNSC la publica en su sitio y en SIMO.','term')}
<p class="tip">Vacantes: OPEC certificada en SIMO, corte 19/11/2026. Pesos: acuerdos de convocatoria, art. 13, y Anexo técnico, num. 6.1.</p>""",0,S+'/concursos/doc-guia-concurso','Tu cargo en el concurso docente 2026','Inicio')
M=lambda i: L('man-dir',i)
s1,t1=bq(M(4)[1])
page(4,'Manual de funciones','Capítulo 1','La función del directivo docente',f"""
{norma(s1,t1)}
{tiles([('🧭','Dirección',''),('🗓️','Planeación',''),('🗂️','Organización',''),('🔗','Coordinación',''),('💼','Administración',''),('🤝','Orientación',''),('⏱️','Programación',''),('📊','Evaluación','')],4,'tiles sm')}
<p>{M(0)[0]}</p><p>{M(0)[1]}</p>
<div class="case"><div class="q">{M(4)[3]}</div></div>
{simple('Para el examen',strip('Cómo te lo preguntan',M(4)[4]),'exam')}""",1,S+'/concursos/doc-guia-manual','La función general del directivo docente','Capítulo 1')
page(5,'Los tres cargos','Capítulo 1','Rector, coordinador y director rural',f"""
<div class="grid3 cargos"><div class="card"><h3>🏫 Rector</h3><p class="vac">677 vacantes</p><p>{M(1)[0]}</p></div>
<div class="card"><h3>🧭 Coordinador</h3><p class="vac">1.280 vacantes</p><p>{M(2)[0][:430].rsplit(';',1)[0]}.</p></div>
<div class="card"><h3>🌄 Director rural</h3><p class="vac">40 vacantes</p><p>{L('esp-dru',0)[0]}</p></div></div>
<h2>Requisitos: años de experiencia</h2>
<div class="years"><div style="--w:100%"><b>Rector</b><span>6 años</span></div><div style="--w:83%"><b>Coordinador</b><span>5 años</span></div><div style="--w:67%"><b>Director rural</b><span>4 años</span></div></div>
<div class="grid3"><div class="card"><p>{M(3)[0]}</p></div><div class="card"><p>{M(3)[2]}</p></div><div class="card"><p>{M(3)[1]}</p></div></div>""",2,G,'Los tres cargos y sus requisitos')
def antbar(t): return bar([('Título mínimo',t[0],'','#1E5AA8'),('Educación afín',t[1],'','#0E8A8C'),('Otras áreas',t[2],'','#B23A5E'),('Saber Pro y lengua',t[3],'','#6B4FBB'),('Cursos',t[4],'','#D9622B'),('Experiencia',t[5],'','#2F9E5B')])
page(6,'Antecedentes','Capítulo 1','Cómo se puntúan tus antecedentes',f"""
<p class="lead">Pesan 25 % de tu resultado. Cada cargo tiene su propia tabla de 100 puntos; la experiencia como directivo es lo que más suma.</p>
<h3>🏫 Rector</h3>{antbar([5,20,10,5,5,55])}
<h3>🧭 Coordinador</h3>{antbar([5,25,5,15,5,45])}
<h3>🌄 Director rural</h3>{antbar([5,25,5,10,5,50])}
<h2>Detalle para rector</h2>{M(6)[0].replace('<ul>','<ul class="ant">')}""",3,S+'/concursos/doc-guia-antecedentes','Cómo se puntúan tus antecedentes')
R4=L('esp-rec',4); s2,t2=bq(R4[1])
page(7,'Rector','Capítulo 2 · Rector','El rector según la Ley 715',f"""
{norma(s2,t2)}
{tiles([('📝','Informe al Consejo Directivo','Al menos cada seis meses'),('📢','Horarios y carga docente','Publicar cada semestre y comunicar a los padres'),('✅','Evaluación anual','De docentes, directivos y administrativos'),('📨','Novedades del personal','Reportarlas a la secretaría de educación')],4)}
<div class="case"><div class="q">{R4[3]}</div></div><div class="case"><div class="q">{R4[4]}</div></div>
{simple('Para el examen',strip('Cómo te lo preguntan',R4[6]),'exam')}""",4,S+'/concursos/docentes-empleo-rector','El rector según la Ley 715','Capítulo 2')
R6=L('esp-rec',6); s3,t3=bq(R6[1]); s4,t4=bq(R6[2])
page(8,'Gobierno escolar','Capítulo 2 · Rector','Consejo Directivo y Consejo Académico',f"""
<div class="duo"><div class="d1"><b>🏛️ Consejo Directivo</b><span>Lo institucional y administrativo</span><ul><li>Adopta el manual de convivencia</li><li>Fija criterios de cupos</li><li>Defiende los derechos de la comunidad</li><li>Última instancia en conflictos</li></ul></div>
<div class="d2"><b>📚 Consejo Académico</b><span>Lo pedagógico</span><ul><li>Currículo y plan de estudios</li><li>Evaluación</li><li>Decide reclamos sobre evaluación</li><li>Lo preside el rector</li></ul></div></div>
{norma(s3,t3)}{norma(s4,t4)}
{simple('Para el examen',strip('Cómo te lo preguntan',R6[6]),'exam')}""",5,G,'Consejo Directivo y Consejo Académico')
A=M(5); s5,t5=bq(A[1])
C5=L('esp-coo',5); s6,t6=bq(C5[1])
page(9,'Coordinador','Capítulo 3 · Coordinador','El coordinador y los límites del rector',f"""
{norma(s6,t6)}
<p>{strip('Lo que implica',C5[2])}</p>
<div class="sino"><div class="si"><i>✔</i><b>Convivencia y disciplina</b><span>Dentro del manual de convivencia y el debido proceso</span></div><div class="si"><i>✔</i><b>Lo académico no lectivo</b><span>Horarios, asignación, seguimiento y comisiones</span></div><div class="no"><i>✖</i><b>Ordenar el gasto</b><span>Es del rector o director rural</span></div><div class="no"><i>✖</i><b>Presidir el Consejo Directivo</b><span>Lo preside el rector</span></div></div>
<h2>Lo que el rector no puede ordenar</h2>{norma(s5,t5)}
<div class="case"><div class="q">{A[3]}</div></div>""",6,S+'/concursos/docentes-empleo-coordinador','El coordinador y los límites del rector','Capítulo 3')
C8=L('esp-coo',8); s7,t7=bq(C8[2])
page(10,'Coordinador','Capítulo 3 · Coordinador','Asignación académica: las cifras',f"""
{norma(s7,t7)}
<div class="hours"><div><i>🧸</i><b>20</b><span>horas semanales<br>Preescolar</span></div><div><i>✏️</i><b>25</b><span>horas semanales<br>Básica primaria</span></div><div><i>📐</i><b>22</b><span>horas semanales<br>Secundaria y media</span></div></div>
<h2>Cuántos coordinadores tiene un colegio</h2>{tbl(C8[4])}
<div class="case"><div class="q">{C8[5]}</div></div>""",7,S+'/concursos/docentes-empleo-coordinador','Asignación académica y número de coordinadores')
D7=L('esp-dru',7); s8,t8=bq(D7[2]); s9,t9=bq(D7[3])
page(11,'Director rural','Capítulo 4 · Director rural','Centro educativo rural y director',f"""
{tbl(D7[1])}
{norma(s8,t8)}{norma(s9,t9)}
{tiles([('📚','Modelos flexibles','Escuela Nueva, Postprimaria y Media Rural'),('👧','Multigrado','Planeación por niveles de autonomía'),('🏘️','Comunidad y territorio','Juntas, cabildos y asociaciones'),('🚌','Condiciones del servicio','Transporte, alimentación y conectividad')],4)}
<div class="case"><div class="q">{D7[5]}</div></div>""",8,S+'/concursos/docentes-empleo-director-rural','Director rural: centro e institución educativa','Capítulo 4')
G11=L('fd-gd',11); s10,t10=bq(G11[1])
page(12,'Guía 34','Capítulo 5 · Gestión','La Guía 34 de 2026 y el mejoramiento',f"""
<h2>Las cuatro áreas de gestión</h2>
{tiles([('🧭','Directiva y estratégica','PEI, gobierno escolar, clima y permanencia'),('📚','Académica y pedagógica','Currículo, prácticas y seguimiento académico'),('💼','Administrativa y financiera','Cobertura, talento humano y Fondo'),('🏘️','De la comunidad','Inclusión, participación y proyección')],4)}
<p>{strip('Qué cambió frente a la Guía 34 de 2008',L('fd-gd',10)[1])}</p>
<h2>La ruta del mejoramiento: un ciclo anual</h2>
{chevrons([('1. Autoevaluación','Al inicio del año','Contexto, áreas de gestión, perfil, fortalezas y oportunidades','#2A6FC4'),('2. Plan de mejoramiento','Anual','Objetivo, metas, indicadores, acciones, recursos y socialización','#0E8A8C'),('3. Seguimiento','Durante y al cierre','Qué aprendimos y qué cambiaremos para el nuevo ciclo','#D99A12')])}
{norma(s10,t10)}
<div class="case"><div class="q">{G11[6]}</div></div>
<p class="tip">Fuente: MEN, Guía 34 (Ruta de Mejoramiento Institucional, 2026). Síntesis propia de Concursos del Estado.</p>""",9,G,'La Guía 34 de 2026 y el mejoramiento','Capítulo 5')
QR=B['esp-rec']['preguntas'];QC=B['esp-coo']['preguntas'];QD=B['esp-dru']['preguntas']
page(13,'Casos','Capítulo 6 · Practica','Casos resueltos (1)',caso(1,QR[2])+caso(2,QC[2]),10,S+'/guias/simulacro-docentes','Casos resueltos','Capítulo 6')
page(14,'Casos','Capítulo 6 · Practica','Casos resueltos (2)',caso(3,QD[2])+caso(4,QR[5])+f'<p class="tip">¿Quieres más? En la página tienes un <a href="{S}/guias/simulacro-docentes">simulacro gratis</a>.</p>',11,S+'/guias/simulacro-docentes','Más casos resueltos')
seen=[];F=[]
for bid in ['esp-rec','esp-coo','esp-dru','fd-gd']:
    for f in B[bid]['fuentes']:
        if f['t'] not in seen: seen.append(f['t']);F.append(f)
fl=''.join(f'<li><a href="{html.escape(f["u"])}">{html.escape(f["t"])}</a></li>' for f in F)
page(15,'Fuentes','Fuentes','Dónde leer la norma completa',f"""<p class="lead">Toca cualquier fuente para abrir el documento oficial.</p><ul class="src">{fl}</ul>
<h2>Sigue con estas guías gratis</h2><ul class="src"><li><a href="{S}/guias/ebook-concurso-docente">Concurso docente 2026: tu ruta, paso a paso</a></li><li><a href="{S}/guias/ebook-soportes-docente">Tus documentos también compiten</a></li><li><a href="{S}/guias/simulacro-docentes">Simulacro gratis</a></li><li><a href="{S}/concursos/docentes-empleo-rector">Vacantes de rector</a> · <a href="{S}/concursos/docentes-empleo-coordinador">coordinador</a> · <a href="{S}/concursos/docentes-empleo-director-rural">director rural</a></li></ul>""",12,S+'/concursos/docentes','Dónde leer las normas completas','Fuentes')
n=16
end=f'''<section class="pg end" id="p{n}"><div class="br" style="display:flex;align-items:center;gap:4mm"><div style="width:20mm;height:19mm;background:#fff;border-radius:4mm;display:grid;place-items:center">{logo.replace('width="70" height="66"','width="58" height="54"')}</div><div><b style="font:700 18pt/1 S;display:block">CONCURSOS</b><em style="font:600 9pt M;letter-spacing:.42em;color:#2DD4BF;font-style:normal">DEL ESTADO</em></div></div>
<h1 style="margin-top:9mm;font-size:27pt">Estudia lo que le toca<br>a tu cargo</h1>
<p class="lead">Somos un proyecto colombiano e independiente. Hacemos cartillas interactivas por cargo para concursos de méritos de la CNSC, en lenguaje claro y con casos donde aplicas la norma.</p>
<div class="cta">Cartilla de directivos docentes: rector, coordinador y director rural, con el manual, Ley 715, Guía 34, casos de gestión y simulacro con cronómetro</div>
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
ul.ant{font-size:10.4pt}.cargos .vac{font:700 13pt PS;color:#B5651D;margin:0 0 1.5mm}.years{margin:2mm 0 3mm}.years div{width:var(--w);background:linear-gradient(90deg,#1E4FA8,#2A6FC4);color:#fff;border-radius:2mm;padding:2mm 3mm;margin-bottom:1.5mm;display:flex;justify-content:space-between}.years b{font:700 10.5pt PS}.years span{font:700 11pt PS;color:#F6C445}.duo{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin:2mm 0 3mm}.duo div{border-radius:3.5mm;padding:3mm 4mm;color:#fff}.duo .d1{background:linear-gradient(145deg,#0B1B3F,#1E4FA8)}.duo .d2{background:linear-gradient(145deg,#0B6B6D,#0E8A8C)}.duo b{display:block;font:700 13pt PS}.duo span{display:block;font-size:9.4pt;opacity:.85;margin-bottom:1.5mm}.duo ul{margin:0;padding-left:5mm;font-size:10pt}.hours{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin:2mm 0 3mm}.hours div{text-align:center;background:linear-gradient(160deg,#fff,#EEF4FF);border:1px solid rgba(42,111,196,.2);border-radius:4mm;padding:3mm;box-shadow:0 1.5mm 3mm rgba(11,27,63,.08)}.hours i{font-style:normal;font-size:18pt;display:block}.hours b{display:block;font:700 26pt/1.1 PS;color:#1E5AA8}.hours span{font-size:9.4pt;color:#53607A}.grid3 .card p{font-size:9.8pt}ul.ant li{margin-bottom:1.6mm}
'''
doc=f'<!doctype html><html lang="es"><meta charset="utf-8"><title>Directivos docentes · Concurso docente 2026</title><style>{css}{extra}{more}</style><body>'+'\n'.join(pages)+'</body></html>'
open(R+'dir/dir.html','w').write(doc); print('ok',len(pages))
