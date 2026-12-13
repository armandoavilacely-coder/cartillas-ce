# -*- coding: utf-8 -*-
# Ebook: soportes, SIMO y valoración de antecedentes. Se ejecuta dentro de build.py.

def flujo(items):
    out='<div class="flow">'
    for i,(t,d) in enumerate(items):
        if i: out+='<i>▼</i>'
        out+='<div><b>%s.</b> %s</div>'%(t,d)
    return out+'</div>'

# 1. Portada
page('', '''<div class="br"><div class="ic">%s</div><div><b>CONCURSOS</b><em>DEL ESTADO</em></div></div>
<div class="badge">EBOOK GRATIS</div>
<h1>Tus documentos<br><span>también compiten</span></h1>
<p class="sub">Soportes, SIMO y valoración de antecedentes en el concurso docente 2026: qué subir, cómo debe decirlo cada certificado y cuántos puntos te da.</p>
<div class="chips"><span>Docentes de aula</span><span>Docente orientador</span><span>Rector</span><span>Coordinador</span><span>Director rural</span></div>
<div class="cart">%s</div>
<div class="stats"><div><b>1</b>fecha de corte que lo decide todo</div><div><b>6</b>factores con sus topes, por cargo</div><div><b>12</b>errores que te pueden dejar por fuera</div></div>
<div class="foot"><div class="u">concursosdelestado<span>.com</span></div><div class="d">Edición de diciembre de 2026<br>Con el Anexo técnico de la CNSC</div></div>''' % (lg(70,66),cover_scene()), 'cover')

# 2. Cómo usar
page('Índice', ic='libro', body='''<p class="kick">Índice</p>
<h1>Tabla de contenido</h1>
<p class="lead">Toca cualquier tema para ir directo a su página. Al pie de cada página tienes el enlace «Volver al índice».</p>
<div class="toc"><a class="toc-r toc-cap" href="#p{p:antes}"><span class="c">Inicio</span><span class="t">Por qué tus documentos importan tanto</span><span class="dots"></span><span class="n">{p:antes}</span></a><a class="toc-r toc-cap" href="#p{p:ruta}"><span class="c">Capítulo 1</span><span class="t">El camino que recorren tus documentos</span><span class="dots"></span><span class="n">{p:ruta}</span></a><a class="toc-r" href="#p{p:corte}"><span class="c"></span><span class="t">La fecha de corte: lo que cuenta y lo que no</span><span class="dots"></span><span class="n">{p:corte}</span></a><a class="toc-r toc-cap" href="#p{p:simo}"><span class="c">Capítulo 2</span><span class="t">SIMO paso a paso y las reglas del archivo</span><span class="dots"></span><span class="n">{p:simo}</span></a><a class="toc-r toc-cap" href="#p{p:cert}"><span class="c">Capítulo 3</span><span class="t">Qué debe decir cada certificado</span><span class="dots"></span><span class="n">{p:cert}</span></a><a class="toc-r" href="#p{p:cert2}"><span class="c"></span><span class="t">Certificados de experiencia</span><span class="dots"></span><span class="n">{p:cert2}</span></a><a class="toc-r" href="#p{p:chk}"><span class="c"></span><span class="t">Lista de chequeo para imprimir</span><span class="dots"></span><span class="n">{p:chk}</span></a><a class="toc-r toc-cap" href="#p{p:tab}"><span class="c">Capítulo 4</span><span class="t">Cuántos puntos da cada cosa</span><span class="dots"></span><span class="n">{p:tab}</span></a><a class="toc-r" href="#p{p:aula}"><span class="c"></span><span class="t">Tabla de docente de aula</span><span class="dots"></span><span class="n">{p:aula}</span></a><a class="toc-r" href="#p{p:ori}"><span class="c"></span><span class="t">Tabla de docente orientador</span><span class="dots"></span><span class="n">{p:ori}</span></a><a class="toc-r" href="#p{p:tabd}"><span class="c"></span><span class="t">Tabla de directivos docentes</span><span class="dots"></span><span class="n">{p:tabd}</span></a><a class="toc-r toc-cap" href="#p{p:reg}"><span class="c">Capítulo 5</span><span class="t">Las reglas finas del puntaje</span><span class="dots"></span><span class="n">{p:reg}</span></a><a class="toc-r" href="#p{p:ej}"><span class="c"></span><span class="t">Un ejemplo calculado</span><span class="dots"></span><span class="n">{p:ej}</span></a><a class="toc-r toc-cap" href="#p{p:err}"><span class="c">Capítulo 6</span><span class="t">12 errores frecuentes</span><span class="dots"></span><span class="n">{p:err}</span></a><a class="toc-r" href="#p{p:rec}"><span class="c"></span><span class="t">Cómo reclamar</span><span class="dots"></span><span class="n">{p:rec}</span></a></div>
''')

page('Antes de empezar', ic='libro', key='antes', body='''<p class="kick">Antes de empezar</p>
<h1>Por qué tus documentos importan tanto</h1>
<p class="lead">En el concurso docente la prueba escrita decide si sigues. Pero después, <b>tus documentos deciden si te admiten y cuántos puntos sumas</b>. Un certificado mal hecho puede dejarte por fuera aunque hayas sacado buen puntaje.</p>
<p>Tus soportes pasan por dos revisiones:</p>
<div class="grid2">
<div class="card"><h3><span class="num">1</span>Verificación de requisitos</h3><p>¿Cumples el título y la experiencia que pide el empleo? Si no, quedas <b>inadmitido</b> y sales del concurso.</p></div>
<div class="card"><h3><span class="num">2</span>Valoración de antecedentes</h3><p>Puntúa tu formación y experiencia adicionales. Pesa <b>30 %</b> del puntaje final en docentes y <b>25 %</b> en directivos.</p></div>
</div>
<p class="tip">Basado en el Anexo técnico de los procesos de selección docentes y directivos docentes 2026 de la CNSC. Las fechas oficiales siempre se confirman en www.cnsc.gov.co.</p>''')

# 3. Ruta del concurso
page('La ruta', ic='ruta', key='ruta', body='''<p class="kick">Capítulo 1</p>
<h1>El camino que recorren tus documentos</h1>
<p class="lead">Tus soportes se cargan antes de la prueba, pero se revisan después. Así va el proceso:</p>
''' + flujo([
 ('Inscripción en SIMO','Cargas título, experiencia y cursos, escoges un solo empleo, pagas y formalizas.'),
 ('Prueba de aptitudes y psicotécnica','El mismo día. Si no llegas a 60 (docentes) o 70 (directivos), sales del concurso.'),
 ('Cargue o actualización de documentos','Solo para quienes aprueban la prueba. La CNSC avisa la fecha con al menos 5 días calendario de antelación.'),
 ('Verificación de requisitos mínimos','Admitido o inadmitido, según el Manual de Funciones (Resolución 3842 de 2022).'),
 ('Valoración de antecedentes','De 0 a 100 puntos, que luego pesan 30 % (docentes) o 25 % (directivos).'),
 ('Entrevista y lista de elegibles','Con todo sumado, se ordena a los aspirantes por mérito.')]) +
SI('Los documentos se revisan meses después de subirlos, cuando ya no puedes corregirlos. Hazlos bien desde el principio.') +
EX('Si no apruebas la prueba escrita, tus documentos ni siquiera se revisan. Pero si la apruebas y tus soportes fallan, pierdes lo que ganaste en la prueba.'))

# 4. Fecha de corte
page('La fecha de corte', ic='eval', key='corte', body='''<p class="kick">Capítulo 1</p>
<h1>La fecha de corte: la regla que más gente pierde</h1>
''' + NO('Anexo técnico 2026 de la CNSC, numeral 3', 'La fecha de corte para tener en cuenta documentos en el proceso de selección es el último día del término de inscripciones. Los títulos, la formación continua y la experiencia que se acrediten […] deben haberse causado a más tardar en esa fecha […]. El cargue y/o actualización documental […] permite aportar o actualizar los soportes de condiciones ya obtenidas a la fecha de corte, sin que habilite la acreditación de títulos, cursos o experiencia causados con posterioridad.') +
SI('Cuenta lo que <b>ya tenías</b> el último día de inscripciones. Después puedes subir el papel que lo demuestra, pero no sumar cosas nuevas.') + '''
<table><tr><th>Situación</th><th>¿Cuenta?</th></tr>
<tr><td>Te graduaste de la especialización antes del cierre, pero el diploma llegó después</td><td><b>Sí.</b> El título se causó antes; subes el soporte en la actualización.</td></tr>
<tr><td>Terminaste un curso de 120 horas una semana después del cierre</td><td><b>No.</b> Se causó después de la fecha de corte.</td></tr>
<tr><td>Sigues trabajando como docente después del cierre</td><td>Solo cuenta el tiempo <b>hasta</b> el último día de inscripciones.</td></tr>
<tr><td>Tu curso de formación continua es de hace 6 años</td><td><b>No.</b> Debe ser de los últimos 5 años, contados desde el cierre.</td></tr></table>
''' + EX('Las fechas de inscripción son distintas para las vacantes con reserva para personas con discapacidad (del 23 de noviembre de 2026 al 15 de enero de 2027, según la Resolución 11673) y para las vacantes sin reserva, que se abren después. Tu fecha de corte es la del cierre de <b>tu</b> modalidad.'))

# 5. SIMO
page('SIMO paso a paso', ic='cargo', key='simo', body='''<p class="kick">Capítulo 2</p>
<h1>SIMO paso a paso</h1>
<p class="lead">SIMO es tu expediente. La CNSC solo mira lo que esté ahí: nada por correo, nada en físico.</p>
<ol>
<li><b>Regístrate una sola vez.</b> Tus datos se validan con la Registraduría. Usa un correo personal, no uno del trabajo: el correo y la cédula no los puedes cambiar tú mismo.</li>
<li><b>Carga tus documentos</b> en formación, experiencia y otros documentos.</li>
<li><b>Revisa la OPEC</b> y verifica en qué empleos cumples los requisitos del Manual de Funciones.</li>
<li><b>Escoge un solo empleo.</b> Inscribirte en más de uno es causal de exclusión, porque todas las pruebas son el mismo día a la misma hora.</li>
<li><b>Confirma los datos</b> y escoge la ciudad donde presentarás la prueba.</li>
<li><b>Paga</b> por PSE o en el banco. El pago <b>no</b> es la inscripción.</li>
<li><b>Formaliza la inscripción.</b> SIMO te da una constancia. Después ya no puedes cambiar de empleo.</li>
</ol>
<h2>Las reglas del archivo</h2>
<div class="grid2">
<div class="card"><h3>Formato</h3><p>PDF, máximo 2 MB por documento, legible, entre 300 y 600 dpi y sin contraseña.</p></div>
<div class="card"><h3>Cambios</h3><p>Puedes agregar, cambiar o quitar documentos hasta el cierre de inscripciones y, si apruebas la prueba, en la actualización documental.</p></div>
</div>
''' + EX('Si pagas y no formalizas, SIMO te inscribe automáticamente en el empleo que pagaste, o en el último que seleccionaste si pagaste varios. Mejor formaliza tú y revisa la constancia.'))

# 6. Certificados de estudio
page('Certificados', ic='ley', key='cert', body='''<p class="kick">Capítulo 3</p>
<h1>Qué debe decir cada certificado</h1>
<h2>Títulos</h2>
<ul>
<li>Diploma, acta de grado o la tarjeta profesional (esta reemplaza a los anteriores).</li>
<li>Títulos del exterior: apostillados o legalizados, traducidos si están en otro idioma y <b>convalidados</b> ante el Ministerio de Educación.</li>
<li>El título debe estar en el Manual de Funciones para tu empleo. La sola afinidad no basta: un título que no aparece no te habilita.</li>
</ul>
<h2>Formación continua</h2>
''' + T('Formación continua', 'Cursos de pedagogía, didáctica o gestión educativa (para orientador y directivos, también los temas propios del cargo), de <b>más de 100 horas o 4 créditos</b>, hechos en los <b>últimos 5 años</b>.') + '''
<p>La certificación debe decir: <b>entidad</b>, <b>nombre</b> y <b>contenido</b> del curso, <b>fechas</b> de inicio y fin, e <b>intensidad</b> en horas o créditos. Si está en días, debe decir cuántas horas por día.</p>
''' + SI('Un diplomado de 80 horas no suma. Un curso de 120 horas de hace 6 años tampoco. Y el nombre del curso no basta: cuentan el contenido, la fecha y la intensidad.'))

# 7. Certificados de experiencia
page('Certificados', ic='lapiz', key='cert2', body='''<p class="kick">Capítulo 3</p>
<h1>Certificados de experiencia</h1>
''' + NO('Anexo técnico 2026, numeral 4.1.2.1, literal c', 'Los certificados de experiencia en entidades públicas o privadas deben indicar de manera expresa y exacta: a) Nombre o razón social de la entidad que la expide. b) Cargos desempeñados. c) Funciones, salvo que la ley las establezca. d) Fecha de ingreso y de retiro (día, mes y año).') + '''
<table class="sm"><tr><th>Caso</th><th>Cómo se acredita</th></tr>
<tr><td>Colegio o entidad</td><td>Firma del jefe de personal o del representante legal (rector, en un colegio privado).</td></tr>
<tr><td>Persona natural</td><td>Firma, nombre completo legible, cédula, dirección y teléfono de quien te contrató.</td></tr>
<tr><td>Contrato de prestación de servicios</td><td>Certificación de ejecución o acta de liquidación, con actividades y fechas exactas.</td></tr>
<tr><td>Hora cátedra universitaria</td><td>Solo el tiempo del semestre que diga la certificación; si no lo dice, horas totales divididas entre 8.</td></tr>
<tr><td>Independiente o empresa liquidada</td><td>Declaración tuya bajo juramento, con fechas, dedicación y funciones.</td></tr>
<tr><td>Trabajos al mismo tiempo</td><td>El tiempo traslapado se cuenta una sola vez.</td></tr></table>
''' + SI('Pide la certificación <b>con día, mes y año</b> de ingreso y retiro, el cargo exacto y las funciones. «Trabajó en esta institución desde 2019» no sirve.') +
EX('Un certificado incompleto <b>no se puede corregir después</b>: simplemente no se evalúa. Y no subas actas de posesión ni documentos que no prueban nada. La experiencia profesional se cuenta desde la terminación de materias solo si subes el certificado que lo diga; si no, desde el grado.'))

# 8. Checklist
page('Lista de chequeo', ic='eval', key='chk', body='''<p class="kick">Para imprimir</p>
<h1>Lista de chequeo antes de cerrar inscripciones</h1>
<h2>Identificación y título</h2>
<ul class="chk">
<li>Cédula ampliada por ambas caras.</li>
<li>Título o acta de grado del requisito mínimo, o la tarjeta profesional.</li>
<li>Si estudiaste en el exterior: apostilla y convalidación del Ministerio de Educación.</li>
<li>Títulos adicionales (licenciatura, especialización, maestría, doctorado), cada uno en su PDF.</li></ul>
<h2>Experiencia</h2>
<ul class="chk">
<li>Una certificación por empleador, con cargo, funciones y fechas exactas (día, mes y año).</li>
<li>Firmada por quien corresponde: jefe de personal, representante legal o contratante.</li>
<li>Contratos: certificación de ejecución o acta de liquidación.</li>
<li>Certificado de terminación de materias, si quieres que la experiencia cuente desde ahí.</li></ul>
<h2>Puntos adicionales</h2>
<ul class="chk">
<li>Resultado de Saber Pro (solo suma si estás en quintil 4 o 5).</li>
<li>Certificado de segunda lengua B2 o superior, vigente a la fecha de corte.</li>
<li>Hasta 5 cursos de más de 100 horas o 4 créditos, de los últimos 5 años, del más reciente al más antiguo.</li></ul>
<h2>Archivo</h2>
<ul class="chk">
<li>Todo en PDF, de 2 MB o menos, legible y sin contraseña.</li>
<li>Correo personal en SIMO y un solo empleo inscrito.</li>
<li>Constancia de inscripción descargada y revisada.</li></ul>''')

# 9. Tabla docente de aula
page('', opener('Capítulo 4','Cuántos puntos da cada cosa','La valoración de antecedentes se califica de 0 a 100 con seis factores. Cada factor tiene un tope y lo que pase del tope no se traslada a otro.',['Docente de aula','Docente orientador','Rector, coordinador y director rural'],'<div class="i4">'+''.join('<div>%s<b>%s</b></div>'%(icon(k,90),t) for k,t in [('ped','Títulos'),('num','Saber Pro y lengua'),('libro','Cursos'),('cargo','Experiencia')])+'</div>','#B5651D'),'op',key='tab')
page('Docente de aula', ic='ped', key='aula', body='''<p class="kick">Capítulo 4 · Docente de aula</p>
<h1>Tabla de antecedentes: docente de aula</h1>
<table class="sm"><tr><th>Factor</th><th>Criterio</th><th style="width:22mm">Tope</th></tr>
<tr><td>1. Título mínimo</td><td>El título con el que cumples el requisito: 5 puntos</td><td>5</td></tr>
<tr><td>2. Educación adicional afín al cargo</td><td>Licenciatura 10 · especialización 14 · maestría 18 · doctorado 25</td><td>25</td></tr>
<tr><td>3. Educación adicional en otras áreas</td><td>Profesional no licenciado 4 · especialización 6 · maestría 8 · doctorado 10</td><td>10</td></tr>
<tr><td>4. Saber Pro y otros</td><td>Quintil 5: 9 · quintil 4: 3 · segunda lengua B2: 6</td><td>15</td></tr>
<tr><td>5. Formación continua</td><td>1 punto por curso válido, máximo 5</td><td>5</td></tr>
<tr><td>6. Experiencia</td><td>Docente relacionada con el cargo: 4 por año (hasta 20) · otros cargos docentes: 3 por año (hasta 15) · proyectos educativos, calidad o gestión: 1 por año (hasta 5)</td><td>40</td></tr>
<tr class="tot"><td colspan="2"><b>Total</b></td><td><b>100</b></td></tr></table>
''' + SI('La experiencia es el factor más pesado (40 puntos), seguida de los posgrados afines (25). Con 5 años de experiencia relacionada ya llegas al tope de ese criterio.') +
EX('El título que usaste como requisito solo suma en el factor 1. Una maestría en educación vale 18 en el factor 2; la misma maestría en otra área vale 8 en el factor 3.'))

# 10. Orientador
page('Docente orientador', ic='mente', key='ori', body='''<p class="kick">Capítulo 4 · Docente orientador</p>
<h1>Tabla de antecedentes: docente orientador</h1>
<table class="sm"><tr><th>Factor</th><th>Criterio</th><th style="width:22mm">Tope</th></tr>
<tr><td>1. Título mínimo</td><td>5 puntos</td><td>5</td></tr>
<tr><td>2. Educación adicional afín</td><td>En ciencias de la educación, psicología, trabajo social o afines: licenciatura o título 10 · especialización 14 · maestría 18 · doctorado 25</td><td>25</td></tr>
<tr><td>3. Otras áreas</td><td>Profesional 4 · especialización 6 · maestría 8 · doctorado 10</td><td>10</td></tr>
<tr><td>4. Saber Pro y otros</td><td>Quintil 5: 9 · quintil 4: 3 · segunda lengua B2: 6</td><td>15</td></tr>
<tr><td>5. Formación continua</td><td>Orientación escolar, pedagogía, psicología educativa o gestión: 1 por curso, máximo 5</td><td>5</td></tr>
<tr><td>6. Experiencia</td><td>Como orientador: 4 por año (hasta 20) · otros cargos docentes: 3 por año (hasta 15) · orientación, psicología escolar o bienestar estudiantil: 1 por año (hasta 5)</td><td>40</td></tr>
<tr class="tot"><td colspan="2"><b>Total</b></td><td><b>100</b></td></tr></table>
''' + SI('Si trabajaste como psicólogo escolar o en bienestar estudiantil, esa experiencia suma en el tercer criterio, siempre que la certificación muestre la relación con las funciones.'))

# 11. Directivos
page('Directivos docentes', ic='cargo', key='tabd', body='''<p class="kick">Capítulo 4 · Directivos docentes</p>
<h1>Tablas de antecedentes: directivos</h1>
<table class="sm"><tr><th>Factor</th><th>Rector</th><th>Coordinador</th><th>Director rural</th></tr>
<tr><td>1. Título mínimo</td><td>5</td><td>5</td><td>5</td></tr>
<tr><td>2. Educación afín (tope)</td><td>20: lic. 8 · esp. 12 · maestría 15 · doct. 20</td><td>25: lic. 10 · esp. 12 · maestría 18 · doct. 25</td><td>25: lic. 6 · esp. 14 · maestría 18 · doct. 25</td></tr>
<tr><td>3. Otras áreas (tope)</td><td>10: 4 · 6 · 8 · 10</td><td>5: 1 · 2 · 4 · 5</td><td>5: 1 · 2 · 4 · 5</td></tr>
<tr><td>4. Saber Pro y lengua (tope)</td><td>5: Q5 3 · Q4 1 · B2 2</td><td>15: Q5 8 · Q4 2 · B2 7</td><td>10: Q5 6 · Q4 3 · B2 4</td></tr>
<tr><td>5. Formación continua</td><td>5</td><td>5</td><td>5</td></tr>
<tr><td>6. Experiencia (tope)</td><td>55: directivo 5/año (25) · docente t. c. 4/año (20) · personal, finanzas o planeación 2/año (10)</td><td>45: directivo 5/año (25) · docente t. c. 3/año (15) · personal, finanzas o planeación 1/año (5)</td><td>50: directivo 5/año (25) · docente t. c. 3/año (15) · personal, finanzas o planeación 2/año (10)</td></tr></table>
''' + SI('Para directivos, los posgrados en gestión, administración o planeación educativa cuentan en el factor 2 (educación afín). La experiencia como docente de tiempo completo también suma.') +
EX('En rector, la experiencia pesa 55 de los 100 puntos. En coordinador, Saber Pro y segunda lengua pueden darte hasta 15.'))

# 12. Reglas finas
page('Las reglas finas', ic='ley', key='reg', body='''<p class="kick">Capítulo 5</p>
<h1>Las reglas finas del puntaje</h1>
<div class="grid2">
<div class="card"><h3>Topes por factor</h3><p>Los puntos de un factor se suman hasta su tope. Lo que sobra no pasa a otro factor ni al total.</p></div>
<div class="card"><h3>Sin doble conteo</h3><p>Un mismo periodo de experiencia cuenta en un solo criterio. Los trabajos simultáneos se cuentan una vez.</p></div>
<div class="card"><h3>El excedente baja un escalón</h3><p>Si tu experiencia relacionada pasa el tope, el tiempo que sobra puede contar en «otros cargos docentes», en el orden de la tabla.</p></div>
<div class="card"><h3>Años con decimales</h3><p>El tiempo se cuenta de forma proporcional. Los años se toman con dos decimales <b>truncados</b> y se multiplican por el valor del criterio.</p></div>
<div class="card"><h3>Saber Pro, nada más</h3><p>El factor 4 solo acepta Saber Pro, sin otros exámenes ni equivalencias. Quintiles 1 a 3 no suman.</p></div>
<div class="card"><h3>Una sola lengua</h3><p>Nivel B2 o superior, de los exámenes de la Resolución 018035 de 2021, vigente a la fecha de corte. Se valora una sola lengua.</p></div>
</div>
''' + NO('Anexo técnico 2026, numeral 5.1.9', 'No se asignará puntaje ni ventaja alguna por el lugar de nacimiento, la residencia, los estudios realizados en una determinada jurisdicción ni por la ubicación territorial del establecimiento educativo en el que se prestó el servicio.') +
SI('La experiencia en otro municipio o departamento vale igual que la de la entidad que convoca.'))

# 13. Ejemplo
page('Un ejemplo calculado', ic='num', key='ej', body='''<p class="kick">Capítulo 5</p>
<h1>Ejemplo: los antecedentes de Marcela</h1>
<p class="lead">Marcela se inscribe como docente de aula de lengua castellana. Así suma sus puntos:</p>
<table class="calc"><tr><th>Lo que acredita</th><th>Factor</th><th>Puntos</th></tr>
<tr><td>Licenciatura en lengua castellana (requisito mínimo)</td><td>1</td><td>5</td></tr>
<tr><td>Especialización en pedagogía de la lectura</td><td>2</td><td>14</td></tr>
<tr><td>Saber Pro en quintil 4</td><td>4</td><td>3</td></tr>
<tr><td>Dos cursos de 120 horas de los últimos 5 años</td><td>5</td><td>2</td></tr>
<tr><td>6 años como docente de lengua: los primeros 5 llenan el tope</td><td>6</td><td>20</td></tr>
<tr><td>El año que sobra pasa a «otros cargos docentes»</td><td>6</td><td>3</td></tr>
<tr class="tot"><td colspan="2">Total de antecedentes</td><td>47 / 100</td></tr></table>
<p>Como la valoración de antecedentes pesa 30 % para docentes, esos 47 puntos le aportan <b>14,1 puntos</b> al puntaje final.</p>
''' + SI('Si Marcela hubiera sumado un tercer curso válido y certificado su B2 de inglés, tendría 7 puntos más (1 + 6): 54 en antecedentes, es decir, 2,1 puntos más en el puntaje final. En listas de elegibles muy reñidas, eso cambia puestos.') +
EX('Antes de cerrar inscripciones revisa qué puntos tienes «a la mano»: un curso que ya terminaste y no has certificado, el resultado de Saber Pro, un certificado de lengua vigente.'))

# 14. Errores
page('Errores frecuentes', ic='lapiz', key='err', body='''<p class="kick">Capítulo 6</p>
<h1>12 errores que te pueden costar el concurso</h1>
<ol class="err">
<li>Inscribirse en más de un empleo: es causal de exclusión.</li>
<li>Creer que pagar es inscribirse: hay que formalizar.</li>
<li>Usar el correo del trabajo: después no lo puedes cambiar tú.</li>
<li>Certificados sin día, mes y año de ingreso y retiro.</li>
<li>Certificados sin cargo o sin funciones.</li>
<li>Subir actas de posesión en lugar de certificaciones laborales.</li>
<li>Cursos de menos de 100 horas, de hace más de 5 años o sin intensidad horaria.</li>
<li>Títulos del exterior sin convalidar.</li>
<li>Escoger un empleo cuyo título no aparece en el Manual de Funciones, «porque es afín».</li>
<li>Archivos de más de 2 MB, borrosos o con contraseña.</li>
<li>Contar con logros que obtendrás después del cierre de inscripciones.</li>
<li>Pensar que se puede corregir un certificado en la reclamación.</li>
</ol>
''' + EX('La mayoría de estos errores se evitan con una revisión de 30 minutos antes del cierre. Usa la lista de chequeo de la página {p:chk}.'))

# 15. Reclamaciones
page('Cómo reclamar', ic='conv', key='rec', body='''<p class="kick">Capítulo 6</p>
<h1>Si no estás de acuerdo con el resultado</h1>
<table><tr><th>Resultado</th><th>Plazo para reclamar</th><th>Dónde</th></tr>
<tr><td>Verificación de requisitos mínimos</td><td>5 días hábiles desde la publicación</td><td>SIMO</td></tr>
<tr><td>Valoración de antecedentes</td><td>5 días hábiles desde el día siguiente a la publicación</td><td>SIMO</td></tr></table>
''' + T('Reclamación', 'Es pedir que se revise cómo se valoró lo que <b>ya subiste</b>. No es una oportunidad para agregar o corregir documentos.') +
SI('Reclama con argumentos: qué documento subiste, qué dice y por qué debía contar. Contra la respuesta a la reclamación no procede ningún recurso.') + '''
<h2>Cómo escribir una buena reclamación</h2>
<ul>
<li>Identifica el documento por su nombre en SIMO.</li>
<li>Cita lo que dice: el cargo, las fechas, las horas.</li>
<li>Muestra la regla del Anexo que lo hace válido y el puntaje que corresponde.</li>
<li>Sé breve y concreto: una reclamación por punto.</li>
</ul>''')

# 16. Cierre
page('', '''<div class="br" style="display:flex;align-items:center;gap:4mm"><div style="width:20mm;height:19mm;background:#fff;border-radius:4mm;display:grid;place-items:center">%s</div><div><b style="font:700 18pt/1 S;display:block">CONCURSOS</b><em style="font:600 9pt M;letter-spacing:.42em;color:#2DD4BF;font-style:normal">DEL ESTADO</em></div></div>
<h1 style="margin-top:16mm;font-size:30pt">Los documentos suman.<br>La prueba decide.</h1>
<p class="lead">Con tus soportes en orden, lo que falta es aprobar la prueba eliminatoria. Ahí te ayudamos.</p>
<div class="cta">Cartilla interactiva por cargo, con casos de aula y simulacro con cronómetro</div>
<table><tr><th>Lo que trae</th><th>Para ti</th></tr>
<tr><td>Los cuatro componentes de la prueba</td><td>Lectura crítica, razonamiento, competencias blandas y lo disciplinar de tu cargo</td></tr>
<tr><td>Preguntas situacionales</td><td>Con explicación de cada respuesta</td></tr>
<tr><td>Casos de comprensión lectora</td><td>Textos con varias preguntas, como en la prueba real</td></tr>
<tr><td>Simulacro gratis</td><td>Mide tu punto de partida antes de comprar</td></tr></table>
<p style="margin-top:6mm">Pago único: preescolar y primaria $50.000 · secundaria y media $55.000 · orientador $60.000 · directivos $65.000.</p>
<p><b>concursosdelestado.com</b> · WhatsApp 316 698 2472</p>
<p class="legal">Este ebook es una guía informativa basada en el Anexo técnico de los procesos de selección docentes y directivos docentes 2026 de la CNSC. No reemplaza las normas ni los avisos oficiales: confirma siempre fechas y reglas en www.cnsc.gov.co. Concursos del Estado no tiene relación con la CNSC.</p>''' % lg(56,52), 'end')
