# Noticia: Procuraduria publico el consolidado de admitidos y no admitidos (30 nov 2026). Uso: python3 mknot_pgn_lista.py <sitio>
import re, json, sys
S = sys.argv[1]
OLD = 'noticia-procuraduria-cronograma-lista-definitiva-30-noviembre'
SLUG = 'noticia-procuraduria-lista-definitiva-admitidos-publicada'
URL = 'https://www.concursosdelestado.com/guias/' + SLUG
OG = 'https://www.concursosdelestado.com/og-' + SLUG + '.png'
TIT = 'Procuraduría 2026: ya salió la lista definitiva de admitidos'
H1 = 'Procuraduría 2026: ya está publicada la lista definitiva de admitidos y no admitidos'
DESC = 'El portal del concurso publicó el 30 de noviembre el consolidado de admitidos y no admitidos. Así lo consultas y esto es lo que sigue.'
ALT = 'Noticia Procuraduría 2026: ya salió la lista definitiva de admitidos, 30 de noviembre'
assert len(TIT) <= 62 and len(DESC) <= 158, (len(TIT), len(DESC))
COPY = '''📢 Procuraduría 2026: ya salió la lista definitiva de admitidos

El 30 de noviembre, el portal Mérito Construyendo Excelencia publicó el consolidado de la lista de admitidos y no admitidos de la verificación de requisitos mínimos.

📌 Lo que debes saber:
✅ Consúltala en el portal oficial del concurso, en «Avisos informativos» > «Ver listado».
✅ Si quedaste admitido, sigues a la prueba escrita.
✅ La fecha y la citación de la prueba aún no se han publicado.

⚠️ Revisa el portal con frecuencia: allí saldrá la citación.'''

h = open(f'{S}/guias/{OLD}.html', encoding='utf-8').read()
old_t = re.search(r'<title>(.*?)</title>', h).group(1)
old_d = re.search(r'<meta name="description" content="([^"]*)"', h).group(1)
old_alt = re.search(r'<meta property="og:image:alt" content="([^"]*)"', h).group(1)
h = h.replace(old_t, TIT).replace(old_d, DESC).replace(old_alt, ALT).replace(OLD, SLUG)
# JSON-LD
m = re.search(r'(<script type="application/ld\+json"[^>]*>)(.*?)(</script>)', h, flags=re.S)
ld = json.loads(m.group(2))
ld['@graph'][0]['itemListElement'][2]['name'] = H1
art = ld['@graph'][1]
art.update({'headline': H1, 'description': DESC, 'datePublished': '2026-12-01T08:30:00-05:00', 'dateModified': '2026-12-01T08:30:00-05:00'})
h = h[:m.start(2)] + json.dumps(ld, ensure_ascii=False) + h[m.end(2):]
# Cuerpo
a = h.find('<span class="chip PRO">Procuraduría</span>'); b = h.find('<style>.ceshare')
assert a > 0 and b > a
BODY = f'''<span class="chip PRO">Procuraduría</span><h1>{H1}</h1><p class="lead">El 30 de noviembre, a las 8:00 p. m., el portal oficial del concurso publicó el consolidado de la lista de admitidos y no admitidos de la etapa de verificación de requisitos mínimos. Es el resultado final de esta etapa.</p><div class="meta"><time datetime="2026-12-01">1 de diciembre de 2026</time><span class="by">Por Redacción · Concursos del Estado</span></div>
<p>El concurso <strong>Mérito Construyendo Excelencia</strong> de la Procuraduría General de la Nación ofrece 2.826 vacantes. Con esta publicación termina la verificación de requisitos mínimos: el 26 de noviembre ya se habían publicado las decisiones de los recursos de apelación, y el 30 de noviembre salió el consolidado con el resultado de todos los aspirantes.</p>
<p>Según el contador del portal oficial, el concurso tiene <strong>295.925 inscritos</strong> y 38.940 preinscritos.</p>
<h2>Cómo consultar tu resultado</h2><ol><li>Entra al <a href="https://meritoconstruyendoexcelencia.com.co/" rel="noopener">portal oficial del concurso</a>.</li><li>Ve a <strong>Avisos informativos</strong> y abre el aviso «Consolidado de la Lista de Admitidos y No Admitidos etapa de Verificación de Requisitos Mínimos».</li><li>Toca <strong>Ver listado</strong> y busca tu inscripción.</li></ol>
<h2>Qué sigue</h2><ul><li><strong>Si quedaste admitido:</strong> sigues en el concurso y lo que viene es la prueba escrita. La fecha y la citación todavía no se han publicado; saldrán en el mismo portal.</li><li><strong>Si no quedaste admitido:</strong> revisa la causal que aparece en el listado. Esta publicación cierra la etapa de reclamaciones y apelaciones.</li></ul>
<p>Según lo divulgado por la Procuraduría, las pruebas están previstas para mayo de 2027. Es una fecha preliminar: confírmala en el portal del concurso.</p>
<h2>Prepárate para la prueba escrita</h2><p>La prueba de conocimientos es eliminatoria: necesitas al menos 65 sobre 100 para seguir. Si quieres organizar tu estudio por cargo, revisa los <a href="/concursos/ejes-tematicos-procuraduria">ejes temáticos de tu empleo</a> o el <a href="/guias/curso-concurso-procuraduria-2026">curso virtual para el concurso Procuraduría 2026</a>.</p>
'''
h = h[:a] + BODY + h[b:]
h = re.sub(r'(<script type="text/plain" id="ce-copy">)(.*?)(</script>)', lambda m: m.group(1) + COPY + m.group(3), h, count=1, flags=re.S)
assert h.count('<h1') == 1 and OLD not in h
open(f'{S}/guias/{SLUG}.html', 'w', encoding='utf-8').write(h)

# Aviso de actualizacion en la noticia vieja
o = open(f'{S}/guias/{OLD}.html', encoding='utf-8').read()
if SLUG not in o:
    o = o.replace('<span class="chip PRO">Procuraduría</span><h1>', f'<p class="srcbox" style="border-color:#F3D896;background:#FEF6E7;color:#6A4B10"><strong>Actualización 1 de diciembre:</strong> la lista definitiva ya se publicó. <a href="/guias/{SLUG}">Mira cómo consultarla y qué sigue</a>.</p><span class="chip PRO">Procuraduría</span><h1>', 1)
    open(f'{S}/guias/{OLD}.html', 'w', encoding='utf-8').write(o)

# Indice de noticias
n = open(f'{S}/guias/noticias-concursos.html', encoding='utf-8').read()
if SLUG not in n:
    hm = re.search(r'<article class="hero" id="dian">(.*?)</article>', n, flags=re.S)
    old_hero = hm.group(0)
    new_hero = (f'<article class="hero" id="procuraduria"><div class="ill PRO" aria-hidden="true"><b>PROCURADURÍA</b></div><span class="chip PRO">Procuraduría · Principal</span>'
                f'<h2><a href="/guias/{SLUG}">{H1}</a></h2><p class="lead">El portal del concurso publicó el consolidado de admitidos y no admitidos de la verificación de requisitos mínimos. Así lo consultas y esto es lo que sigue.</p><time datetime="2026-12-01">1 de diciembre de 2026</time> · <span class="by">Redacción</span></article>')
    inner = hm.group(1).replace('<span class="chip DIAN">DIAN 2676 · Principal</span>', '<span class="chip DIAN">DIAN 2676</span>')
    inner = re.sub(r'<h2>(.*?)</h2>', r'<h3>\1</h3>', inner, count=1, flags=re.S).replace('<p class="lead">', '<p>')
    inner = re.sub(r' · <span class="by">Redacción</span>', '', inner)
    card = '<article class="card" id="dian">' + inner + '</article>'
    n = n.replace(old_hero, new_hero, 1)
    n = n.replace('<section class="sec"><h2 class="t">Últimas noticias</h2><div class="grid">', '<section class="sec"><h2 class="t">Últimas noticias</h2><div class="grid">' + card, 1)
    n = n.replace('<article class="card" id="procuraduria">', '<article class="card">', 1)
    n = n.replace('<aside class="aside"><h2>Para no perderte</h2><ol>', f'<aside class="aside"><h2>Para no perderte</h2><ol><li><a href="/guias/{SLUG}">Procuraduría: ya salió la lista definitiva</a></li>', 1)
    n = re.sub(r'Actualizado el \d+ de [a-z]+ de 2026', 'Actualizado el 1 de diciembre de 2026', n, count=1)
    assert n.count('id="procuraduria"') == 1 and n.count('id="dian"') == 1
    open(f'{S}/guias/noticias-concursos.html', 'w', encoding='utf-8').write(n)

# Sitemap
sm = open(f'{S}/sitemap.xml', encoding='utf-8').read()
if URL not in sm:
    blk = re.search(r'<url><loc>https://www.concursosdelestado.com/guias/' + OLD + r'</loc>.*?</url>', sm, flags=re.S).group(0)
    new = re.sub(r'<loc>[^<]*</loc>', '<loc>' + URL + '</loc>', blk)
    new = re.sub(r'<lastmod>[^<]*</lastmod>', '<lastmod>2026-12-01</lastmod>', new)
    sm = sm.replace(blk, blk + new)
    sm = re.sub(r'(<loc>https://www.concursosdelestado.com/guias/noticias-concursos</loc>\s*<lastmod>)[^<]*', r'\g<1>2026-12-01', sm)
    open(f'{S}/sitemap.xml', 'w', encoding='utf-8').write(sm)
print('ok')
