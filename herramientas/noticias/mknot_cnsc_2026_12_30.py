# Noticias 30 dic 2026: Territorial y UApA (VRM, 20 ene) y DIAN 2676 (respuestas sin fecha, aviso 29 dic). Uso: python3 mknot_cnsc_2026_12_30.py <sitio>
import re, json, sys
S = sys.argv[1]
TPL = 'noticia-procuraduria-prueba-escrita-17-abril-2027'
F = '2026-12-30T09:55:00-05:00'
N = [
 dict(slug='noticia-territorial-uapa-resultados-requisitos-20-enero-2027', chip='Territorial y UApA',
  tit='Territorial y UApA: admitidos se conocen el 20 de enero', 
  h1='Territorial y UApA: el 20 de enero de 2027 salen los resultados de requisitos mínimos',
  desc='La CNSC terminó la verificación de requisitos mínimos. Los resultados preliminares salen en SIMO el 20 de enero y se reclama el 21 y 22.',
  card='La verificación de requisitos mínimos ya terminó. Resultados preliminares el 20 de enero y reclamaciones el 21 y 22.',
  lead='La CNSC avisó el 28 de diciembre que terminó la verificación de requisitos mínimos de los procesos 2699 a 2727, Entidades del Orden Territorial y UApA.',
  body='''<h2>Las fechas</h2><ul><li><strong>Miércoles 20 de enero de 2027:</strong> publicación de resultados preliminares.</li><li><strong>Jueves 21 y viernes 22 de enero:</strong> reclamaciones, hasta las 11:59 p. m. del viernes.</li></ul>
<h2>Cómo consultar y reclamar</h2><p>Entra a SIMO con tu usuario y contraseña. Las reclamaciones solo se radican en SIMO y se resuelven con los documentos que tenías registrados al cierre de inscripciones.</p>
<h2>Haz esto antes del 20</h2><ul><li>Verifica que puedes entrar a SIMO.</li><li>Si olvidaste la contraseña, recupérala ya.</li><li>Revisa que tu correo registrado esté actualizado.</li></ul>
<p>La citación a las pruebas escritas todavía no tiene fecha. La CNSC la anunciará en su web y en SIMO.</p>
<p class="srcbox"><strong>Fuente:</strong> <a href="https://www.cnsc.gov.co/node/72000" rel="noopener">CNSC, aviso informativo del 28 de diciembre de 2026</a>.</p>''',
  copy='''📅 Territorial y UApA: ya hay fecha

El 20 de enero de 2027 salen en SIMO los resultados preliminares de la verificación de requisitos mínimos.

📝 Reclamaciones: 21 y 22 de enero, solo por SIMO.

✅ Desde ya, comprueba que puedes entrar a tu cuenta.

Compártelo con quien se haya inscrito.''', alt='Noticia: Territorial y UApA, resultados de requisitos mínimos el 20 de enero de 2027'),
 dict(slug='noticia-dian-2676-respuestas-reclamaciones-sin-fecha', chip='DIAN 2676',
  tit='DIAN 2676: resultados definitivos no salen el 30 de diciembre',
  h1='DIAN 2676: la CNSC sigue revisando las reclamaciones y avisará la fecha con 5 días hábiles',
  desc='La CNSC y Areandina siguen revisando las respuestas. La fecha de resultados definitivos se avisará con al menos 5 días hábiles.',
  card='Las respuestas a las reclamaciones siguen en revisión. La fecha se avisará con al menos 5 días hábiles.',
  lead='La CNSC informó el 29 de diciembre que, junto con el operador Areandina, sigue revisando las respuestas a las reclamaciones de las pruebas escritas.',
  body='''<h2>Qué significa</h2><ul><li>Todavía no hay fecha para consultar las respuestas ni los resultados definitivos.</li><li>La fecha se anunciará con al menos <strong>5 días hábiles</strong> de antelación.</li><li>Por eso no salen este 30 de diciembre, como algunos esperaban.</li></ul>
<h2>Qué hacer mientras tanto</h2><p>Revisa los avisos de la CNSC y la sección de alertas de SIMO. Desconfía de fechas que no vengan de esos canales.</p>
<p class="srcbox"><strong>Fuente:</strong> CNSC, aviso informativo del 29 de diciembre de 2026, Proceso de Selección DIAN 2676.</p>''',
  copy='''⏳ DIAN 2676: aún no hay resultados definitivos

La CNSC avisó que siguen revisando las respuestas a las reclamaciones de las pruebas escritas.

📌 La fecha se anunciará con al menos 5 días hábiles de antelación.

Compártelo con quien esté esperando.''', alt='Noticia: DIAN 2676, respuestas a reclamaciones aún en revisión'),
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
            '<div class="meta"><time datetime="2026-12-30">30 de diciembre de 2026</time><span class="by">Por Redacción · Concursos del Estado</span></div>' + d['body'])
    h = h[:a] + body + h[b:]
    h = re.sub(r'(<script type="text/plain" id="ce-copy">)(.*?)(</script>)', lambda m: m.group(1) + d['copy'] + m.group(3), h, count=1, flags=re.S)
    assert h.count('<h1') == 1 and TPL not in h
    open(f'{S}/guias/{d["slug"]}.html', 'w', encoding='utf-8').write(h)
    n = open(f'{S}/guias/noticias-concursos.html', encoding='utf-8').read()
    card = (f'<article class="card"><span class="chip GEN">{d["chip"]}</span><h3><a href="/guias/{d["slug"]}">{d["h1"]}</a></h3>'
            f'<p>{d["card"]}</p><time datetime="2026-12-30">30 de diciembre de 2026</time></article>')
    k = '<section class="sec"><h2 class="t">Últimas noticias</h2><div class="grid">'; assert n.count(k) == 1
    n = n.replace(k, k + card, 1)
    n = re.sub(r'Actualizado el \d+ de [a-z]+ de 2026', 'Actualizado el 30 de diciembre de 2026', n, count=1)
    open(f'{S}/guias/noticias-concursos.html', 'w', encoding='utf-8').write(n)
    sm = open(f'{S}/sitemap.xml', encoding='utf-8').read()
    blk = re.search(r'<url><loc>https://www.concursosdelestado.com/guias/' + TPL + r'</loc>.*?</url>', sm, flags=re.S).group(0)
    new = re.sub(r'<lastmod>[^<]*</lastmod>', '<lastmod>2026-12-30</lastmod>', re.sub(r'<loc>[^<]*</loc>', '<loc>' + URL + '</loc>', blk))
    sm = sm.replace(blk, blk + new)
    sm = re.sub(r'(<loc>https://www.concursosdelestado.com/guias/noticias-concursos</loc>\s*<lastmod>)[^<]*', r'\g<1>2026-12-30', sm)
    open(f'{S}/sitemap.xml', 'w', encoding='utf-8').write(sm)
    print(d['slug'], 'ok')
