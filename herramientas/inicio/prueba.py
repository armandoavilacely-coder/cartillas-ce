from playwright.sync_api import sync_playwright as S
from PIL import Image
css=open('/tmp/hv/f.css').read(); P={'/':open('nuevo.html').read(),'/quienes-somos':open('quienes-somos.html').read()}
CON="""()=>{const P=c=>{const m=c.match(/[\\d.]+/g).map(Number);return [m[0],m[1],m[2],m[3]===undefined?1:m[3]]};const L=c=>{const f=v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4};return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])};
const bg=e=>{for(;e;e=e.parentElement){const c=P(getComputedStyle(e).backgroundColor);if(c[3]>.6)return c}return [255,255,255,1]};const R={};
document.querySelectorAll('main *,.ce-main *,.hero *').forEach(e=>{if(e.closest('svg,script,style,video')||!e.offsetWidth||![...e.childNodes].some(n=>n.nodeType===3&&n.nodeValue.trim()))return;const a=L(P(getComputedStyle(e).color)),d=L(bg(e)),r=(Math.max(a,d)+.05)/(Math.min(a,d)+.05);if(r<4.4)R[e.tagName+'.'+e.className+' '+e.textContent.trim().slice(0,26)]=r.toFixed(1)});return R}"""
with S() as p:
    b=p.chromium.launch()
    for w in(320,390,768,1366):
      for th in('light','dark'):
        x=b.new_context(viewport={'width':w,'height':844},ignore_https_errors=True); x.add_init_script(f"localStorage.setItem('ce-theme','{th}');localStorage.setItem('ce-ck','0')")
        for u in P:
            g=x.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:120]))
            g.route('https://www.concursosdelestado.com'+u,lambda r,_q,B=P[u]:r.fulfill(body=B,content_type='text/html; charset=utf-8')); g.route('**/api.php?a=fcss*',lambda r:r.fulfill(body=css,content_type='text/css'))
            g.goto('https://www.concursosdelestado.com'+u,timeout=60000); g.wait_for_timeout(2600); g.evaluate("()=>{const c=document.getElementById('ceCk');if(c)c.remove()}")
            print(w,th,u,g.evaluate("[document.documentElement.scrollHeight,document.documentElement.scrollWidth]"),er,g.evaluate(CON))
            if w in(390,1366): g.screenshot(path=f'/tmp/p_{w}_{th}_{u[1:4]}.png')
            if w in(390,1366): g.screenshot(path=f'/tmp/pf_{w}_{th}_{u[1:4]}.png',full_page=True)
            if u=='/' and w==390 and th=='light':
                print(g.evaluate("[...document.querySelectorAll('body *')].filter(e=>getComputedStyle(e).position=='fixed'&&e.offsetWidth).map(e=>e.tagName+'#'+e.id+'.'+e.className+' '+(e.textContent||'').trim().slice(0,20))"))
                for q in('conductor','matemáticas','3PU-17'):
                    g.fill('#fq',q); g.click('#finder button[type=submit]'); g.wait_for_timeout(1200); print(q,g.inner_text('#found')[:230].replace('\n',' '), g.url)
                g.evaluate("document.getElementById('tutorial').scrollIntoView()"); g.wait_for_timeout(500)
                for k in range(3): g.click('#tnext'); g.wait_for_timeout(300)
                print('tut',g.inner_text('#tnext')); g.evaluate('scrollTo(0,1500)'); g.wait_for_timeout(500); print('rocky',g.evaluate("document.documentElement.className+[...document.querySelectorAll('.cec-dog')].map(e=>e.offsetWidth)"))
                print('anclas',g.evaluate("['como','precio','preguntas','guias','gratis','car','ese','procuraduria','novedades','nosotros'].filter(i=>!document.getElementById(i))"), g.evaluate("(()=>{const c={};document.querySelectorAll('[id]').forEach(e=>c[e.id]=(c[e.id]||0)+1);return Object.keys(c).filter(k=>c[k]>1)})()"))
                print('data-wa',g.evaluate("[...document.querySelectorAll('.nv [data-wa],.hero [data-wa]')].map(a=>a.href.slice(0,40))"))
            g.close()
    ims=[Image.open(f'/tmp/{f}.png').convert('RGB') for f in('p_390_light_','p_390_light_qui','p_390_dark_')]+[Image.open('/tmp/pf_390_dark_.png').convert('RGB').crop((0,844+k*1500,390,844+(k+1)*1500)) for k in range(4)]
    o=Image.new('RGB',(405*7,1500),'#888')
    for k,i in enumerate(ims): o.paste(i,(405*k,0))
    o.save('/tmp/pr.png')
