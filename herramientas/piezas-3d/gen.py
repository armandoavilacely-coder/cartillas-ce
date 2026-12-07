# Plantilla de piezas 3D por concurso (1080x1350). Uso: python3 gen.py [carpeta_salida]
# Luego: render con Playwright a 1080x1350. Iconos: Microsoft Fluent Emoji 3D (MIT) en iconos/.
import json,sys,os
D=os.path.dirname(os.path.abspath(__file__));OUT=sys.argv[1] if len(sys.argv)>1 else D
logo=open(os.path.join(D,'logo.svg')).read().replace('<svg ','<svg width="78" height="73" ',1)
C={
'procuraduria':dict(g=('#3a0a14','#6b1622','#8A1F2B','#4A0F18'),glow=('#ff8a8a33','#ffd27a2e'),big='PROCURADURÍA',fs=118,yr='2026',
  h1='Prepárate para tu prueba escrita',sub='Estudia solo lo de tu cargo, con lecciones, casos y simulacros.',bar='#E8B04B',bt='#3a0a14',
  icons=[('balance_scale_3d.png',230,500,40,-8),('classical_building_3d.png',150,470,300,6),('books_3d.png',175,700,310,-10),('graduation_cap_3d.png',185,720,50,12),('laptop_3d.png',230,860,150,-4)],
  items=[('open_book_3d.png','Material','Cartillas interactivas'),('memo_3d.png','Prueba escrita','17 de abril de 2027'),('books_3d.png','Contenido','Según tu cargo'),('money_bag_3d.png','Pago único','Desde $50.000')]),
'car':dict(g=('#0b2a10','#1d4f1c','#2F6D2A','#123D17'),glow=('#b6ff8a2e','#7af3d02a'),big='CONCURSO CAR',fs=112,yr='CORPORACIONES AUTÓNOMAS REGIONALES',
  h1='Adelanta tu estudio hoy',sub='Las inscripciones siguen aplazadas: aprovecha el tiempo y estudia lo de tu cargo.',bar='#9BD34A',bt='#0b2a10',
  icons=[('deciduous_tree_3d.png',230,500,40,-6),('droplet_3d.png',140,470,300,8),('snow-capped_mountain_3d.png',190,700,300,-6),('seedling_3d.png',175,720,50,10),('laptop_3d.png',230,860,150,-4)],
  items=[('open_book_3d.png','Material','Cartillas interactivas'),('spiral_calendar_3d.png','Inscripciones','Aplazadas por la CNSC'),('books_3d.png','Contenido','Según tu cargo'),('money_bag_3d.png','Pago único','Desde $50.000')]),
'docentes':dict(g=('#0a1f4a','#123a7a','#2A6FC4','#0E2F63'),glow=('#8ad0ff33','#ffd27a2a'),big='DOCENTES',fs=170,yr='2026',
  h1='Prepárate para el concurso docente',sub='Estudia solo lo de tu cargo, con lecciones, casos y simulacros.',bar='#F5A623',bt='#0a1f4a',
  icons=[('school_3d.png',230,500,40,-6),('pencil_3d.png',150,470,300,18),('abacus_3d.png',180,700,310,-8),('red_apple_3d.png',170,730,60,10),('laptop_3d.png',230,860,150,-4)],
  items=[('open_book_3d.png','Material','Cartillas interactivas'),('spiral_calendar_3d.png','Inscripciones','Enero y febrero de 2027'),('books_3d.png','Contenido','Según tu cargo'),('money_bag_3d.png','Pago único','Desde $50.000')]),
}
for k,c in C.items():
    g=c['g']
    ic=''.join(f'<img class="ic3" src="file://{D}/iconos/{f}" style="width:{w}px;top:{t}px;right:{r}px;transform:rotate({rot}deg)">' for f,w,t,r,rot in c['icons'])
    it=''.join(f'<div><img src="file://{D}/iconos/{f}"><span><small>{a}</small><b>{b}</b></span></div>' for f,a,b in c['items'])
    yrcss='font-size:34px;letter-spacing:6px' if len(c['yr'])<6 else 'font-size:24px;letter-spacing:2px'
    html=f'''<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Public+Sans:wght@600;800;900&display=swap" rel="stylesheet"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;font-family:'Public Sans',system-ui,sans-serif;overflow:hidden;position:relative;color:#fff;background:linear-gradient(135deg,{g[0]} 0%,{g[1]} 38%,{g[2]} 70%,{g[3]} 100%)}}
.wave{{position:absolute;border-radius:50%}}
.w1{{width:1400px;height:700px;left:-300px;top:820px;background:radial-gradient(ellipse at center,#ffffff14,#ffffff00 65%)}}
.w2{{width:1200px;height:900px;right:-500px;top:-250px;background:radial-gradient(ellipse at center,{c['glow'][0]},#0000 60%)}}
.w3{{width:900px;height:900px;left:-450px;top:-350px;background:radial-gradient(ellipse at center,{c['glow'][1]},#0000 60%)}}
.logo{{position:absolute;top:56px;left:60px;display:flex;align-items:center;gap:16px;background:#fff;border-radius:999px;padding:12px 30px 12px 18px;box-shadow:0 10px 30px #0004}}
.logo b{{display:block;color:#1E5AA8;font-size:30px;font-weight:900;letter-spacing:.5px;line-height:1}}
.logo em{{display:block;color:#0E8A8C;font-style:normal;font-size:22px;font-weight:800;letter-spacing:3px}}
.ic3{{position:absolute;filter:drop-shadow(0 28px 26px #0008)}}
.main{{position:absolute;left:60px;top:205px;width:960px}}
.big{{display:inline-block;white-space:nowrap;margin-top:22px;font-size:{c['fs']}px;font-weight:900;letter-spacing:-3px;line-height:.95;background:linear-gradient(180deg,#fff3a6,#ffcf3a 60%,#ffb21e);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 6px 14px #0006)}}
.yr{{display:table;margin-top:12px;background:#ffffff1f;border:2px solid #ffffff55;border-radius:999px;padding:6px 22px;font-weight:900;{yrcss}}}
h1{{margin-top:26px;font-size:66px;line-height:1.02;font-weight:900;text-transform:uppercase;letter-spacing:-1px;max-width:560px;text-shadow:0 6px 24px #0004}}
.sub{{margin-top:22px;font-size:33px;font-weight:600;line-height:1.25;color:#eef4ff;max-width:560px}}
.btn{{margin-top:34px;display:inline-flex;align-items:center;gap:16px;background:#fff;color:{g[0]};border:4px solid {c['bar']};border-radius:20px;padding:18px 38px;font-size:40px;font-weight:900;box-shadow:0 10px 28px #0004}}
.bar{{position:absolute;left:40px;right:40px;bottom:120px;background:{c['bar']};color:{c['bt']};border-radius:20px;display:grid;grid-template-columns:repeat(4,1fr);padding:22px 10px;box-shadow:0 14px 34px #0005}}
.bar div{{padding:0 14px;border-left:2px solid {c['bt']}33;display:flex;gap:12px;align-items:center}}
.bar div:first-child{{border-left:none}}
.bar img{{width:46px;height:46px}}
.bar small{{display:block;font-size:20px;font-weight:700;opacity:.8}}
.bar b{{display:block;font-size:26px;font-weight:900;line-height:1.1;margin-top:2px}}
.foot{{position:absolute;left:60px;right:60px;bottom:36px;display:flex;justify-content:space-between;align-items:center;font-size:34px;font-weight:900}}
.foot em{{font-style:normal;color:#ffe066}}
.foot .wa{{background:#fff;color:#128c3c;border-radius:999px;padding:8px 26px;font-size:32px}}
</style></head><body>
<div class="wave w1"></div><div class="wave w2"></div><div class="wave w3"></div>
<div class="logo">{logo}<span><b>CONCURSOS</b><em>DEL ESTADO</em></span></div>
{ic}
<div class="main"><span class="big">{c['big']}</span><span class="yr">{c['yr']}</span>
<h1>{c['h1']}</h1><p class="sub">{c['sub']}</p><div class="btn">Empieza hoy <span>→</span></div></div>
<div class="bar">{it}</div>
<div class="foot"><span>concursos<em>delestado</em>.com</span><span class="wa">WhatsApp 316 698 2472</span></div>
</body></html>'''
    open(os.path.join(OUT,f'{k}.html'),'w',encoding='utf-8').write(html)
print('ok')
