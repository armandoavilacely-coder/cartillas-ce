# Noticia 31 dic 2026: presidente de la CNSC para 2027. Uso: python3 mknot_cnsc_2026_12_31.py <sitio>
import re, json, sys
S = sys.argv[1]
TPL = 'noticia-procuraduria-prueba-escrita-17-abril-2027'
F = '2026-12-31T11:30:00-05:00'
N = [
 dict(slug='noticia-cnsc-presidente-2027-edwin-ruiz-moreno', chip='CNSC',
  tit='CNSC: Edwin Arturo Ruiz Moreno será presidente en 2027',
  h1='Edwin Arturo Ruiz Moreno será el presidente de la CNSC en 2027',
  desc='La Sala Plena de Comisionados lo eligió para la vigencia 2027. Qué significa si estás en un concurso de la CNSC.',
  card='La Sala Plena lo eligió para la vigencia 2027. El anuncio no trae cambios de fechas en los concursos.',
  lead='La Sala Plena de Comisionados eligió a Edwin Arturo Ruiz Moreno como presidente de la Comisión Nacional del Servicio Civil para 2027, según informó la entidad el 30 de diciembre.',
  body='''<h2>Quién es</h2><ul><li>Es comisionado desde el 11 de diciembre de 2024 y su periodo va hasta el 6 de diciembre de 2028.</li><li>Es sociólogo de la Universidad Nacional y administrador público de la ESAP.</li><li>Trabajó antes en la CNSC, donde fue gerente de procesos de selección.</li><li>Su despacho tiene a cargo el proceso Territorial y UApA.</li></ul>
<h2>Qué cambia para ti</h2><p>El anuncio no modifica las fechas de ningún concurso. Territorial y UApA publica los <a href="/guias/noticia-territorial-uapa-resultados-requisitos-20-enero-2027">resultados preliminares de requisitos mínimos el 20 de enero</a>.</p>
<p>Las inscripciones de las CAR siguen sin fecha nueva. Cualquier cambio sale en la web de la CNSC y en SIMO.</p>
<p class="srcbox"><strong>Fuentes:</strong> <a href="https://www.cnsc.gov.co/" rel="noopener">CNSC, noticia del 30 de diciembre de 2026</a> y <a href="https://www.cnsc.gov.co/edwin-arturo-ruiz-moreno" rel="noopener">perfil del comisionado</a>.</p>''',
  copy='''🏛️ La CNSC ya tiene presidente para 2027

La Sala Plena eligió a Edwin Arturo Ruiz Moreno.

📌 El anuncio no cambia las fechas de los concursos.

Compártelo con quien se esté preparando.''', alt='Noticia: Edwin Arturo Ruiz Moreno será presidente de la CNSC en 2027'),
]
for d in N:
    d['tit'] = d['tit'][:62]; assert len(d['desc']) <= 158, len(d['desc'])
    h = open(f'{S}/guias/{TPL}.html', encoding='utf-8').read()
    URL = 'https://www.concursosdelestado.com/guias/' + d['slug']
    old_t = re.search(r'<title>(.*?)</title>', h).group(1)
    old_d = re.search(r'<meta name="description" content="([^"]*)"', h).group(1)
    old_alt = re.search(r'<meta property="og:image:alt" content="([^"]*)"', h).group(1)
    h = h.replace(old_t, d['tit']).replace(old_d, d['desc']).replace(old_alt, d['alt']).replace(TPL, d['slug'])
    m = re.search(r'(<script type="application/ld\+json"[^>]*>)(.*?)(</script>)', h, flags=re.S)
    ld = json.loads(m.group(2))
    ld['@graph'][0]['itemListElement'][2]['name'] = d['h1']
    ld['@graph'][1].update({'headline': d['h1'], 'description': d['desc'], 'datePublished': F, 'dateModified': F})
    h = h[:m.start(2)] + json.dumps(ld, ensure_ascii=False) + h[m.end(2):]
    a = h.find('<span class="chip PRO">Procuraduría</span>'); b = h.find('<style>.ceshare'); assert 0 < a < b
    body = (f'<style>.chip.GEN{{background:#B45309}}</style><span class="chip GEN">{d["chip"]}</span><h1>{d["h1"]}</h1><p class="lead">{d["lead"]}</p>'
            '<div class="meta"><time datetime="2026-12-31">31 de diciembre de 2026</time><span class="by">Por Redacción · Concursos del Estado</span></div>' + d['body'])
    h = h[:a] + body + h[b:]
    h = re.sub(r'(<script type="text/plain" id="ce-copy">)(.*?)(</script>)', lambda m: m.group(1) + d['copy'] + m.group(3), h, count=1, flags=re.S)
    assert h.count('<h1') == 1 and TPL not in h
    open(f'{S}/guias/{d["slug"]}.html', 'w', encoding='utf-8').write(h)
    n = open(f'{S}/guias/noticias-concursos.html', encoding='utf-8').read()
    card = (f'<article class="card"><span class="chip GEN">{d["chip"]}</span><h3><a href="/guias/{d["slug"]}">{d["h1"]}</a></h3>'
            f'<p>{d["card"]}</p><time datetime="2026-12-31">31 de diciembre de 2026</time></article>')
    k = '<section class="sec"><h2 class="t">Últimas noticias</h2><div class="grid">'; assert n.count(k) == 1
    n = n.replace(k, k + card, 1)
    n = re.sub(r'Actualizado el \d+ de [a-z]+ de 2026', 'Actualizado el 31 de diciembre de 2026', n, count=1)
    open(f'{S}/guias/noticias-concursos.html', 'w', encoding='utf-8').write(n)
    sm = open(f'{S}/sitemap.xml', encoding='utf-8').read()
    blk = re.search(r'<url><loc>https://www.concursosdelestado.com/guias/' + TPL + r'</loc>.*?</url>', sm, flags=re.S).group(0)
    new = re.sub(r'<lastmod>[^<]*</lastmod>', '<lastmod>2026-12-31</lastmod>', re.sub(r'<loc>[^<]*</loc>', '<loc>' + URL + '</loc>', blk))
    sm = sm.replace(blk, blk + new)
    sm = re.sub(r'(<loc>https://www.concursosdelestado.com/guias/noticias-concursos</loc>\s*<lastmod>)[^<]*', r'\g<1>2026-12-31', sm)
    open(f'{S}/sitemap.xml', 'w', encoding='utf-8').write(sm)
    print(d['slug'], 'ok')
