import sys,io,zipfile; sys.path.insert(0,'/home/claude/cartillas-ce/herramientas/cifrado'); import ce
P='/home/claude/cartillas-ce/sitio.pak'; raw=open(P,'rb').read(); assert ce.verify_pak(raw,b'site'); zi=zipfile.ZipFile(io.BytesIO(raw[35:]))
h=zi.read('index.html').decode(); L='El precio depende del nivel de tu cargo.</p>'; assert h.count(L)==1 and 'id="av26"' not in h
A='''<p class="nv-av" id="av26"><b>Precios 2026 hasta el 31 de diciembre.</b> Desde el 1 de enero de 2027 suben. <a href="#precio">Mira cuánto vale el tuyo</a></p><style>.nv-av{margin:0 0 1.3rem;padding:.9rem 1.1rem;border-radius:12px;background:#FFF0B8;color:#0B1B3F;line-height:1.5}.nv .nv-av a{color:#0B5CAD!important;white-space:nowrap}</style><script>if(Date.now()>=Date.UTC(2027,0,1,5)){document.getElementById("av26").hidden=true}</script>'''
h=h.replace(L,L+A); o=io.BytesIO()
with zipfile.ZipFile(o,'w',zipfile.ZIP_DEFLATED) as zo:
    for i in zi.infolist(): zo.writestr(i,h if i.filename=='index.html' else zi.read(i))
r=ce.sign_pak(raw[:3],b'site',o.getvalue()); assert ce.verify_pak(r,b'site'); open('/home/claude/cart/inicio/sitio2.pak','wb').write(r); open('/tmp/hv/nuevo.html','w').write(h); print(len(raw),len(r))
