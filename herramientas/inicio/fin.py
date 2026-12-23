import re,zipfile,io
exec(open('nuevo.py').read())
t=open('nuevo.html').read()
def r(a,b,n=1):
    global t; c=t.count(a); assert c>=n,(c,a[:70]); t=t.replace(a,b)
# textos al dia, en tuteo
r('En Procuraduría, la guía sigue las funciones y requisitos de tu empleo. En DIAN, los indicadores de tu empleo, con la lección de cada uno.','Tu ruta sale de las funciones y los requisitos de tu empleo, con las lecciones que le corresponden.')
r('Cada tema explica la norma con sus palabras y cita el artículo exacto.','Cada tema explica la norma en palabras sencillas y cita el artículo exacto.')
r('Deslice con el dedo','Desliza con el dedo')
r('Escribe el nombre, el código o el N.º de empleo en «Verifica tu nivel» y la cartilla se arma para ese cargo: en DIAN, con las funciones y los indicadores de tu empleo; en Procuraduría, con las funciones y requisitos de cada empleo de la convocatoria','Escribe el nombre, el código o el N.º de empleo en el buscador del inicio y la cartilla se arma para ese cargo, con las funciones y los requisitos de cada empleo')
t=t.replace('En la evaluación de muestra hay diez preguntas de cada concurso, con la respuesta razonada.','El simulacro gratis tiene 30 preguntas con la razón de cada respuesta.')
t=t.replace('hasta $60.000 en DIAN y CAR, y hasta $65.000 en la Procuraduría','hasta $60.000 en CAR y ESE 2, y hasta $65.000 en Procuraduría y Docentes')
t=t.replace('¿Esto es oficial de la DIAN o de la Procuraduría?','¿Esto es oficial de la Procuraduría o de la CNSC?').replace('No tiene relación con la DIAN, la Procuraduría General de la Nación ni la CNSC.','No tiene relación con la Procuraduría General de la Nación, la CNSC ni las entidades de cada concurso.')
t=t.replace('Lo único que se descarga es la guía gratuita de muestra.','Lo que sí puedes descargar son los ebooks gratuitos.')
t=re.sub(r'Guías nuevas, cambios en la plataforma y noticias de la DIAN, Procuraduría, CAR y Docentes\. Sin spam','Guías nuevas, cambios en la plataforma y noticias de tu concurso. Sin spam',t)
t=t.replace('Cartillas Procuraduría, CAR, ESE 2, Docentes y DIAN |','Cartillas Procuraduría, CAR, Docentes y ESE 2 |').replace('concursos Procuraduría, CAR, ESE 2, Docentes y DIAN:','concursos Procuraduría, CAR, Docentes y ESE 2:').replace('concursos DIAN, Procuraduría, CAR y Docentes: lecciones','concursos Procuraduría, CAR, Docentes y ESE 2: lecciones')
# anclas que usan otras paginas
t=t.replace('<div class="nv-f"><div>','<div class="nv-f" id="guias"><div>',1)
for n,i in(('/procuraduria','procuraduria'),('/concursos/corporaciones-autonomas-regionales','car'),('/concursos/ese-2','ese')): t=t.replace(f'" href="{n}"><span class="nv-h">',f'" id="{i}" href="{n}"><span class="nv-h">',1)
osc='''
.nv{--t:#0B1B3F;--m:#44546F;--c:#fff;--e:#D5DEEC;--v:#0B5CAD}
html[data-theme="dark"] .nv{--t:#EEF3FF;--m:#B6C3DE;--c:#16213F;--e:#2B3A63;--v:#8DB8F2;background:#0B1226;color:var(--t)}
html[data-theme="dark"] :is(.nv-az,.nv-vi,.nv-am){background:#101A35}
html[data-theme="dark"] .nv a:not(.nv-b):not(.nv-c){color:var(--v)}
html[data-theme="dark"] .nv :is(.nv-l,.nv-n,.nv-t span,.nv-p span,.nv-f span,cite,.nv-w p),html[data-theme="dark"] .nv-ok{color:var(--m)}
html[data-theme="dark"] .nv a.nv-c,html[data-theme="dark"] .nv-tb div{background:var(--c);border-color:var(--e);color:var(--t)}
html[data-theme="dark"] .nv-tb li{border-color:var(--e)}html[data-theme="dark"] .nv-ok li::before{color:#2DD4BF}
html[data-theme="dark"] .nv a.nv-b.s{background:transparent;color:#fff;border-color:#8DA2D0}
.nv-w p+p{margin-top:.8rem}.nv-w a{display:inline-block;margin-top:.9rem}
html.ce-arriba :is(.cec-tip,.cec-dog,#ce-share){display:none!important}
html[data-theme="dark"] body .hero .hl .eyebrow{color:#5EEAD4!important}html[data-theme="dark"] .nv-t i{box-shadow:inset 0 0 0 1px rgba(255,255,255,.35)}
</style>'''
i=t.index('<style id="nv">'); j=t.index('</style>',i); t=t[:j]+osc+t[j+8:]
t=t.replace('</main>','<script>(function(){var d=document.documentElement;function f(){d.classList.toggle("ce-arriba",window.scrollY<560)}f();addEventListener("scroll",f,{passive:true})})();</script></main>',1)
open('nuevo.html','w').write(t)
# pagina Quienes somos
z=zipfile.ZipFile(io.BytesIO(open('HEAD.pak','rb').read()[35:])); q=z.read('terminos.html').decode()
i=q.index('<div class="wrap">\n<a class="back"'); j=q.index('<footer class="cefoot">')
D='Quiénes hacemos Concursos del Estado: aspirantes de Tunja, Boyacá. Nuestra misión, visión y valores.'
q=q.replace('Términos de uso | Concursos del Estado','Quiénes somos | Concursos del Estado').replace('Condiciones de uso de las cartillas de estudio de Concursos del Estado.',D).replace('https://www.concursosdelestado.com/terminos','https://www.concursosdelestado.com/quienes-somos')
i=q.index('<div class="wrap">\n<a class="back"'); j=q.index('<footer class="cefoot">')
V=[('Mérito','El acceso al empleo público se decide por conocimientos y capacidades.'),('Transparencia','Informamos qué incluye cada cartilla, qué no promete y cuál es el origen de la información.'),('Rigor','Contrastamos el contenido con la norma y los documentos del concurso, y lo corregimos cuando cambian.'),('Honestidad','No garantizamos resultados ni utilizamos testimonios inventados.'),('Accesibilidad','Precio moderado, uso desde el celular y contenido gratuito de muestra.')]
K=[('Contenido gratuito','Mantenemos pruebas y capítulos abiertos para que cualquier persona practique sin costo.'),('Información clara','Compartimos avisos útiles sobre los concursos, siempre con enlace a la fuente oficial.'),('Cero atajos','Rechazamos toda oferta de aprobar un concurso al margen del mérito. Aquí únicamente se estudia.'),('Tus datos','Usamos tu nombre, correo y celular para crear y gestionar tu acceso, darte soporte y avisarte de novedades de tu cartilla, con tu autorización.')]
ul=lambda L:'<ul>'+''.join(f'<li><b>{a}.</b> {b}</li>' for a,b in L)+'</ul>'
c='''<div class="wrap">
<a class="back" href="/">← Volver a Concursos del Estado</a>
<h1>Quiénes somos</h1>
<p>Concursos del Estado es un emprendimiento boyacense. Nació en Tunja con una idea sencilla: que quien se prepara para un concurso público encuentre en un solo lugar la norma citada, preguntas de caso con la razón de cada respuesta y un precio justo.</p>
<p>Somos aspirantes que hemos participado en concursos de mérito. Conocemos la dificultad de ordenar cientos de normas y temas sin saber cuáles se evalúan en cada empleo; por eso elaboramos material de estudio por cargo, claro y verificable. Somos un proyecto independiente y pequeño, y cuando escribes te responde una persona.</p>
<h2>Qué hacemos</h2>
<p>Tomamos el manual de funciones de tu empleo y lo convertimos en una ruta de estudio: lecciones, preguntas con la razón de cada respuesta y fichas de repaso. Citamos la norma para que puedas verificarla en la fuente.</p>
<h2>Misión</h2>
<p>Acompañar a quienes aspiran a un empleo público con material de estudio claro, riguroso y accesible, para que se presenten a las pruebas debidamente preparados y compitan por mérito.</p>
<h2>Visión</h2>
<p>Ser en Colombia un referente de preparación íntegra para los concursos del Estado, con presencia en los principales procesos de selección por mérito.</p>
<h2>Nuestros valores</h2>
'''+ul(V)+'''
<h2>Nuestro compromiso</h2>
<p>Un Estado con servidores seleccionados por mérito presta mejores servicios.</p>
'''+ul(K)+'''
<p>No tenemos relación con la CNSC, la Procuraduría ni las demás entidades de los concursos. <a href="/#concursos-inicio">Mira los concursos disponibles</a>.</p>
'''
q=q[:i]+c+q[j:]; q=re.sub(r'<div class="ce-side"><aside class="hpay".*?</aside></div>','',q,count=1,flags=re.S); q=q.replace('</head>','<style>footer.cefoot p,footer.cefoot p b{color:#C9D4EC!important}</style></head>',1); open('quienes-somos.html','w').write(q); print(len(t),len(q),t.count('DIAN'),[t[max(0,m.start()-60):m.end()+30].replace('\n',' ') for m in re.finditer('DIAN',re.sub(r'<script.*?</script>','',t,flags=re.S))][:14])
