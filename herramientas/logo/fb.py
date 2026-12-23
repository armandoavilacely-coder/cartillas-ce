"""Perfil y portada de Facebook. Portada 1640x624: en celular se ven los 1110 px centrales aprox (640x360)."""
import sys; sys.path.insert(0,'.'); import lk
from playwright.sync_api import sync_playwright as S
IC=lambda n:f'file:///home/claude/pub3d/ic/{n}_3d.png'
F="<meta charset=utf-8><style>@font-face{font-family:PJ;src:url(pjs.ttf)}*{margin:0;box-sizing:border-box;font-family:PJ}body{position:relative;overflow:hidden}</style>"
def perfil(pal,bg): return F+f'<body style="width:1080px;height:1080px;background:{bg};display:grid;place-items:center">'+lk.solo(620,pal,extra='style="transform:translate(6px,0)" ')
P={'perfil-facebook-azul':perfil(1,'radial-gradient(circle at 50% 42%,#0F4AA8,#00296A 72%)'),'perfil-facebook-blanco':perfil(0,'#fff')}
card=lambda i,t,s:f'<div style="display:flex;align-items:center;gap:16px;background:linear-gradient(#fff,#EEF4FC);border-radius:20px;padding:12px 24px 12px 14px;box-shadow:0 7px 0 #BFD0E8,0 20px 30px rgba(3,15,45,.35)"><img src="{IC(i)}" style="width:62px"><div style="font-size:25px;line-height:1.15;color:#002D6E">{t}</div></div>'
P['portada-facebook']=F+f'''<body style="width:1640px;height:624px;background:radial-gradient(900px 560px at 50% 38%,#1C62D6,transparent 72%),linear-gradient(150deg,#0B3A92,#001F55)">
<div style="position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.12) 2px,transparent 2.6px);background-size:30px 30px;-webkit-mask:linear-gradient(90deg,#000,transparent 28%,transparent 72%,#000)"></div>
<div style="position:absolute;left:-120px;bottom:-190px;width:380px;height:380px;border-radius:50%;background:#FFD63A"></div><div style="position:absolute;right:-110px;top:-190px;width:360px;height:360px;border-radius:50%;background:#00C2BE"></div>
<img src="{IC('books')}" style="position:absolute;left:62px;top:170px;width:190px;filter:drop-shadow(0 24px 20px rgba(0,10,40,.45))"><img src="{IC('trophy')}" style="position:absolute;right:62px;top:215px;width:190px;filter:drop-shadow(0 24px 20px rgba(0,10,40,.45))">
<div style="position:absolute;left:290px;right:290px;top:52px;text-align:center">
<div style="line-height:0">{lk.lockup(138,1)}</div>
<div style="color:#fff;font-size:55px;line-height:1.1;letter-spacing:-.02em;margin-top:40px">Estudia los temas de tu cargo<br>con cartillas interactivas</div>
<div style="display:flex;justify-content:center;gap:16px;margin-top:40px">{card('balance_scale','Procuraduría','')}{card('pencil','Docentes','')}{card('deciduous_tree','CAR','')}{card('hospital','ESE 2','')}</div>
<div style="color:#FFD63A;font-size:34px;margin-top:34px">www.concursosdelestado.com</div></div>'''
with S() as p:
    b=p.chromium.launch()
    for n,h in P.items():
        w,k=(1640,624) if 'portada' in n else (1080,1080); g=b.new_page(viewport={'width':w,'height':k}); open('_f.html','w').write(h); g.goto('file:///home/claude/logo/_f.html'); g.wait_for_timeout(500); g.screenshot(path=n+'.png')
    from PIL import Image,ImageDraw
    c=Image.open('portada-facebook.png').convert('RGB'); W=Image.new('RGB',(1640,1180),'#DDE3EC'); W.paste(c,(0,0))
    m=c.crop((265,0,1375,624)); W.paste(m.resize((890,500)),(20,650))
    for i,n in enumerate(('perfil-facebook-azul','perfil-facebook-blanco')):
        for z,(s,y) in enumerate(((300,650),(80,980),(40,1090))):
            a=Image.open(n+'.png').convert('RGB').resize((s,s)); k=Image.new('L',(s*4,s*4)); ImageDraw.Draw(k).ellipse((0,0,s*4,s*4),fill=255); W.paste(a,(960+i*330,y),k.resize((s,s)))
    W.save('fb-vista.png')
