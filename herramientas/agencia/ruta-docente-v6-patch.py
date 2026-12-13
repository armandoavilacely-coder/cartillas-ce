import pymupdf
SRC='/tmp/cce/ruta/v5.pdf'; OUT='/tmp/cce/ruta/v6.pdf'
d=pymupdf.open(SRC)
FD='/usr/share/fonts/opentype/inter/'
FONTS={'reg':FD+'Inter-Regular.otf','semi':FD+'Inter-SemiBold.otf','bold':FD+'Inter-Bold.otf','mono':'/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'}
FO={k:pymupdf.Font(fontfile=v) for k,v in FONTS.items()}
def hx(c): c=int(c,16) if isinstance(c,str) else c; return ((c>>16)&255)/255,((c>>8)&255)/255,(c&255)/255
pix={}
def bg(pn,x,y):
    if pn not in pix: pix[pn]=d[pn].get_pixmap(dpi=72)
    return tuple(v/255 for v in pix[pn].pixel(int(x),int(y))[:3])
def line(pn,text_contains):
    for b in d[pn].get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            t=''.join(s['text'] for s in l['spans'])
            if text_contains in t: return l,t
    raise SystemExit('no line %r p%d'%(text_contains,pn+1))
OPS={}  # pn -> list of (rect, fill, inserts)
def wipe(pn,rect,fill=None):
    if fill is None: fill=bg(pn,rect.x0-2,rect.y0+1)
    OPS.setdefault(pn,{'red':[],'ins':[]})['red'].append((rect,fill))
def put(pn,x,baseline,text,font,size,color):
    OPS.setdefault(pn,{'red':[],'ins':[]})['ins'].append((x,baseline,text,font,size,color))
def repl(pn,old,new,font,dx=0):
    l,t=line(pn,old); s=l['spans'][0]; bb=pymupdf.Rect(l['bbox'])
    wipe(pn,pymupdf.Rect(bb.x0-0.5,bb.y0,bb.x1+1,bb.y1))
    base=s['origin'][1]; txt=t.replace(old,new) if old in t else new
    w=FO[font].text_length(txt,s['size'])
    put(pn,bb.x0+dx,base,txt,font,s['size'],hx(s['color'])); return w,bb
# Page 1, 2, 16: dates
print(repl(0,'6 de noviembre de 2026','13 de diciembre de 2026','reg'))
print(repl(1,'6 de noviembre de 2026','13 de diciembre de 2026','semi'))
print(repl(15,'6 de noviembre de 2026','13 de diciembre de 2026','reg'))
# Page 12
print(repl(11,'que sabes, no cuánto recuerdas. Tiene cinco componentes.','que sabes. Tiene cuatro componentes; el cuarto va en dos partes.','reg'))
print(repl(11,'numeral 2.2.','numeral 2.1.','reg'))
# Page 16 card
for i,(o,n) in enumerate([('Hoy hay cartillas para DIAN,','Hoy hay cartillas para'),('Procuraduría, CAR y','Procuraduría, CAR, ESE 2 y')]):
    print(repl(15,o,n,'reg'))
# Page 4 timeline
P=3
print(repl(P,'Las fechas del tablero de la CNSC, consultado el 6 de noviembre de 2026.','Tablero de la CNSC y Resolución 11673, revisados el 13 de diciembre de 2026.','reg'))
print(repl(P,'Programada','Realizada','mono',dx=5.3))
print(repl(P,'Oct 2026','21 oct 2026','semi'))
print(repl(P,'Suscripción de los acuerdos','Publicación de los 82 acuerdos y del anexo técnico','reg'))
for y,(new,dx) in {279.8:('Realizada',10.6),351.1:('En curso',15.9),392.3:('Abiertas',15.9),434.3:('Por anunciar',0)}.items():
    for b in d[P].get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            if abs(l['bbox'][1]-y)<0.5 and 'Por realizar' in ''.join(s['text'] for s in l['spans']):
                bb=pymupdf.Rect(l['bbox']); s=l['spans'][0]; wipe(P,pymupdf.Rect(bb.x0-1,bb.y0,bb.x1+1,bb.y1))
                w=FO['mono'].text_length(new,s['size']); put(P,bb.x1-w,s['origin'][1],new,'mono',s['size'],hx(s['color']))
print(repl(P,'Nov 2026 y ene 2027','Nov 2026 a ene 2027','semi'))
print(repl(P,'3.ª semana de nov y dic 2026','23 nov 2026 a 15 ene 2027','semi'))
print(repl(P,'Inscripciones: vacantes CON reserva (discapacidad)','Inscripciones: vacantes CON reserva (Res. 11673)','reg'))
print(repl(P,'Feb 2027','Feb 2027 (preliminar)','semi'))
print(repl(P,'Inscripciones: vacantes SIN reserva','Inscripciones: vacantes SIN reserva · sin fecha oficial','reg'))
print(repl(P,'ESTÁS AQUÍ · 6 de noviembre de 2026','ESTÁS AQUÍ · 13 de diciembre de 2026','bold'))
# apply
for pn,o in OPS.items():
    pg=d[pn]
    for r,f in o['red']: pg.add_redact_annot(r,fill=f)
    pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
    for k,v in FONTS.items(): pg.insert_font(fontname='ce'+k,fontfile=v)
    for x,y,t,f,s,c in o['ins']: pg.insert_text((x,y),t,fontname='ce'+f,fontsize=s,color=c)
# page 4: dots 3 and 4 teal
TEAL=(0.0549,0.5412,0.549)
pg=d[P]
for y0 in (238.1,280.1):
    r=pymupdf.Rect(52.9,y0,67.9,y0+15); 
    pg.draw_oval(r,color=(1,1,1),fill=TEAL,width=2.25)
d.save(OUT,garbage=3,deflate=True); print('ok')
