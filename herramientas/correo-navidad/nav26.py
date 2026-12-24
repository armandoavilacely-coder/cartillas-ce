import gen2,sys; from ov import S as PW; sys.path.insert(0,'/home/claude/logo'); import lk
from gen2 import J,F,I
star=lambda x,y,s,o=1:f'<svg style="position:absolute;left:{x}px;top:{y}px;opacity:{o};filter:drop-shadow(0 3px 5px rgba(0,0,0,.3))" width="{s}" height="{s}" viewBox="0 0 24 24"><path fill="#FFE45C" d="M12 0c1 7 5 11 12 12-7 1-11 5-12 12-1-7-5-11-12-12C7 11 11 7 12 0z"/></svg>'
css=J+F+'''body{width:1200px;height:760px;margin:0;position:relative;overflow:hidden;background:radial-gradient(800px 500px at 50% 80%,#fff,#EAF2F8 70%)}
.tp{position:absolute;left:-160px;right:-160px;top:-200px;height:650px;border-radius:0 0 50% 50%/0 0 150px 150px;background:radial-gradient(900px 420px at 50% 62%,#2A7DB588,transparent 70%),linear-gradient(160deg,#0E4A75,#0A2F50);box-shadow:0 20px 44px rgba(5,20,45,.28);overflow:hidden}
.tp:after{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.14) 2.4px,transparent 3px);background-size:30px 30px;-webkit-mask:linear-gradient(115deg,#000,transparent 34%,transparent 66%,#000)}
.lo{position:absolute;left:0;right:0;top:34px;text-align:center}
.w{position:absolute;left:0;right:0;top:136px;text-align:center;font:800 128px/1.12 PS;letter-spacing:-.015em}.w span{background:linear-gradient(#FFF27A,#F5D91E 72%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 5px 0 #A8911A) drop-shadow(0 12px 14px rgba(0,0,0,.3))}
.s{position:absolute;left:0;right:0;top:290px;text-align:center;font:800 60px/1.1 PS;color:#fff;letter-spacing:-.01em}
.fc{position:absolute;left:300px;width:600px;top:424px;height:220px;background:linear-gradient(#fff,#F7FAFD);border-radius:22px;transform:rotate(-1.6deg);box-shadow:0 9px 0 #C9D4E2,0 32px 44px rgba(5,20,45,.36);display:grid;align-content:center;padding:0 40px 0 104px;box-sizing:border-box}
.fc:before{content:"";position:absolute;left:78px;top:0;bottom:0;width:3px;background:#F3A6A6}.fc i{position:absolute;left:30px;width:24px;height:24px;border-radius:50%;background:#AFBFD2;box-shadow:inset 0 3px 4px rgba(0,0,0,.25)}
.fc b{font:800 43px/1.15 PS;color:#0E4A75}.fc span{font:600 27px/1.3 I;color:#33445F;margin-top:12px;white-space:nowrap}
.im{position:absolute;filter:drop-shadow(0 20px 18px rgba(5,20,45,.38))}
.ft{position:absolute;left:0;right:0;bottom:0;height:72px;background:#0A2F50;color:#fff;display:grid;place-items:center;font:800 34px PS}.ft span{color:#F5E03A}'''
B=f'''<div class="tp"></div><div class="lo">{lk.lockup(74,1)}</div><div class="w"><span>Feliz Navidad</span></div><div class="s">y próspero año 2027</div>
{star(120,150,46)}{star(196,96,24,.8)}{star(1034,140,40)}{star(972,92,22,.8)}{star(208,300,26,.9)}{star(966,306,30,.9)}
<div class="fc"><i style="top:48px"></i><i style="bottom:48px"></i><b>Gracias por confiar en nosotros</b><span>Que el 2027 te acerque a tu meta.</span></div>
<img class="im" src="{I('christmas_tree')}" style="left:36px;top:352px;width:266px"><img class="im" src="{I('wrapped_gift')}" style="left:912px;top:412px;width:236px;transform:rotate(6deg)">
<div class="ft"><div>www.<span>concursosdelestado</span>.com</div></div>'''
open('hoy23/_n.html','w').write('<meta charset="utf-8"><style>'+css+'</style><body>'+B)
with PW() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1200,'height':760}); g.goto('file:///home/claude/pub3d/hoy23/_n.html'); g.wait_for_timeout(600); g.screenshot(path='correo-navidad-2026.png')
