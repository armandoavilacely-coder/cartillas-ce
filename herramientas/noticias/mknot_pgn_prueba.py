# Noticia: el procurador anuncia la prueba escrita del concurso PGN para el 17 de abril de 2027 (3 dic 2026). Uso: python3 mknot_pgn_prueba.py <sitio>
import re, json, sys
S = sys.argv[1]
OLD = 'noticia-procuraduria-lista-definitiva-admitidos-publicada'
SLUG = 'noticia-procuraduria-prueba-escrita-17-abril-2027'
URL = 'https://www.concursosdelestado.com/guias/' + SLUG
TIT = 'Procuraduría 2026: la prueba escrita sería el 17 de abril'
H1 = 'Procuraduría 2026: el procurador anuncia la prueba escrita para el 17 de abril de 2027'
DESC = 'El procurador Gregorio Eljach anunció que la prueba escrita del concurso sería el sábado 17 de abril de 2027. Falta la citación oficial. Lo que debes saber.'
ALT = 'Noticia Procuraduría 2026: la prueba escrita sería el 17 de abril de 2027'
assert len(TIT) <= 62 and len(DESC) <= 158, (len(TIT), len(DESC))
COPY = '''📢 Procuraduría 2026: la prueba escrita sería el 17 de abril de 2027

El procurador general, Gregorio Eljach Pacheco, anunció en un evento público de la entidad que la prueba escrita del concurso Mérito Construyendo Excelencia sería el sábado 17 de abril de 2027.

📌 Lo que debes saber:
✅ Quedan unas 19 semanas para prepararte.
✅ La citación oficial (lugar y hora) aún no se ha publicado en el portal del concurso.
✅ La prueba de conocimientos es eliminatoria: necesitas 65 sobre 100.

⚠️ Revisa el portal oficial con frecuencia: allí saldrá la citación.'''
h = open(f'{S}/guias/{OLD}.html', encoding='utf-8').read()
old_t = re.search(r'<title>(.*?)</title>', h).group(1)
old_d = re.search(r'<meta name="description" content="([^"]*)"', h).group(1)
old_alt = re.search(r'<meta property="og:image:alt" content="([^"]*)"', h).group(1)
h = h.replace(old_t, TIT).replace(old_d, DESC).replace(old_alt, ALT).replace(OLD, SLUG)
m = re.search(r'(<script type="application/ld\+json"[^>]*>)(.*?)(</script>)', h, flags=re.S)
ld = json.loads(m.group(2))
ld['@graph'][0]['itemListElement'][2]['name'] = H1
ld['@graph'][1].update({'headline': H1, 'description': DESC, 'datePublished': '2026-12-03T18:00:00-05:00', 'dateModified': '2026-12-03T18:00:00-05:00'})
h = h[:m.start(2)] + json.dumps(ld, ensure_ascii=False) + h[m.end(2):]
# quitar aviso de actualizacion heredado si existiera
h = re.sub(r'<p class="srcbox"[^>]*><strong>Actualización[^<]*</strong>.*?</p>', '', h, count=1, flags=re.S)
a = h.find('<span class="chip PRO">Procuraduría</span>'); b = h.find('<style>.ceshare')
assert a > 0 and b > a
BODY = f'''<span class="chip PRO">Procuraduría</span><h1>{H1}</h1><p class="lead">El procurador general de la nación, Gregorio Eljach Pacheco, anunció en un evento público de la entidad que la prueba escrita del concurso de méritos se aplicaría el sábado 17 de abril de 2027. La citación oficial todavía no se ha publicado.</p><div class="meta"><time datetime="2026-12-03">3 de diciembre de 2026</time><span class="by">Por Redacción · Concursos del Estado</span></div>
<p>El concurso <strong>Mérito Construyendo Excelencia</strong> ofrece 2.826 vacantes de carrera administrativa en la Procuraduría General de la Nación. El 30 de noviembre se publicó el consolidado de admitidos y no admitidos, y lo que sigue para quienes quedaron admitidos es la prueba escrita.</p>
<h2>Qué se sabe y qué falta</h2><ul><li><strong>Fecha anunciada:</strong> sábado 17 de abril de 2027, según lo dicho por el procurador. Desde hoy quedan unas 19 semanas.</li><li><strong>Lo que falta:</strong> el aviso oficial y la citación con el lugar, la hora y las condiciones de la prueba. Saldrán en el <a href="https://meritoconstruyendoexcelencia.com.co/" rel="noopener">portal oficial del concurso</a>, que hasta hoy tiene como último aviso el consolidado del 30 de noviembre.</li><li><strong>Para tener en cuenta:</strong> la Resolución 298 del 28 de octubre de 2026 autorizó la continuidad del concurso en la fase de conformación de la lista de admitidos. La fecha de la prueba quedará en firme cuando la entidad la publique oficialmente.</li></ul>
<h2>Cómo es la prueba escrita</h2><ul><li><strong>Prueba de conocimientos:</strong> es eliminatoria. Necesitas al menos 65 sobre 100 y pesa el 70 % del puntaje final.</li><li><strong>Competencias comportamentales:</strong> es clasificatoria y pesa el 20 %.</li><li><strong>Análisis de antecedentes:</strong> pesa el 10 %.</li></ul><p>Para entrar a la lista de elegibles se necesita un puntaje final igual o superior al 70 %.</p>
<h2>Cómo aprovechar estas semanas</h2><ol><li>Revisa los <a href="/concursos/ejes-tematicos-procuraduria">ejes temáticos de tu empleo</a>: la prueba evalúa los conocimientos específicos y comunes de tu convocatoria.</li><li>Haz el <a href="/acceso/?registro=1&c=pgn">simulacro gratis de 30 preguntas</a> para medir cómo vas.</li><li>Organiza tu estudio por semanas con el <a href="/guias/curso-concurso-procuraduria-2026">curso virtual para el concurso Procuraduría 2026</a>.</li></ol>
'''
h = h[:a] + BODY + h[b:]
h = re.sub(r'(<script type="text/plain" id="ce-copy">)(.*?)(</script>)', lambda m: m.group(1) + COPY + m.group(3), h, count=1, flags=re.S)
assert h.count('<h1') == 1 and OLD not in h and '10 preguntas' not in h and 'diez preguntas' not in h
open(f'{S}/guias/{SLUG}.html', 'w', encoding='utf-8').write(h)
# Aviso en la noticia anterior y en la guia
o = open(f'{S}/guias/{OLD}.html', encoding='utf-8').read()
if SLUG not in o:
    o = o.replace('<span class="chip PRO">Procuraduría</span><h1>', f'<p class="srcbox" style="border-color:#F3D896;background:#FEF6E7;color:#6A4B10"><strong>Actualización 3 de diciembre:</strong> el procurador anunció que la prueba escrita sería el 17 de abril de 2027. <a href="/guias/{SLUG}">Mira lo que se sabe</a>.</p><span class="chip PRO">Procuraduría</span><h1>', 1)
    o = o.replace('<p>Según lo divulgado por la Procuraduría, las pruebas están previstas para mayo de 2027. Es una fecha preliminar: confírmala en el portal del concurso.</p>', f'<p>Actualización: el procurador anunció que la prueba escrita sería el 17 de abril de 2027 (<a href="/guias/{SLUG}">ver noticia</a>). Confirma la citación en el portal del concurso.</p>')
    open(f'{S}/guias/{OLD}.html', 'w', encoding='utf-8').write(o)
g = open(f'{S}/concursos/guia-procuraduria-2026.html', encoding='utf-8').read()
g2 = g.replace('las pruebas están previstas para mayo de 2027; confirma las fechas en la fuente oficial', f'el procurador anunció que la prueba escrita sería el 17 de abril de 2027 (<a href="/guias/{SLUG}">ver noticia</a>); confirma la citación en la fuente oficial')
if g2 != g: open(f'{S}/concursos/guia-procuraduria-2026.html', 'w', encoding='utf-8').write(g2)
print('guia actualizada:', g2 != g)
# Indice de noticias
n = open(f'{S}/guias/noticias-concursos.html', encoding='utf-8').read()
if SLUG not in n:
    hm = re.search(r'<article class="hero" id="procuraduria">(.*?)</article>', n, flags=re.S)
    old_hero = hm.group(0)
    new_hero = (f'<article class="hero" id="procuraduria"><div class="ill PRO" aria-hidden="true"><b>PROCURADURÍA</b></div><span class="chip PRO">Procuraduría · Principal</span>'
                f'<h2><a href="/guias/{SLUG}">{H1}</a></h2><p class="lead">El procurador Gregorio Eljach anunció la fecha de la prueba escrita del concurso de méritos. La citación oficial aún no se publica.</p><time datetime="2026-12-03">3 de diciembre de 2026</time> · <span class="by">Redacción</span></article>')
    inner = hm.group(1).replace('<span class="chip PRO">Procuraduría · Principal</span>', '<span class="chip PRO">Procuraduría</span>')
    inner = re.sub(r'<h2>(.*?)</h2>', r'<h3>\1</h3>', inner, count=1, flags=re.S).replace('<p class="lead">', '<p>')
    inner = re.sub(r' · <span class="by">Redacción</span>', '', inner)
    inner = re.sub(r'<div class="ill PRO" aria-hidden="true">.*?</div>', '', inner, count=1, flags=re.S)
    card = '<article class="card">' + inner + '</article>'
    n = n.replace(old_hero, new_hero, 1)
    n = n.replace('<section class="sec"><h2 class="t">Últimas noticias</h2><div class="grid">', '<section class="sec"><h2 class="t">Últimas noticias</h2><div class="grid">' + card, 1)
    n = n.replace('<aside class="aside"><h2>Para no perderte</h2><ol>', f'<aside class="aside"><h2>Para no perderte</h2><ol><li><a href="/guias/{SLUG}">Procuraduría: la prueba sería el 17 de abril</a></li>', 1)
    n = re.sub(r'Actualizado el \d+ de [a-z]+ de 2026', 'Actualizado el 3 de diciembre de 2026', n, count=1)
    assert n.count('id="procuraduria"') == 1
    open(f'{S}/guias/noticias-concursos.html', 'w', encoding='utf-8').write(n)
# Sitemap
sm = open(f'{S}/sitemap.xml', encoding='utf-8').read()
if URL not in sm:
    blk = re.search(r'<url><loc>https://www.concursosdelestado.com/guias/' + OLD + r'</loc>.*?</url>', sm, flags=re.S).group(0)
    new = re.sub(r'<loc>[^<]*</loc>', '<loc>' + URL + '</loc>', blk)
    new = re.sub(r'<lastmod>[^<]*</lastmod>', '<lastmod>2026-12-03</lastmod>', new)
    sm = sm.replace(blk, re.sub(r'<lastmod>[^<]*</lastmod>', '<lastmod>2026-12-03</lastmod>', blk) + new)
    for p in ['guias/noticias-concursos', 'concursos/guia-procuraduria-2026']:
        sm = re.sub(r'(<loc>https://www.concursosdelestado.com/' + p + r'</loc>\s*<lastmod>)[^<]*', r'\g<1>2026-12-03', sm)
    open(f'{S}/sitemap.xml', 'w', encoding='utf-8').write(sm)
print('ok')
