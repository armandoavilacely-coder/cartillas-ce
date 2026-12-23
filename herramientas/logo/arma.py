import sys,re,io,zipfile,os; sys.path[:0]=['/home/claude/logo','/home/claude/cartillas-ce/herramientas/cifrado']; import sitio,php_cambia,lk,ce
C='/home/claude/cart/'; R='/home/claude/cartillas-ce/'; tg='<script type="application/json" id="pub-data">'
# cartilla
a=open(C+'cartilla_t35.html',encoding='utf8').read(); a=a[:a.find(tg)]; q=open(C+'cartilla_t36.html',encoding='utf8').read(); q=re.sub(r'\n?<!--CE-PUB@\d+-->\s*$','',q[q.find(tg):])
i=a.find('<svg class="lgbig"'); k=a.find('</svg>',i)+6; g=sitio.cambia(a[i:k],0)[0]; a=a[:i]+'@@LGB@@'+a[k:]
a,x,y=sitio.cambia(a,'css'); a=a.replace('@@LGB@@',g); y+=1; a,z=re.subn(r'(<div class="ch-logo"[^>]*>)<svg.{100,3500}?</svg><span style="display:flex;flex-direction:column;line-height:1"><b[^>]*>CONCURSOS</b><em[^>]*>DEL ESTADO</em></span>',lambda m:m.group(1)+lk.lockup(72,'css'),a,flags=re.S); print('cartilla',x,y,z); assert (x,y,z)==(1,7,1)
open(C+'cartilla_t37.html','w',encoding='utf8').write(a+q+'\n<!--CE-PUB@%d-->'%len(a.encode()))
def pak(n,tag,f,adds):
    raw=open(R+n,'rb').read(); assert ce.verify_pak(raw,tag); zi=zipfile.ZipFile(io.BytesIO(raw[35:])); o=io.BytesIO(); ch=0
    with zipfile.ZipFile(o,'w',zipfile.ZIP_DEFLATED) as zo:
        for i in zi.infolist():
            d=zi.read(i); e=adds.pop(i.filename,None)
            if e is None: e=f(i.filename,d)
            ch+=e!=d; zo.writestr(i,e)
        for k,v in adds.items(): zo.writestr(k,v); ch+=1
    r=ce.sign_pak(raw[:3],tag,o.getvalue()); assert ce.verify_pak(r,tag); print(n,'archivos',len(zi.namelist()),'cambian',ch,len(r)/1e6); return r
def fs(n,d):
    if not n.endswith('.html') or n.startswith('gastro'): return d
    t=d.decode(); e,_,_=sitio.cambia(t)
    if n=='index.html':
        for o,w in(('<b>Empieza gratis</b>','<b>Haz el simulacro gratis</b>'),('<a href="#gratis">Empezar gratis →</a>','<a href="#gratis">Ver qué es gratis →</a>')): assert e.count(o)==1; e=e.replace(o,w)
    return e.encode()
ad={f:open('ogn/'+f,'rb').read() for f in os.listdir('ogn')}
fav=lk.solo(64).replace('<svg class="lg" ','<svg ').replace(' aria-hidden="true" focusable="false"','').replace('height="64" width="70" ',''); fav=re.sub(r'style="fill:([^;"]+);stroke:([^"]+)"',r'fill="\1" stroke="\2"',fav); fav=re.sub(r'style="fill:([^"]+)"',r'fill="\1"',fav); fav=fav.replace('viewBox="532 314 910 828"','viewBox="532 273 910 910"'); ad['favicon.svg']=fav.encode()
if 'og-logo-firma.png' in ad: pass
S=pak('sitio.pak',b'site',fs,ad); P=pak('php.pak',b'php',lambda n,d:php_cambia.php(n,d.decode()).encode() if n in('acceso/index.php','admin/index.php','acceso/lib.php','_correo.php') else d,{})
os.makedirs('out',exist_ok=True); open('out/sitio.pak','wb').write(S); open('out/php.pak','wb').write(P)
