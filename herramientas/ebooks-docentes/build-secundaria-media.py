import json,re,html,sys
sys.path.insert(0,'/tmp/cce/ruta'); from eb_vis import *
R='/tmp/cce/ruta/'
css=open(R+'base.css').read(); logo=open(R+'logo.svg').read()
PIC=[open(R+f'pic{i}.svg').read() for i in range(15)]
o=json.load(open(R+'sec.json'));B={b['id']:b for b in o['bloques']}
S='https://www.concursosdelestado.com'
WA='https://wa.me/573166982472?text=Hola%2C%20vi%20el%20ebook%20de%20secundaria%20y%20media'
CANAL='https://whatsapp.com/channel/0029VbECnRe8qJ02MemQ2246'
TIT='Secundaria y media'
def L(bid,i): return B[bid]['lecciones'][i]['p']
def tbl(p):
    t=re.search(r'(<table.*?</table>)',p,re.S).group(1); return re.sub(r'<table[^>]*>','<table class="sm">',t)
pages=[];TOC=[]
def page(n,hdr,kick,h1,body,pic=0,link=None):
    pid=f'p{n}'; lk=f'<a class="vp" href="{link}">Ver en la página →</a>' if link else ''
    pages.append(f'''<section class="pg" id="{pid}">{lk}<div class="hd"><span><b>{TIT}</b> · Concurso docente 2026</span><span>{hdr}</span></div><div class="pic">{PIC[pic%15]}</div><p class="kick">{kick}</p><h1>{h1}</h1>{body}
<div class="ft"><span><a href="{S}/">concursosdelestado.com</a> · <a href="#p2">Volver al índice</a></span><span><a class="wa" href="{WA}">WhatsApp 316 698 2472</a> · {n}</span></div></section>''')
def norma(src,txt): return f'<div class="box norma"><span class="src">{src}</span><q>{txt}</q></div>'
def simple(lbl,txt,cls='simple'): return f'<div class="box {cls}"><span class="lbl">{lbl}</span>{txt}</div>'
def strip(lbl,p): return re.sub(r'^<b>'+re.escape(lbl)+r'\.?</b>\s*','',p)
AREAS=[ # id, nombre, emoji, vacantes (OPEC corte 19/11/2026), sub, man-sec titles idx, slug
('esp-mat','Matemáticas','➗',2204,'',5,'docentes-empleo-docente-de-matematicas'),
('esp-ing','Idioma extranjero: inglés','🇬🇧',1963,'',12,'docentes-empleo-docente-de-ingles'),
('esp-soc','Ciencias sociales, historia, geografía, constitución y democracia','🗺️',1679,'',6,'docentes-empleo-docente-de-ciencias-sociales'),
('esp-len','Humanidades y lengua castellana','📚',1531,'',7,'docentes-empleo-docente-de-humanidades-y-lengua-castellana'),
('esp-nat','Ciencias naturales: biología, química y física','🔬',1362+868+359,'Ciencias naturales y educación ambiental 1.362 · Química 868 · Física 359',8,'docentes-empleo-docente-de-ciencias-naturales'),
('esp-tec','Tecnología e informática','💻',1182,'',11,'docentes-empleo-docente-de-tecnologia-e-informatica'),
('esp-efi','Educación física, recreación y deporte','⚽',894,'',18,'docentes-empleo-docente-de-educacion-fisica'),
('esp-art','Educación artística: música, danzas, artes plásticas y escénicas','🎨',510+388+375+89,'Música 510 · Artes plásticas 388 · Danzas 375 · Artes escénicas 89',17,'docentes-empleo-docente-de-musica'),
('esp-rel','Educación religiosa','🕊️',194,'',13,'docentes-empleo-docente-de-educacion-religiosa'),
('esp-fil','Filosofía','🦉',171,'',21,'docentes-empleo-docente-de-filosofia'),
('esp-eti','Ética y valores humanos','🤲',148,'',19,'docentes-empleo-docente-de-etica-y-valores-humanos'),
('esp-eco','Ciencias económicas y políticas','📈',80,'',20,'docentes-empleo-docente-de-ciencias-economicas-y-politicas'),
]
TOT=sum(a[3] for a in AREAS)
SH={'Idioma extranjero: inglés': 'Inglés', 'Ciencias sociales, historia, geografía, constitución y democracia': 'Ciencias sociales', 'Humanidades y lengua castellana': 'Lengua castellana', 'Ciencias naturales: biología, química y física': 'Ciencias naturales', 'Educación física, recreación y deporte': 'Educación física', 'Educación artística: música, danzas, artes plásticas y escénicas': 'Educación artística', 'Ética y valores humanos': 'Ética y valores'}
short=lambda nm: SH.get(nm,nm)
fmt=lambda n: f'{n:,}'.replace(',','.')
# cover
pages.append(f'''<section class="pg cover" id="p1"><div class="br"><div class="ic">{logo}</div><div><b>CONCURSOS</b><em>DEL ESTADO</em></div></div>
<div class="badge">EBOOK GRATIS</div>
<h1>Concurso docente 2026<br><span>Secundaria y media</span></h1>
<p class="sub">Tu área explicada con la norma: funciones del docente de área, títulos que te habilitan, puntos de antecedentes y un caso resuelto por cada una de las doce áreas.</p>
<div class="chips"><span>Matemáticas</span><span>Inglés</span><span>Sociales</span><span>Lenguaje</span><span>Naturales</span><span>y 7 áreas más</span></div>
<div class="ill"><span>➗</span><span>🔬</span><span>📚</span><span>🗺️</span><span>💻</span><span>🎨</span></div>
<div class="stats"><div><b>{fmt(TOT)}</b>vacantes de docente de área en secundaria y media</div><div><b>17</b>empleos de área en la OPEC</div><div><b>55 %</b>pesa la prueba eliminatoria</div></div>
<div class="foot"><a class="u" href="{S}/concursos/doc-guia-areas">concursos<span>delestado</span>.com</a><div class="d"><a href="{WA}">WhatsApp 316 698 2472</a><br>Revisado el 13 de diciembre de 2026</div></div></section>''')
pages.append('__TOC__')
# p3 concurso
TOC.append((3,'Inicio','Tu nivel en el concurso docente 2026'))
page(3,'El concurso','Antes de empezar','Tu nivel en el concurso',f'''
<p class="lead">En secundaria y media el concurso ofrece {fmt(TOT)} vacantes repartidas en 17 empleos de área. Cada área es un empleo distinto en la OPEC, con su propia lista de elegibles.</p>
<h2>Cómo se arma tu puntaje (100 %)</h2>
{bar([('Aptitudes y competencias básicas',55,' %','#1E5AA8'),('Psicotécnica',5,' %','#6B4FBB'),('Antecedentes',30,' %','#0E8A8C'),('Entrevista',10,' %','#D99A12')],'Solo la prueba de aptitudes es eliminatoria: necesitas 60 de 100 para seguir. Las otras tres ordenan a quienes pasan. Faltar a la entrevista da 0 puntos.')}
<h2>Los cuatro componentes de la prueba eliminatoria</h2>
{tiles([('📖','Lectura crítica',''),('🔢','Razonamiento cuantitativo',''),('🤝','Competencias blandas','Liderazgo, ética, equipo y ciudadanía'),('🎓','Saber disciplinar y pedagógico','Lo de tu área y cómo enseñarlo')])}
{norma('Anexo técnico 2026, numeral 2.1','contendrá los componentes de: 1. Lectura crítica; 2. Razonamiento cuantitativo; 3. Valoración de competencias blandas como liderazgo, ética, trabajo en equipo y ciudadanía; 4. Conocimientos disciplinares de la formación requerida para el empleo, y las competencias pedagógicas para evaluar, formar y enseñar.')}
{simple('Fechas','Inscripciones en vacantes <b>con reserva</b> para personas con discapacidad: del 23 de noviembre de 2026 al 15 de enero de 2027 (Resolución 11673 de 2026 de la CNSC). Las vacantes <b>sin reserva</b> aún no tienen fecha oficial; la CNSC la publica en su sitio y en SIMO.','term')}''',0,S+'/concursos/doc-guia-concurso')
# p4 areas + manual
TOC.append((4,'Capítulo 1','Tu cargo: docente de área en el manual'))
M0=L('man-sec',0);M1=L('man-sec',1)
page(4,'Manual de funciones','Capítulo 1','Docente de área: tu cargo',f'''
<p class="lead">El Manual de Funciones (Resolución 3842 de 2022, Anexo Técnico I) define las funciones del docente de área de conocimiento. Este es su resumen.</p>
<div class="box term"><span class="lbl">Funciones específicas</span>{M0[0]} {M0[1]}</div>
<p>{M1[0]}</p>
<h2>Vacantes por área (secundaria y media)</h2>
{tiles([(a[2],short(a[1]),fmt(a[3])+' vacantes') for a in AREAS],4,'tiles sm2')}
<p class="tip">{M1[1]} Vacantes: OPEC certificada en SIMO, corte 19/11/2026.</p>''',1,S+'/concursos/doc-guia-manual')
# p5 requisitos y antecedentes
TOC.append((5,'','Requisitos, no licenciados y antecedentes'))
M3=L('man-sec',3)
q=re.search(r'<b>(.*?)</b><i>“(.*?)”</i>',M3[1],re.S)
page(5,'Requisitos y antecedentes','Capítulo 1','Requisitos y antecedentes',f'''
<p>Cada área tiene su lista de títulos habilitantes: licenciaturas y títulos profesionales. La encuentras en la página de tu área en este ebook. Si eres profesional sin licenciatura, esto es lo que te exige la norma:</p>
{norma(q.group(1),q.group(2))}
<p>{strip('Cómo se lee',M3[2])}</p>
<h2>Cómo se puntúan tus antecedentes (30 %)</h2>
{bar([('Título mínimo',5,'','#1E5AA8'),('Educación afín',25,'','#0E8A8C'),('Otras áreas',10,'','#B23A5E'),('Saber Pro y lengua',15,'','#6B4FBB'),('Cursos',5,'','#D9622B'),('Experiencia',40,'','#2F9E5B')],'Los seis factores suman 100 puntos. La experiencia como docente relacionada con el cargo da 4 puntos por año, hasta 20.')}
{simple('Para sacarle provecho',L('ant-aula',1)[1])}''',2,S+'/concursos/doc-guia-antecedentes')
# p6 direccion de grupo
TOC.append((6,'','Dirección de grupo y funciones en la práctica'))
M4=L('man-sec',4)
page(6,'Funciones en la práctica','Capítulo 1','Tus funciones en la práctica',f'''
<p>{strip('Funciones frecuentes',M4[1])}</p>
{tiles([('📝','Planear y evaluar','Clases del área con el SIEE del colegio'),('🧭','Dirección de grupo','Acompañar y hacer seguimiento a un curso'),('⚖️','Comisiones de evaluación','Decidir apoyos y promoción con otros docentes'),('👪','Familias','Atender a padres y acudientes'),('🌎','Proyectos transversales','Y participar en el PEI')],5)}
<div class="case"><div class="q">{M4[2]}</div></div><div class="case"><div class="q">{M4[3]}</div></div><div class="case"><div class="q">{M4[4]}</div></div>
{simple('Para el examen',strip('Cómo te lo preguntan',M4[5]),'exam')}''',3,S+'/concursos/doc-guia-gestion-aula')
# area pages
def caso(q):
    ops=''.join(f'<li>{html.escape(x)}</li>' for x in q['o'])
    return f'<div class="case"><div class="q">Caso. {html.escape(q["q"])}</div><ol>{ops}</ol><p class="ans"><b>Respuesta: {"ABCD"[q["a"]]}.</b> {html.escape(q["e"])}</p></div>'
def first_items(txt,k):
    body=re.sub(r'^<b>.*?</b>\s*','',txt).rstrip('.'); items=[x.strip() for x in body.split(';') if x.strip()]
    return items[:k],len(items)
CORE={'CNSC','SIMO'}
TAILS=['como se ha hecho en años anteriores','porque así lo sugirieron varios colegas','para cumplir a tiempo con lo que pide la coordinación','según la costumbre que se mantiene','que es la salida más rápida en ese momento']
n=7; FU=[]
TIGHT={'esp-ing','esp-soc','esp-eco','esp-tec','esp-art'}
for bid,name,em,vac,sub,ti,slug in AREAS:
    b=B[bid]; l0=' '.join(b['lecciones'][0]['p'])
    src=re.search(r'<b>(Ley 115[^<]*)</b>',l0).group(1)
    mi=[i for i,l in enumerate(b['lecciones']) if 'manual' in l['t'].lower()][0]
    man=' '.join(re.sub(r'<blockquote.*?</blockquote>','',p,flags=re.S) for p in b['lecciones'][mi]['p'][:2] if 'blockquote' not in p or len(p)<600)
    man=re.sub(r'<figure.*?</figure>|<div class="tw">.*?</div>','',man,flags=re.S)
    man=re.sub(r'<b>Qué evalúa\.</b>\s*','',man)
    sents=re.split(r'(?<=\.)\s+(?=[A-ZÁÉÍÓÚ<])',man.strip()); man=''
    for x in sents:
        if len(re.sub('<[^>]+>','',man+x))>(250 if bid in TIGHT else 430) and man: break
        man+=x+' '
    T=L('man-sec',ti); K=3 if bid in TIGHT else 4
    lic,nl=first_items(T[0],K); pro,npf=first_items(T[1],K)
    qs=[q for q in b['preguntas'] if len(q['q'])>130 and not q.get('caso') and re.search(r'\b(tu|tus|Tienes|Eres|Te|Planeas|estudiantes|curso|clase|colegio|docente)\b',q['q']) and not any(t in x for x in q['o'] for t in TAILS)] or b['preguntas']
    qq=min(qs,key=lambda q: len(q['q'])+sum(len(x) for x in q['o'])+len(q['e']))
    TOC.append((n,'Capítulo 2' if n==7 else '',short(name)))
    subl=f'<p class="tip">{sub}</p>' if sub else ''
    body=f'''<div class="ahead"><i>{em}</i><div><b>{fmt(vac)}</b> vacantes · {name}<br><span>Tu área nace de: {src}</span></div></div>{subl}
<div class="box term"><span class="lbl">Lo que te exige el manual</span>{man}</div>
<div class="grid2"><div class="card"><h3>Licenciaturas que habilitan (algunas)</h3><ul>{''.join('<li>'+x+'</li>' for x in lic)}</ul>{'<p class="tip">Y '+str(nl-len(lic))+' más en la lista del manual.</p>' if nl>len(lic) else ''}</div>
<div class="card"><h3>Títulos profesionales que habilitan (algunos)</h3><ul>{''.join('<li>'+x+'</li>' for x in pro)}</ul><p class="tip">{'Y '+str(npf-len(pro))+' más. ' if npf>len(pro) else ''}Si no eres licenciado, debes cumplir el requisito de pedagogía.</p></div></div>
{caso(qq)}
{'' if bid in {'esp-ing','esp-eco','esp-soc'} else '<div class="refs"><b>Referentes de tu área:</b> '+' · '.join('<a href="'+html.escape(f['u'])+'">'+html.escape(re.sub(r'^(MEN|MinEducación): ','',f['t']))+'</a>' for f in b['fuentes'] if not (f['t'].startswith('CNSC') or f['t'].startswith('SIMO') or f['t'].startswith('MEN: Resolución 3842') or f['t'].startswith('Decreto 1075 de 2015, arts. 2.4.1.5')))+'</div>'}'''
    page(n,'Tu área','Capítulo 2 · Áreas',short(name),body,4+n,S+'/concursos/'+slug)
    FU.append((em,short(name),[f for f in b['fuentes'] if not (f['t'].startswith('CNSC') or f['t'].startswith('SIMO') or f['t'].startswith('MEN: Resolución 3842') or f['t'].startswith('Decreto 1075 de 2015, arts. 2.4.1.5'))]))
    n+=1
# fuentes
TOC.append((n,'Fuentes','Dónde leer las normas de tu área'))
fl=''.join(f'<div class="fa"><b>{e} {nm}</b>'+''.join(f'<a href="{html.escape(f["u"])}">{html.escape(f["t"])}</a>' for f in fs)+'</div>' for e,nm,fs in FU)
page(n,'Fuentes','Fuentes','Dónde leer la norma completa',f'''
<p class="lead">Para todas las áreas: <a href="https://www.cnsc.gov.co">CNSC</a> · <a href="https://simo.cnsc.gov.co">SIMO</a> · <a href="https://www.alcaldiabogota.gov.co/sisjur/normas/Norma1.jsp?i=122207">Resolución 3842 de 2022 (Manual de Funciones)</a> · <a href="https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=62511">Decreto 1075 de 2015</a>. Y por área:</p>
<div class="fgrid">{fl}</div>
<h2>Sigue con estas guías gratis</h2><p><a href="{S}/guias/ebook-concurso-docente">Tu ruta, paso a paso</a> · <a href="{S}/guias/ebook-soportes-docente">Tus documentos también compiten</a> · <a href="{S}/guias/ebook-guia-estudio-docente">Guía de estudio</a> · <a href="{S}/guias/simulacro-docentes">Simulacro gratis</a></p>''',12,S+'/concursos/doc-guia-areas')
n+=1
end=f'''<section class="pg end" id="p{n}"><div class="br" style="display:flex;align-items:center;gap:4mm"><div style="width:20mm;height:19mm;background:#fff;border-radius:4mm;display:grid;place-items:center">{logo.replace('width="70" height="66"','width="58" height="54"')}</div><div><b style="font:700 18pt/1 S;display:block">CONCURSOS</b><em style="font:600 9pt M;letter-spacing:.42em;color:#2DD4BF;font-style:normal">DEL ESTADO</em></div></div>
<h1 style="margin-top:9mm;font-size:27pt">Estudia lo que le toca<br>a tu cargo</h1>
<p class="lead">Somos un proyecto colombiano e independiente. Hacemos cartillas interactivas por cargo para concursos de méritos de la CNSC, en lenguaje claro y con casos donde aplicas la norma.</p>
<div class="cta">Cartilla de secundaria y media: el manual de tu área, casos de aula, preguntas con explicación y simulacro con cronómetro</div>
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
<p class="lead">Toca cualquier tema para ir directo a su página. Busca tu área en el capítulo 2.</p><div class="toc">{toc}</div>
<div class="ft"><span><a href="{S}/">concursosdelestado.com</a></span><span><a class="wa" href="{WA}">WhatsApp 316 698 2472</a> · 2</span></div></section>'''
more='''
.tiles.sm2 div{padding:2mm 2.4mm;display:grid;grid-template-columns:auto 1fr;grid-template-rows:auto auto;column-gap:2mm;text-align:left;align-items:center}.tiles.sm2 i{grid-row:1/3;font-size:15pt;margin:0}.tiles.sm2 b{font-size:9.4pt}.tiles.sm2 span{margin:0;font-size:8.6pt}
.ahead{display:flex;align-items:center;gap:4mm;background:linear-gradient(145deg,#0B1B3F,#1E4FA8);color:#fff;border-radius:4mm;padding:3mm 5mm;margin:1mm 0 3mm}.ahead i{font-style:normal;font-size:26pt}.ahead b{font:700 20pt PS;color:#F6C445}.ahead div{font-size:10.4pt}.ahead span{font-size:9.6pt;color:#C9D4EA}
.card ul{margin:1mm 0 1mm;padding-left:5mm;font-size:10pt}.card li{margin-bottom:.8mm}.card h3{font-size:11pt}
.refs{font-size:9.6pt;background:#FFF8E6;border-radius:2.5mm;padding:2.5mm 3.5mm;margin-top:3mm}.refs b{color:#8A5A00}
.fgrid{display:grid;grid-template-columns:1fr 1fr;gap:2.5mm}.fa{background:#F6F8FC;border:1px solid #DCE2EE;border-radius:2.5mm;padding:2mm 3mm;font-size:9.2pt;line-height:1.3}.fa b{display:block;font:700 10pt PS;color:#0B1B3F;margin-bottom:1mm}.fa a{display:block;margin-bottom:.8mm}
'''
doc=f'<!doctype html><html lang="es"><meta charset="utf-8"><title>Secundaria y media · Concurso docente 2026</title><style>{css}{extra}{more}</style><body>'+'\n'.join(pages)+'</body></html>'
open(R+'sec/sec.html','w').write(doc); print('ok',len(pages),'total vac',TOT)
