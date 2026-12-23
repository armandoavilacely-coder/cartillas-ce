import sys,io,re,zipfile; sys.path.insert(0,'/home/claude/cartillas-ce/herramientas/cifrado'); import ce
raw=open('/home/claude/cartillas-ce/sitio.pak','rb').read(); assert ce.verify_pak(raw,b'site'); zi=zipfile.ZipFile(io.BytesIO(raw[35:])); o=io.BytesIO(); D='/home/claude/cart/inicio/'; ch=[]
assert zi.read('index.html')==open('/tmp/hv/HEAD.html','rb').read(),'el inicio publicado cambio'
FT='<style>footer.cefoot p,footer.cefoot p b{color:#C9D4EC!important}</style></head>'
with zipfile.ZipFile(o,'w',zipfile.ZIP_DEFLATED) as zo:
    for i in zi.infolist():
        d=zi.read(i); e=d
        if i.filename=='index.html': e=open(D+'nuevo.html','rb').read()
        elif i.filename in('terminos.html','privacidad.html'): e=d.replace(b'</head>',FT.encode(),1)
        elif i.filename=='sitemap.xml': e=d.replace(b'</urlset>',b'<url><loc>https://www.concursosdelestado.com/quienes-somos</loc><lastmod>2026-12-23</lastmod></url></urlset>')
        if e!=d: ch.append(i.filename)
        zo.writestr(i,e)
    zo.writestr('quienes-somos.html',open(D+'quienes-somos.html','rb').read())
r=ce.sign_pak(raw[:3],b'site',o.getvalue()); assert ce.verify_pak(r,b'site'); open(D+'sitio.pak','wb').write(r); print(ch,len(raw),len(r))
