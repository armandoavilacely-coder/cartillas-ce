import json,re,html
R='/tmp/cce/ruta/'
css=open(R+'base.css').read(); logo=open(R+'logo.svg').read()
PIC=[open(R+f'pic{i}.svg').read() for i in range(15)]
o=json.load(open(R+'pri.json'));B={b['id']:b for b in o['bloques']}
S='https://www.concursosdelestado.com'
WA='https://wa.me/573166982472?text=Hola%2C%20vi%20el%20ebook%20de%20preescolar%20y%20primaria'
CANAL='https://whatsapp.com/channel/0029VbECnRe8qJ02MemQ2246'
EB=S+'/concursos/doc-guia-preescolar-primaria'
TIT='Preescolar y primaria'
def L(bid,i): return B[bid]['lecciones'][i]['p']
def tbl(p):  # extract table html from a lesson paragraph
    m=re.search(r'(<table.*?</table>)',p,re.S); t=m.group(1)
    t=re.sub(r'<table[^>]*>','<table class="sm">',t); return t
def lessonp(bid,i,k): return L(bid,i)[k]
pages=[]
def page(pid,hdr,kick,h1,body,pic=0,link=None):
    lk=f'<a class="vp" href="{link}">Ver en la página →</a>' if link else ''
    pages.append(f'''<section class="pg" id="{pid}">{lk}<div class="hd"><span><b>{TIT}</b> · Concurso docente 2026</span><span>{hdr}</span></div><div class="pic">{PIC[pic]}</div><p class="kick">{kick}</p><h1>{h1}</h1>{body}
<div class="ft"><span><a href="{S}/">concursosdelestado.com</a> · <a href="#p2">Volver al índice</a></span><span><a class="wa" href="{WA}">WhatsApp 316 698 2472</a> · {pid[1:]}</span></div></section>''')
def norma(src,txt): return f'<div class="box norma"><span class="src">{src}</span><q>{txt}</q></div>'
def simple(lbl,txt,cls='simple'): return f'<div class="box {cls}"><span class="lbl">{lbl}</span>{txt}</div>'

# ---------- visual helpers
def bar(segs,cap=''):
    cells=''.join(f'<div style="flex:{v} 1 0;background:{c}"><b>{v}{u if v>=10 else ""}</b></div>' for t,v,u,c in segs)
    leg=''.join(f'<span><i style="background:{c}"></i>{t}: <b>{v}{u}</b></span>' for t,v,u,c in segs)
    return f'<div class="vbar">{cells}</div><div class="vleg">{leg}</div>'+(f'<p class="vcap">{cap}</p>' if cap else '')
def tiles(items,cols=4,cls='tiles'):
    return f'<div class="{cls}" style="grid-template-columns:repeat({cols},1fr)">'+''.join(f'<div><i>{e}</i><b>{t}</b>{"<span>"+d+"</span>" if d else ""}</div>' for e,t,d in items)+'</div>'
def chevrons(items):
    return '<div class="chev">'+''.join(f'<div style="background:{c}"><b>{t}</b><span>{w}</span><em>{d}</em></div>' for t,w,d,c in items)+'</div>'
def stairs(items):
    return '<div class="stairs">'+''.join(f'<div style="height:{18+i*9}mm;background:{c}"><b>{t}</b><code>{ex}</code></div>' for i,(t,ex,c) in enumerate(items))+'</div>'
def hub(center,items):
    pos=[(1,1),(1,3),(2,1),(2,3),(3,2)]
    cells=''.join(f'<div class="hc" style="grid-row:{r};grid-column:{c}"><i>{e}</i><b>{a}</b><span>{t}</span></div>' for (e,a,t),(r,c) in zip(items,pos))
    return f'<div class="hub">{cells}<div class="hcen" style="grid-row:1 / span 2;grid-column:2">{center}</div></div>'
# ---------- cover
cover=f'''<section class="pg cover" id="p1"><div class="br"><div class="ic">{logo}</div><div><b>CONCURSOS</b><em>DEL ESTADO</em></div></div>
<div class="badge">EBOOK GRATIS</div>
<h1>Concurso docente 2026<br><span>Preescolar y primaria</span></h1>
<p class="sub">Tu cargo explicado con la norma: funciones del manual, requisitos, puntos de antecedentes, lo que se enseña y se evalúa en cada nivel, y seis casos resueltos.</p>
<div class="chips"><span>Docente de preescolar</span><span>Docente de primaria</span><span>Aula multigrado</span><span>Escuela rural</span></div>
<div class="ill"><span>✏️</span><span>📚</span><span>🧸</span><span>🔢</span><span>🌱</span><span>🎨</span></div>
<div class="stats"><div><b>8.953</b>vacantes de docente de primaria</div><div><b>4.066</b>vacantes de docente de preescolar</div><div><b>55 %</b>pesa la prueba eliminatoria</div></div>
<div class="foot"><a class="u" href="{EB}">concursos<span>delestado</span>.com</a><div class="d"><a href="{WA}">WhatsApp 316 698 2472</a><br>Revisado el 13 de diciembre de 2026</div></div></section>'''
pages.append(cover)
# ---------- index (filled later)
pages.append('__TOC__')
TOC=[]
def T(n,cap,t): TOC.append((n,cap,t))
# p3 el concurso
T(3,'Inicio','Tu nivel en el concurso docente 2026')
page('p3','El concurso','Antes de empezar','Tu nivel en el concurso',f'''
<p class="lead">El proceso de selección de docentes y directivos docentes 2026 de la CNSC ofrece en preescolar y primaria más de 13.000 vacantes. Es el nivel con más plazas del concurso.</p>
<h2>Cómo se arma tu puntaje (100 %)</h2>
{bar([('Aptitudes y competencias básicas',55,' %','#1E5AA8'),('Psicotécnica',5,' %','#6B4FBB'),('Antecedentes',30,' %','#0E8A8C'),('Entrevista',10,' %','#D99A12')],'Solo la prueba de aptitudes es eliminatoria: necesitas 60 de 100 para seguir. Las otras tres ordenan a quienes pasan. Faltar a la entrevista da 0 puntos.')}
<h2>Los cuatro componentes de la prueba eliminatoria</h2>
{tiles([('📖','Lectura crítica',''),('🔢','Razonamiento cuantitativo',''),('🤝','Competencias blandas','Liderazgo, ética, equipo y ciudadanía'),('🎓','Saber disciplinar y pedagógico','Lo de tu nivel y cómo enseñarlo')])}
{norma('Anexo técnico 2026, numeral 2.1','contendrá los componentes de: 1. Lectura crítica; 2. Razonamiento cuantitativo; 3. Valoración de competencias blandas como liderazgo, ética, trabajo en equipo y ciudadanía; 4. Conocimientos disciplinares de la formación requerida para el empleo, y las competencias pedagógicas para evaluar, formar y enseñar.')}
{simple('Fechas','Inscripciones en vacantes <b>con reserva</b> para personas con discapacidad: del 23 de noviembre de 2026 al 15 de enero de 2027 (Resolución 11673 de 2026 de la CNSC). Las vacantes <b>sin reserva</b> aún no tienen fecha oficial; la CNSC la publica en su sitio y en SIMO.','term')}
<p class="tip">Vacantes: OPEC certificada en SIMO, corte 19/11/2026. Pesos: acuerdos de convocatoria, art. 13, y Anexo técnico, num. 6.1.</p>''',0,S+'/concursos/doc-guia-concurso')
# p4 manual
T(4,'Capítulo 1','Tu cargo en el Manual de Funciones')
page('p4','Manual de funciones','Capítulo 1','Tu cargo en el manual',f'''
<p class="lead">El Manual de Funciones (Resolución 3842 de 2022, Anexo Técnico I) es la base de la prueba disciplinar y de la entrevista.</p>
<h2>Funciones generales de todo docente de aula</h2><p>{lessonp('man-pri',0,0)}</p><p>{lessonp('man-pri',0,1)}</p>
<div class="grid2"><div class="card"><h3>Docente de preescolar</h3><p>{lessonp('man-pri',1,0)}</p><p>{lessonp('man-pri',1,1)}</p></div>
<div class="card"><h3>Docente de primaria</h3><p>{lessonp('man-pri',2,0)}</p></div></div>
<p class="tip">Resumen de la Resolución 3842 de 2022, Anexo Técnico I. Lee el texto completo en las fuentes del final.</p>''',1,S+'/concursos/doc-guia-manual')
# p5 requisitos y antecedentes
T(5,'','Requisitos y puntos de antecedentes')
page('p5','Requisitos y antecedentes','Capítulo 1','Requisitos y antecedentes',f'''
<div class="grid2"><div class="card"><p>{lessonp('man-pri',3,0)}</p></div><div class="card"><p>{lessonp('man-pri',3,1)}</p></div></div>
<h2>Cómo se puntúan tus antecedentes (30 %)</h2>
{bar([('Título mínimo',5,'','#1E5AA8'),('Educación afín',25,'','#0E8A8C'),('Otras áreas',10,'','#B23A5E'),('Saber Pro y lengua',15,'','#6B4FBB'),('Cursos',5,'','#D9622B'),('Experiencia',40,'','#2F9E5B')],'Los seis factores suman 100 puntos. La experiencia es el factor que más pesa.')}
<table class="sm"><tr><th>Factor</th><th>Puntos</th><th>Tope</th></tr>
<tr><td>1. Educación formal mínima (título del requisito)</td><td>5</td><td>5</td></tr>
<tr><td>2. Educación adicional en ciencias de la educación, afín al cargo</td><td>Licenciatura 10 · especialización 14 · maestría 18 · doctorado 25</td><td>25</td></tr>
<tr><td>3. Educación adicional en otras áreas</td><td>Profesional 4 · especialización 6 · maestría 8 · doctorado 10</td><td>10</td></tr>
<tr><td>4. Saber Pro y otros</td><td>Quintil 5: 9 · quintil 4: 3 · segunda lengua B2: 6</td><td>15</td></tr>
<tr><td>5. Formación continua (más de 100 h o 4 créditos, últimos 5 años)</td><td>1 por curso</td><td>5</td></tr>
<tr><td>6. Experiencia</td><td>Relacionada 4/año (hasta 20) · otros cargos docentes 3/año (hasta 15) · otra 1/año (hasta 5)</td><td>40</td></tr></table>
{simple('Para sacarle provecho',lessonp('ant-aula',1,0))}''',2,S+'/concursos/doc-guia-antecedentes')
# p6 primaria sistema y áreas
T(6,'Capítulo 2','Primaria: tus nueve áreas y tus referentes')
P0=L('esp-prim',0)
page('p6','Primaria','Capítulo 2 · Primaria','Tus nueve áreas y tus referentes',f'''
<p>{P0[1]}</p>
{norma('Ley 115 de 1994, art. 23. Áreas obligatorias y fundamentales','Para el logro de los objetivos de la educación básica se establecen áreas obligatorias y fundamentales del conocimiento y de la formación que necesariamente se tendrán que ofrecer de acuerdo con el currículo y el Proyecto Educativo Institucional.')}
<h2>Las nueve áreas obligatorias</h2>
{tiles([('🌱','Ciencias naturales y educación ambiental',''),('🗺️','Ciencias sociales y democracia',''),('🎨','Educación artística y cultural',''),('🤲','Ética y valores humanos',''),('⚽','Educación física, recreación y deporte',''),('🕊️','Educación religiosa',''),('📚','Humanidades, lengua castellana e idiomas',''),('➗','Matemáticas',''),('💻','Tecnología e informática','')],3,'tiles sm')}
<h2>Tus referentes de calidad</h2>{tbl(P0[4])}
{simple('Para el examen',re.sub(r'^<b>Para el examen.</b> ','',P0[7]),'exam')}''',3,S+'/concursos/doc-guia-preescolar-primaria')
# p7 enseñar todas las areas
T(7,'','Enseñar todas las áreas sin perder ninguna')
P1=L('esp-prim',1)
page('p7','Primaria','Capítulo 2 · Primaria','Enseñar todas las áreas',f'''
<p>{P1[1]}</p><p>{re.sub(r'<div class="tw">.*','',P1[2],flags=re.S)}</p>
{tiles([('🏛️','Constitución e instrucción cívica','Gobierno escolar del aula y acuerdos de convivencia'),('⚽','Tiempo libre, recreación y deporte','Juegos organizados y festivales deportivos'),('🌳','Protección del ambiente','Huerta escolar, residuos y cuidado del agua'),('☮️','Justicia, paz, democracia y valores','Resolución pacífica de conflictos y asambleas'),('💗','Educación sexual','Cuidado del cuerpo y autoprotección, según la edad')],5)}
<p>{re.sub(r'<div class="tw">.*','',P1[3],flags=re.S)}</p>
{hub('<i>💧</i><b>El agua de mi vereda</b><span>Un proyecto, cinco aprendizajes que se evalúan</span>',[('🌱','Ciencias','Estados y ciclo del agua; cuidado de las fuentes'),('➗','Matemáticas','Medir litros, tabla de consumo y gráfico de barras'),('📚','Lenguaje','Texto informativo y exposición oral'),('🗺️','Sociales','Quién usa el agua y cómo funciona el acueducto veredal'),('🎨','Artes','Cartel o mural de la campaña')])}
{simple('Error frecuente',re.sub(r'^<b>Error frecuente.</b> ','',P1[4]),'term')}''',4,S+'/concursos/doc-guia-preescolar-primaria')
# p8 alfabetización
T(8,'','Leer, escribir y pensar matemáticamente')
P2=L('esp-prim',2)
page('p8','Primaria','Capítulo 2 · Primaria','Leer, escribir y contar',f'''
{tbl(P2[1])}
<h2>Cómo avanza la escritura de «maleta»</h2>{stairs([('Presilábico','RTOA','#9AA8C4'),('Silábico','MLT','#6FA8FF'),('Silábico-alfabético','MALT','#2A6FC4'),('Alfabético','maleta','#0E8A8C')])}<div><div><p class="tip">{re.sub(r'^<b>En palabras simples.</b> ','',P2[3])}</p></div></div><p>{P2[5]}</p>
{simple('Para el examen',re.sub(r'^<b>Para el examen.</b> ','',P2[8]),'exam')}''',5,S+'/concursos/doc-guia-preescolar-primaria')
# p9 aula diversa
T(9,'','Aula diversa, inclusión y multigrado')
P3=L('esp-prim',3)
page('p9','Primaria','Capítulo 2 · Primaria','Aula diversa y multigrado',f'''
<p>{P3[1]}</p><p>{re.sub(r'<div class="tw">.*','',P3[2],flags=re.S)}</p>
{tiles([('👀','Varias formas de representar','Material concreto, imagen, texto ampliado y explicación oral'),('✍️','Varias formas de expresar','Escribir, dibujar, contar o construir lo aprendido'),('💡','Varias formas de motivar','Elegir tema, trabajar en parejas y metas claras')],3)}<p>{P3[3]}</p>
<p>{P3[5]}</p>
{simple('Para el examen',re.sub(r'^<b>Para el examen.</b> ','',P3[7]),'exam')}''',6,S+'/concursos/doc-guia-preescolar-primaria')
# p10 evaluar
T(10,'','Evaluar y retroalimentar en primaria')
P6=L('esp-prim',6)
page('p10','Primaria','Capítulo 2 · Primaria','Evaluar y retroalimentar',f'''
<p>{P6[1]}</p>
{chevrons([('Diagnóstica','Al empezar','Saber qué saben y planear desde ahí','#2A6FC4'),('Formativa','Durante el proceso','Retroalimentar y ajustar a tiempo','#0E8A8C'),('Sumativa','Al cerrar el período','Valorar lo logrado y contarlo a la familia','#D99A12')])}<p>{P6[3]}</p><p>{P6[4]}</p><p>{P6[5]}</p><p>{P6[6]}</p>
{simple('Errores frecuentes',re.sub(r'^<b>Errores frecuentes.</b> ','',P6[7]),'term')}
{simple('Para el examen',re.sub(r'^<b>Para el examen.</b> ','',P6[8]),'exam')}''',7,S+'/concursos/doc-guia-preescolar-primaria')
# p11 preescolar norma + rectoras
T(11,'Capítulo 3','Preescolar: el nivel y las actividades rectoras')
E0=L('esp-pre',0);E1=L('esp-pre',1)
page('p11','Preescolar','Capítulo 3 · Preescolar','Preescolar: lo que dice la norma',f'''
{tbl(E0[1])}<p>{E0[2]}</p>
<h2>Las cuatro actividades rectoras</h2>
{tiles([('🧸','El juego','Simboliza, crea reglas y resuelve problemas. Rincón de la tienda.'),('🎨','El arte','Expresa ideas y emociones. Pintar la salida al parque.'),('📖','La literatura','Amplía lenguaje e imaginación. Cuento en voz alta diario.'),('🔍','La exploración del medio','Observa y experimenta. ¿Qué flota y qué se hunde?')],4)}
{simple('Para el examen',re.sub(r'^<b>Para el examen.</b> ','',E0[5]),'exam')}''',8,S+'/concursos/doc-guia-preescolar-primaria')
# p12 preescolar evaluar
T(12,'','Preescolar: cómo se enseña y cómo se valora')
E3=L('esp-pre',3);E8=L('esp-pre',8)
page('p12','Preescolar','Capítulo 3 · Preescolar','Cómo se enseña y cómo se valora',f'''
<p>{re.sub(r'<div class="tw">.*','',E3[2],flags=re.S)}</p>{tbl(E3[2])}<p>{E3[3]}</p><p>{E3[5]}</p>
{norma('Decreto 1075 de 2015, art. 2.3.3.2.2.3.4','El resultado de la valoración y seguimiento se expresará en informes descriptivos y periódicos de corte cualitativo que permita a los docentes y familias, identificar el avance en el desarrollo y el aprendizaje de las niñas y los niños y planear acciones para continuar potenciando la experiencia educativa.')}
{simple('Ejemplo de informe',re.sub(r'^<b>Ejemplo de informe.</b> ','',E8[3]))}''',9,S+'/concursos/doc-guia-preescolar-primaria')
# casos
def caso(n,q):
    ops=''.join(f'<li>{html.escape(x)}</li>' for x in q['o']); letra='ABCD'[q['a']]
    return f'<div class="case"><div class="q">Caso {n}. {html.escape(q["q"])}</div><ol>{ops}</ol><p class="ans"><b>Respuesta: {letra}.</b> {html.escape(q["e"])}</p></div>'
QP=B['esp-prim']['preguntas'];QE=B['esp-pre']['preguntas']
T(13,'Capítulo 4','Casos resueltos de primaria')
page('p13','Casos','Capítulo 4 · Practica','Tres casos de primaria',caso(1,QP[0])+caso(2,QP[1])+caso(3,QP[3]),10,S+'/guias/simulacro-docentes')
T(14,'','Casos resueltos de preescolar')
page('p14','Casos','Capítulo 4 · Practica','Tres casos de preescolar',caso(4,QE[0])+caso(5,QE[2])+caso(6,QE[5])+f'<p class="tip">¿Quieres más? En la página tienes un <a href="{S}/guias/simulacro-docentes">simulacro gratis</a> con preguntas como estas.</p>',11,S+'/guias/simulacro-docentes')
# fuentes
T(15,'Fuentes','Dónde leer las normas completas')
seen=[];F=[]
for bid in ['esp-prim','esp-pre']:
    for f in B[bid]['fuentes']:
        if f['t'] not in seen: seen.append(f['t']);F.append(f)
fl=''.join(f'<li><a href="{html.escape(f["u"])}">{html.escape(f["t"])}</a></li>' for f in F)
page('p15','Fuentes','Fuentes','Dónde leer la norma completa',f'''
<p class="lead">Toca cualquier fuente para abrir el documento oficial.</p><ul class="src">{fl}</ul>
<h2>Sigue con estas guías gratis</h2><ul class="src">
<li><a href="{S}/guias/ebook-concurso-docente">Concurso docente 2026: tu ruta, paso a paso</a></li>
<li><a href="{S}/guias/ebook-soportes-docente">Tus documentos también compiten (soportes y antecedentes)</a></li>
<li><a href="{S}/guias/ebook-guia-estudio-docente">Guía de estudio del concurso docente 2026</a></li>
<li><a href="{S}/guias/simulacro-docentes">Simulacro gratis para docentes</a></li>
<li><a href="{S}/concursos/docentes-empleo-docente-de-primaria">Vacantes de docente de primaria por entidad</a></li>
<li><a href="{S}/concursos/docentes-empleo-docente-de-preescolar">Vacantes de docente de preescolar por entidad</a></li></ul>''',12,S+'/concursos/docentes')
# end page
end=f'''<section class="pg end" id="p16"><div class="br" style="display:flex;align-items:center;gap:4mm"><div style="width:20mm;height:19mm;background:#fff;border-radius:4mm;display:grid;place-items:center">{logo.replace('width="70" height="66"','width="58" height="54"')}</div><div><b style="font:700 18pt/1 S;display:block">CONCURSOS</b><em style="font:600 9pt M;letter-spacing:.42em;color:#2DD4BF;font-style:normal">DEL ESTADO</em></div></div>
<h1 style="margin-top:9mm;font-size:27pt">Estudia lo que le toca<br>a tu cargo</h1>
<p class="lead">Somos un proyecto colombiano e independiente. Hacemos cartillas interactivas por cargo para concursos de méritos de la CNSC, en lenguaje claro y con casos donde aplicas la norma.</p>
<div class="cta">Cartilla de preescolar y primaria: el manual de tu cargo, casos de aula, preguntas con explicación y simulacro con cronómetro</div>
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
pages.append(end)
T(16,'Final','Concursos del Estado: cartillas y contacto')
toc=''.join(f'<a class="toc-r{" toc-cap" if c else ""}" href="#p{n}"><span class="c">{c}</span><span class="t">{t}</span><span class="dots"></span><span class="n">{n}</span></a>' for n,c,t in TOC)
pages[1]=f'''<section class="pg" id="p2"><div class="hd"><span><b>{TIT}</b> · Concurso docente 2026</span><span>Índice</span></div><div class="pic">{PIC[13]}</div><p class="kick">Índice</p><h1>Tabla de contenido</h1>
<p class="lead">Toca cualquier tema para ir directo a su página. Cada página tiene arriba «Ver en la página» con más información del tema.</p><div class="toc">{toc}</div>
<div class="ft"><span><a href="{S}/">concursosdelestado.com</a></span><span><a class="wa" href="{WA}">WhatsApp 316 698 2472</a> · 2</span></div></section>'''
extra='''
a{color:#1E5AA8;text-decoration:none}.ft a{color:inherit}.ft a.wa{color:#12A05A}
.vp{position:absolute;top:10.5mm;right:17mm;font:600 8.5pt M;letter-spacing:.08em;color:#B5651D}
.pic{top:24mm}
.case .ans{margin:2mm 0 0;font-size:10.8pt;color:#33415C;background:#EAF7EF;border-radius:2mm;padding:2mm 3mm}
.case{border:1px solid #DCE2EE;font-size:10.6pt;padding:3mm 4mm;margin-bottom:3mm}.case .q{font-size:10.8pt}.case ol{font-size:10.6pt}.case li{margin-bottom:1mm}
ul.src li{margin-bottom:2mm}
.end a{color:#F6C445}.end .links a{display:block;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.2);border-radius:2.5mm;padding:2.6mm 4mm;color:#fff;font-weight:600}.end .links a.w{background:#12A05A;border-color:#12A05A}
.end .links{gap:2.5mm;margin-top:3mm}.end .legal{position:static;margin-top:3mm;font-size:8.6pt}.end h1{margin-top:7mm !important}.end .cta{margin:4mm 0;font-size:13.5pt}.end table{font-size:10.6pt}.end table a{color:#fff;text-decoration:underline}
.cover .foot a{color:#fff}.cover .foot .d a{color:#2DD4BF}

.vbar{display:flex;border-radius:3mm;overflow:hidden;margin:2mm 0 1.5mm;box-shadow:0 2mm 4mm rgba(11,27,63,.12)}
.vbar div{color:#fff;padding:2.6mm 2mm;min-width:0;display:flex;flex-direction:column;justify-content:center;border-right:1.5px solid #fff}
.vbar b{font:700 14pt/1 PS}.vbar div{align-items:center;padding:3mm 0}
.vleg{display:flex;flex-wrap:wrap;gap:1.5mm 4mm;font-size:9.4pt;color:#33415C;margin-bottom:1.5mm}.vleg i{display:inline-block;width:3mm;height:3mm;border-radius:1mm;margin-right:1.2mm;vertical-align:-.3mm}
.vcap{font-size:10pt;color:#53607A;margin:0 0 3mm}
.tiles{display:grid;gap:3mm;margin:2mm 0 3mm}
.tiles div{background:linear-gradient(160deg,#fff,#EEF4FF);border:1px solid rgba(42,111,196,.2);border-radius:3.5mm;padding:3mm;box-shadow:0 1.5mm 3mm rgba(11,27,63,.08);text-align:center}
.tiles i{display:block;font-style:normal;font-size:22pt;line-height:1.2;margin-bottom:1mm}.tiles b{display:block;font:700 10.5pt/1.2 PS;color:#0B1B3F}.tiles span{display:block;font-size:9pt;line-height:1.25;color:#53607A;margin-top:1mm}
.tiles.sm div{padding:2mm;display:flex;align-items:center;gap:2mm;text-align:left}.tiles.sm i{font-size:15pt;margin:0}.tiles.sm b{font-size:9.6pt}
.chev{display:flex;gap:1mm;margin:3mm 0 4mm}.chev div{flex:1;color:#fff;padding:3mm 7mm 3mm 6mm;clip-path:polygon(0 0,calc(100% - 5mm) 0,100% 50%,calc(100% - 5mm) 100%,0 100%,5mm 50%)}
.chev div:first-child{clip-path:polygon(0 0,calc(100% - 5mm) 0,100% 50%,calc(100% - 5mm) 100%,0 100%);padding-left:4mm}
.chev b{display:block;font:700 12pt PS}.chev span{display:block;font:600 8pt M;letter-spacing:.06em;text-transform:uppercase;opacity:.9}.chev em{display:block;font-style:normal;font-size:9.4pt;line-height:1.25;margin-top:1mm}
.stairs{display:flex;align-items:flex-end;gap:2.5mm;margin:2mm 0 3mm}.stairs div{flex:1;border-radius:3mm 3mm 0 0;color:#fff;padding:2.5mm;display:flex;flex-direction:column;justify-content:space-between}
.stairs b{font:700 10pt/1.15 PS}.stairs code{font:600 13pt M;background:rgba(255,255,255,.92);color:#0B1B3F;border-radius:1.5mm;padding:1mm 2mm;align-self:flex-start}
.hub{display:grid;grid-template-columns:1fr 46mm 1fr;gap:2.5mm 4mm;margin:2mm 0 3mm;align-items:center}
.hc{background:#F6F8FC;border:1px solid #DCE2EE;border-radius:3mm;padding:2.2mm 3mm}.hc i{font-style:normal;font-size:14pt;margin-right:1.5mm}.hc b{font:700 10.5pt PS;color:#0B1B3F}.hc span{display:block;font-size:9pt;line-height:1.25;color:#53607A}
.hcen{background:radial-gradient(circle at 35% 30%,#6FA8FF,#1E4FA8);color:#fff;border-radius:50%;width:44mm;height:44mm;justify-self:center;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:4mm;box-shadow:0 3mm 6mm rgba(30,79,168,.35)}
.hcen i{font-style:normal;font-size:20pt}.hcen b{font:700 11pt/1.15 PS}.hcen span{font-size:8.4pt;line-height:1.2;opacity:.9;margin-top:1mm}
.cover .ill{position:absolute;left:18mm;right:18mm;top:196mm;display:flex;justify-content:space-between}
.cover .ill span{width:22mm;height:22mm;border-radius:50%;display:grid;place-items:center;font-size:24pt;background:linear-gradient(145deg,rgba(255,255,255,.22),rgba(255,255,255,.06));border:1px solid rgba(255,255,255,.28);box-shadow:0 3mm 6mm rgba(0,0,0,.25)}
.box{font-size:11pt}.lead{font-size:12.6pt}p{font-size:11.4pt}
'''
doc=f'<!doctype html><html lang="es"><meta charset="utf-8"><title>Preescolar y primaria · Concurso docente 2026</title><style>{css}{extra}</style><body>'+'\n'.join(pages)+'</body></html>'
open(R+'pri/pri.html','w').write(doc); print('ok',len(pages))
