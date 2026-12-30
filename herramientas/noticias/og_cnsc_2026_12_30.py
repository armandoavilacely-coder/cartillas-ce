import re, sys
from playwright.sync_api import sync_playwright
t = open('herramientas/noticias/og-salario-minimo-2027.html', encoding='utf-8').read()
S = '/tmp/cce/n30/s'
N = [('noticia-territorial-uapa-resultados-requisitos-20-enero-2027','Territorial y UApA','Territorial y UApA: <span>20 de enero</span>','Resultados de requisitos mínimos'),
     ('noticia-dian-2676-respuestas-reclamaciones-sin-fecha','DIAN 2676','DIAN 2676: <span>aún sin fecha</span>','Se avisará con 5 días hábiles')]
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width':1200,'height':630})
    for slug, tag, h1, dato in N:
        h = t.replace('Todos los concursos', tag)
        h = re.sub(r'<h1>.*?</h1>', f'<h1>{h1}</h1>', h)
        h = re.sub(r'<div class="dato">.*?</div>', f'<div class="dato">{dato}</div>', h).replace('15 dic 2026', '30 dic 2026')
        f = f'/tmp/cce/n30/og-{slug}.html'; open(f,'w',encoding='utf-8').write(h)
        pg.goto('file://'+f); pg.wait_for_timeout(500); pg.screenshot(path=f'{S}/og-{slug}.png')
    m = b.new_page(viewport={'width':390,'height':844})
    for i,(slug,*_) in enumerate(N):
        m.goto(f'file://{S}/guias/{slug}.html'); m.wait_for_timeout(700); m.screenshot(path=f'/tmp/cce/n30/vista{i+1}.png')
    b.close()
