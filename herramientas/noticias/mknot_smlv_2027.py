# Noticia: salario mínimo 2027 (acuerdo del 15 dic 2026) y su efecto en los derechos de participación de la CNSC. Uso: python3 mknot_smlv_2027.py <sitio>
import re, json, sys
S = sys.argv[1]
TPL = 'noticia-procuraduria-prueba-escrita-17-abril-2027'
SLUG = 'noticia-salario-minimo-2027-derechos-participacion-concursos'
URL = 'https://www.concursosdelestado.com/guias/' + SLUG
TIT = 'Salario mínimo 2027: $1.927.746. Así cambia tu inscripción'
H1 = 'Salario mínimo 2027 quedó en $1.927.746: así cambia lo que pagas para inscribirte a un concurso'
DESC = 'Gobierno, empresarios y sindicatos acordaron un alza del 10,1 % para 2027. Como la CNSC cobra la inscripción en salarios mínimos diarios, también sube.'
ALT = 'Noticia: salario mínimo 2027 en $1.927.746 y derechos de participación en concursos'
assert len(TIT) <= 62 and len(DESC) <= 158, (len(TIT), len(DESC))
COPY = '''📢 Salario mínimo 2027: $1.927.746

Este 15 de diciembre, el Gobierno, los empresarios y los sindicatos acordaron un aumento del 10,1 % para 2027. Con auxilio de transporte ($294.254), quedan $2.222.000 al mes.

¿Y eso qué tiene que ver con tu concurso? 👇
La CNSC cobra la inscripción en salarios mínimos diarios, así que en 2027 inscribirte cuesta más:

✅ Técnico y asistencial: de $58.400 a cerca de $64.300
✅ Profesional y demás niveles: de cerca de $87.550 a cerca de $96.400

Los valores de 2027 son un cálculo nuestro: la CNSC los fija con una resolución en enero.

📌 Si vas a inscribirte en un concurso que abre en 2027, como el docente, tenlo en cuenta.'''
h = open(f'{S}/guias/{TPL}.html', encoding='utf-8').read()
old_t = re.search(r'<title>(.*?)</title>', h).group(1)
old_d = re.search(r'<meta name="description" content="([^"]*)"', h).group(1)
old_alt = re.search(r'<meta property="og:image:alt" content="([^"]*)"', h).group(1)
h = h.replace(old_t, TIT).replace(old_d, DESC).replace(old_alt, ALT).replace(TPL, SLUG)
m = re.search(r'(<script type="application/ld\+json"[^>]*>)(.*?)(</script>)', h, flags=re.S)
ld = json.loads(m.group(2))
ld['@graph'][0]['itemListElement'][2]['name'] = H1
ld['@graph'][1].update({'headline': H1, 'description': DESC, 'datePublished': '2026-12-15T18:30:00-05:00', 'dateModified': '2026-12-15T18:30:00-05:00'})
h = h[:m.start(2)] + json.dumps(ld, ensure_ascii=False) + h[m.end(2):]
a = h.find('<span class="chip PRO">Procuraduría</span>'); b = h.find('<style>.ceshare')
assert a > 0 and b > a
BODY = f'''<style>.chip.GEN{{background:#B45309}}table.tv{{width:100%;border-collapse:collapse;margin:14px 0 6px;font-size:.98rem}}table.tv th,table.tv td{{border:1px solid #DCE3EE;padding:10px 12px;text-align:left}}table.tv th{{background:#F2F5FA}}</style><span class="chip GEN">Todos los concursos</span><h1>{H1}</h1><p class="lead">Este martes 15 de diciembre, el Gobierno, los gremios empresariales y las centrales obreras acordaron subir el salario mínimo un 10,1 % para 2027. Además de tu sueldo, ese valor mueve lo que pagas para inscribirte a un concurso de la CNSC.</p><div class="meta"><time datetime="2026-12-15">15 de diciembre de 2026</time><span class="by">Por Redacción · Concursos del Estado</span></div>
<h2>Así quedan el salario mínimo y el auxilio de transporte</h2>
<table class="tv"><tr><th></th><th>2026</th><th>2027</th></tr><tr><td>Salario mínimo mensual</td><td>$1.750.905</td><td><strong>$1.927.746</strong></td></tr><tr><td>Auxilio de transporte</td><td>$249.095</td><td><strong>$294.254</strong></td></tr><tr><td>Total con auxilio</td><td>$2.000.000</td><td><strong>$2.222.000</strong></td></tr></table>
<p>El salario sube 10,1 % y el auxilio de transporte 18,13 %. El acuerdo lo anunció la ministra del Trabajo, Natalia López Fuentes, dentro del primer plazo de la Comisión Permanente de Concertación, y es el primero por consenso desde 2022. Los nuevos valores rigen desde el 1 de enero de 2027.</p>
<h2>Por qué importa si estás en un concurso</h2>
<p>El artículo 9 de la Ley 1033 de 2006 dice que la CNSC cobra los derechos de participación en salarios mínimos diarios: <strong>un día</strong> para los empleos de nivel técnico y asistencial, y <strong>un día y medio</strong> para los demás niveles. El valor se redondea a la cincuentena siguiente (Decreto 3373 de 2007). Por eso, cuando sube el mínimo, sube la inscripción.</p>
<table class="tv"><tr><th>Nivel del empleo</th><th>2026</th><th>2027 (cálculo)</th></tr><tr><td>Técnico y asistencial</td><td>$58.400</td><td><strong>cerca de $64.300</strong></td></tr><tr><td>Profesional, asesor y demás niveles</td><td>cerca de $87.550</td><td><strong>cerca de $96.400</strong></td></tr></table>
<p>El valor de 2026 para técnico y asistencial lo fijó la CNSC en la Resolución 562 del 19 de enero de 2026. Los valores de 2027 son un cálculo de Concursos del Estado con el nuevo salario mínimo: <strong>el valor oficial lo fija la CNSC con una resolución</strong>, normalmente en enero.</p>
<h2>Qué tener en cuenta</h2><ul><li><strong>Si te inscribes en 2027</strong>, pagarás con la tarifa de 2027. Es el caso de los concursos que abran inscripciones el próximo año, como la inscripción general del concurso docente, prevista para enero y febrero.</li><li><strong>Si ya pagaste</strong> tus derechos de participación, el aumento no te afecta.</li><li><strong>Revisa siempre el valor en SIMO</strong> antes de pagar: es el que manda.</li></ul>
<h2>Aprovecha mientras tanto</h2><p>Mientras abren las inscripciones, puedes medir cómo vas con el <a href="/acceso/?registro=1">simulacro gratis de 30 preguntas</a> de tu concurso.</p>
<p class="srcbox"><strong>Fuentes:</strong> <a href="https://www.infobae.com/colombia/2026/12/15/hubo-acuerdo-para-el-salario-minimo-de-2027-el-monto-definitivo-sera-de-mas-de-2000000/" rel="noopener">Infobae (15 dic 2026)</a>; <a href="https://www.publimetro.co/noticias/2026/12/15/ultima-hora-reportan-aumento-del-101-en-el-salario-minimo-de-colombia-para-2027/" rel="noopener">Publimetro (15 dic 2026)</a>; <a href="https://www.infobae.com/colombia/2026/01/27/incremento-del-salario-minimo-impacto-en-los-valores-de-inscripcion-a-empleos-estatales-la-cnsc-anuncio-precios-de-2026/" rel="noopener">Infobae: derechos de participación 2026</a>; <a href="https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=26473" rel="noopener">Decreto 3373 de 2007 (Función Pública)</a>.</p>
'''
h = h[:a] + BODY + h[b:]
h = re.sub(r'(<script type="text/plain" id="ce-copy">)(.*?)(</script>)', lambda m: m.group(1) + COPY + m.group(3), h, count=1, flags=re.S)
assert h.count('<h1') == 1 and TPL not in h
open(f'{S}/guias/{SLUG}.html', 'w', encoding='utf-8').write(h)

n = open(f'{S}/guias/noticias-concursos.html', encoding='utf-8').read()
if SLUG not in n:
    card = (f'<article class="card"><span class="chip GEN">Todos los concursos</span><h3><a href="/guias/{SLUG}">{H1}</a></h3>'
            f'<p>El mínimo sube 10,1 % en 2027. Como la CNSC cobra la inscripción en salarios mínimos diarios, inscribirte también costará más.</p><time datetime="2026-12-15">15 de diciembre de 2026</time></article>')
    k = '<section class="sec"><h2 class="t">Últimas noticias</h2><div class="grid">'
    assert n.count(k) == 1
    n = n.replace(k, k + card, 1)
    n = n.replace('<aside class="aside"><h2>Para no perderte</h2><ol>', f'<aside class="aside"><h2>Para no perderte</h2><ol><li><a href="/guias/{SLUG}">Salario mínimo 2027: así cambia tu inscripción</a></li>', 1)
    n = re.sub(r'Actualizado el \d+ de [a-z]+ de 2026', 'Actualizado el 15 de diciembre de 2026', n, count=1)
    if '.chip.GEN' not in n: n = n.replace('</head>', '<style>.chip.GEN{background:#B45309}</style></head>', 1)
    open(f'{S}/guias/noticias-concursos.html', 'w', encoding='utf-8').write(n)

sm = open(f'{S}/sitemap.xml', encoding='utf-8').read()
if URL not in sm:
    blk = re.search(r'<url><loc>https://www.concursosdelestado.com/guias/' + TPL + r'</loc>.*?</url>', sm, flags=re.S).group(0)
    new = re.sub(r'<loc>[^<]*</loc>', '<loc>' + URL + '</loc>', blk)
    new = re.sub(r'<lastmod>[^<]*</lastmod>', '<lastmod>2026-12-15</lastmod>', new)
    sm = sm.replace(blk, blk + new)
    sm = re.sub(r'(<loc>https://www.concursosdelestado.com/guias/noticias-concursos</loc>\s*<lastmod>)[^<]*', r'\g<1>2026-12-15', sm)
    open(f'{S}/sitemap.xml', 'w', encoding='utf-8').write(sm)
print('ok')
