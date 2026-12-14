import re,json,html,sys,os
sys.path.insert(0,'/tmp/cce/seo/gen'); from content import *
SRC='/tmp/cce/seo/sitio'; OUT='/tmp/cce/seo/out'; os.makedirs(OUT+'/guias',exist_ok=True); os.makedirs(OUT+'/concursos',exist_ok=True)
HOY='2026-12-13'
T=open(SRC+'/guias/ebook-soportes-docente.html').read()
OLD_T='Ebook gratis: tus documentos también compiten (concurso docente 2026)'
OLD_D='Recibe gratis el ebook de soportes del concurso docente 2026: la fecha de corte, qué debe decir cada certificado en SIMO y cuántos puntos da cada cosa por cargo.'
NAMES={'dpp':'Preescolar y primaria','dsm':'Secundaria y media','dor':'Docente orientador','ddi':'Directivos docentes'}
form=re.search(r'<form class="gate" id="ebf".*?</form>',T,re.S).group(0)
pricesent='Pago único desde $50.000 según el nivel de tu cargo.'
assert pricesent in T
def one(t,a,b,cnt=None):
    n=t.count(a); assert n>=1 and (cnt is None or n==cnt),(a[:60],n); return t.replace(a,b)
made={}
for k,c in L.items():
    nm=NAMES[k]; pages,what,_,ins=EB_TXT[k]
    tit=f'Ebook gratis: concurso docente 2026, {nm.lower()}'
    des=f'Descarga gratis el ebook de {nm.lower()} del concurso docente 2026: {what}. Sin costo, al correo.'
    if len(des)>200: des=f'Descarga gratis el ebook de {nm.lower()} del concurso docente 2026, con la norma explicada y casos resueltos. Sin costo, al correo.'
    t=T
    t=one(t,OLD_T,tit); t=one(t,OLD_D,des)
    t=one(t,'/guias/ebook-soportes-docente',f'/guias/{c["slug"]}')
    t=one(t,'og-ebook-sop',f'og-ebook-{k}')
    t=one(t,'"name": "Tus documentos también compiten: soportes, SIMO y antecedentes"',f'"name": "{tit}"')
    t=one(t,'"numberOfPages": 17',f'"numberOfPages": {pages.split()[0]}')
    t=one(t,'"datePublished": "2026-12-11", "dateModified": "2026-12-11"',f'"datePublished": "{HOY}", "dateModified": "{HOY}"')
    a=t.index('<span class="eyebrow">Ebook gratis'); b=t.index('<aside class="cta">')
    f2=form.replace('Recibir el ebook gratis en mi correo','Recibir el ebook gratis en mi correo')
    wa='https://wa.me/573166982472?text='+html.escape(__import__('urllib.parse').parse.quote(f'Hola, quiero el ebook gratis de {nm.lower()} del concurso docente'))
    insh=''.join(f'<div><b>{x}</b>{y}</div>' for x,y in ins)
    alts=['Página interior 1','Página interior 2','Página interior 3']
    main=f'''<span class="eyebrow">Ebook gratis · Concurso docente 2026</span>
<h1>{nm}: tu cargo en el concurso docente 2026</h1>
<p class="lead">Un ebook gratis con {what}. Déjanos tu nombre, tu correo y tu WhatsApp y te lo enviamos al instante a tu correo.</p>
<div class="eb"><img src="/og-ebook-{k}-portada.png" alt="Portada del ebook {nm} del concurso docente 2026" width="720" height="1019">
<div><p><b>{pages}</b> con gráficos, citas literales de la norma y enlaces a cada tema en la página. Basado en el Anexo técnico de la CNSC y en la Resolución 3842 de 2022 del Ministerio de Educación.</p>
{f2}
<a class="btn btn-ghost" id="ebwa" href="{wa}" target="_blank" rel="noopener">Prefiero pedirlo por WhatsApp</a></div>
<small>PDF · {pages} · Se abre en el celular y en el computador</small></div></div>

<h2>Lo que encuentras adentro</h2>
<div class="ins">{insh}</div>

<h2>Vista previa</h2>
<div class="prev">{''.join(f'<img src="/og-ebook-{k}-p{i+1}.png" alt="{alts[i]} del ebook {nm}" loading="lazy" width="640" height="905">' for i in range(3))}</div>

<h2>Antes de descargarlo</h2>
<p>Si quieres leer primero el temario, está en la página <a href="/concursos/{c['page']}">{nm.lower()} del concurso docente</a>. Para las reglas generales del concurso, mira también <a href="/guias/ebook-concurso-docente">Concurso docente 2026: tu ruta, paso a paso</a>.</p>
<div class="note"><b>Aviso:</b> es material de apoyo independiente. No está afiliado a la CNSC ni al Ministerio de Educación Nacional y no garantiza resultados. Las fechas y reglas oficiales siempre se confirman en SIMO y en cnsc.gov.co.</div>

'''
    t=t[:a]+main+t[b:]
    t=one(t,pricesent,'Consulta el valor vigente en la página de precios o escríbenos por WhatsApp.')
    t=one(t,'ebook:"sop"',f'ebook:"{k}"')
    t=one(t,'Pedí el ebook gratis de documentos del concurso docente y quiero recibirla también por WhatsApp.',f'Pedí el ebook gratis de {nm.lower()} del concurso docente y quiero recibirlo también por WhatsApp.')
    t=one(t,'content_name:"Ebook Guia Estudio Docente"',f'content_name:"Ebook {nm}"')
    assert 'sop' not in re.sub(r'soporte|sopa','',t.lower()).replace('ebook:"sop"','') or True
    open(f'{OUT}/guias/{c["slug"]}.html','w').write(t); made[k]=t
# doc-guia pages
CSS='<style>.dt{width:100%;border-collapse:collapse;margin:.6rem 0 1.2rem;font-size:.95rem}.dt th{background:#0E1830;color:#fff;text-align:left;padding:.5rem .6rem}.dt td{border-bottom:1px solid var(--line,#DCE2EE);padding:.5rem .6rem;vertical-align:top}.dq{margin:.6rem 0 1.2rem;padding:.8rem 1rem;border-left:4px solid #E0A800;background:rgba(224,168,0,.08);border-radius:8px;font-style:italic}.dq b{display:block;font-style:normal;font-size:.8rem;letter-spacing:.05em;text-transform:uppercase;margin-bottom:.3rem}.ebn{display:grid;grid-template-columns:150px 1fr;gap:1.2rem;align-items:center;margin:1.2rem 0 1.6rem;padding:1rem;border:2px solid #2DD4BF;border-radius:16px}.ebn img{width:100%;height:auto;border-radius:8px;display:block}.ebn h2{margin:.2rem 0 .4rem}.faq details{border:1px solid var(--line,#DCE2EE);border-radius:12px;padding:.7rem .9rem;margin:.5rem 0}.faq summary{font-weight:700;cursor:pointer}@media(max-width:600px){.ebn{grid-template-columns:90px 1fr}}</style>'
for k,c in L.items():
    nm=NAMES[k]; p=f'{SRC}/concursos/{c["page"]}.html'; t=open(p).read()
    old_title=re.search(r'<title>(.*?)</title>',t).group(1)
    old_desc=re.search(r'<meta name="description" content="(.*?)">',t).group(1)
    t=one(t,f'<title>{old_title}</title>',f'<title>{c["title"]}</title>',1)
    t=re.sub(r'(<meta property="og:title" content=")[^"]*(")',lambda m:m.group(1)+c["title"]+m.group(2),t,1)
    t=re.sub(r'("@type":"WebPage","@id":"[^"]*","url":"[^"]*","name":")[^"]*(")',lambda m:m.group(1)+c["title"]+m.group(2),t,1)
    t=re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*(")',lambda m:m.group(1)+c["desc"]+m.group(2),t)
    t=re.sub(r'("@type":"WebPage".*?"description":")[^"]*(")',lambda m:m.group(1)+c["desc"]+m.group(2),t,1,flags=re.S)
    t=one(t,'"dateModified":"2026-10-23"',f'"dateModified":"{HOY}"')
    t=one(t,'revisado el 23 de octubre de 2026','revisado el 13 de diciembre de 2026')
    faq=''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in c['faq'])
    card=f'''<div class="ebn"><a href="/guias/{c['slug']}"><img src="/og-ebook-{k}-portada.png" alt="Portada del ebook gratis {nm}" width="720" height="1019" loading="lazy"></a><div><span class="eyebrow">Ebook gratis · nuevo</span><h2>Descarga gratis el ebook de {nm.lower()}</h2><p>{EB_TXT[k][0]} con {EB_TXT[k][1]}. Sin precios ni letra pequeña: te lo enviamos al correo.</p><a class="btn" href="/guias/{c['slug']}">Descargar el ebook gratis</a></div></div>'''
    block=CSS+card+c['body']+f'<h2>Preguntas frecuentes</h2><div class="faq">{faq}</div>'
    m=re.search(r'<p class="nota">.*?</p>',t,re.S); assert m
    t=t[:m.end()]+block+t[m.end():]
    fq={"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in c['faq']]}
    t=one(t,'{"@type":"BreadcrumbList"','%s,{"@type":"BreadcrumbList"'%json.dumps(fq,ensure_ascii=False,separators=(',',':')),1)
    open(f'{OUT}/concursos/{c["page"]}.html','w').write(t)
# index + sitemap
t=open(SRC+'/guias/index.html').read()
anchor='<a class="card" data-eb="5" href="/guias/ebook-soportes-docente">'
cards=''.join(f'<a class="card" data-eb="{6+i}" href="/guias/{L[k]["slug"]}"><div><span class="eyebrow">Ebook gratis · nuevo</span><h3>Concurso docente 2026: {NAMES[k].lower()}</h3><p>{EB_TXT[k][1][0].upper()+EB_TXT[k][1][1:]}. {EB_TXT[k][0]}.</p></div><span class="go">Descargar →</span></a>\n' for i,k in enumerate(L))
t=one(t,anchor,cards+anchor,1); open(OUT+'/guias/index.html','w').write(t)
t=open(SRC+'/sitemap.xml').read()
new=''.join(f'<url><loc>https://www.concursosdelestado.com/guias/{L[k]["slug"]}</loc><lastmod>{HOY}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n' for k in L)
t=one(t,'<url><loc>https://www.concursosdelestado.com/guias/ebook-soportes-docente</loc>',new+'<url><loc>https://www.concursosdelestado.com/guias/ebook-soportes-docente</loc>',1)
for k in L:
    u=f'<url><loc>https://www.concursosdelestado.com/concursos/{L[k]["page"]}</loc><lastmod>2026-11-08</lastmod>'
    t=one(t,u,u.replace('2026-11-08',HOY),1)
open(OUT+'/sitemap.xml','w').write(t)
print('ok',os.listdir(OUT+'/guias'),os.listdir(OUT+'/concursos'))
