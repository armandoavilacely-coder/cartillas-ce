import pymupdf
d=pymupdf.open('/tmp/cce/ruta/v6.pdf')
S='https://www.concursosdelestado.com'
WA='https://wa.me/573166982472?text=Hola%2C%20vi%20la%20gu%C3%ADa%20del%20concurso%20docente'
GUIA=S+'/guias/ebook-concurso-docente'
TOP={2:GUIA,3:S+'/concursos/docentes-vacantes',4:S+'/concursos/docentes-fechas',5:S+'/concursos/docentes',6:S+'/concursos/docentes',
7:S+'/concursos/docentes-empleos',8:S+'/concursos/docentes-empleos',9:S+'/guias/ebook-soportes-docente',10:S+'/concursos/docentes-fechas',
11:S+'/guias/ebook-soportes-docente',12:S+'/guias/simulacro-docentes',13:S+'/guias/simulacro-docentes',14:S+'/guias/ebook-guia-estudio-docente',
15:S+'/acceso/?registro=1',16:S+'/'}
MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'; FD='/usr/share/fonts/opentype/inter/'
fm=pymupdf.Font(fontfile=MONO); fb=pymupdf.Font(fontfile=FD+'Inter-SemiBold.otf')
def hx(c): return ((c>>16)&255)/255,((c>>8)&255)/255,(c&255)/255
def uri(p,r,u): p.insert_link({'kind':pymupdf.LINK_URI,'from':pymupdf.Rect(r),'uri':u})
def goto(p,r,n): p.insert_link({'kind':pymupdf.LINK_GOTO,'from':pymupdf.Rect(r),'page':n-1,'to':pymupdf.Point(0,0),'zoom':0})
def fonts(p):
    p.insert_font(fontname='cemono',fontfile=MONO); p.insert_font(fontname='cesemi',fontfile=FD+'Inter-SemiBold.otf'); p.insert_font(fontname='cebold',fontfile=FD+'Inter-Bold.otf')
def lines(p):
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]): yield l,''.join(s['text'] for s in l['spans'])
for n in range(2,17):
    p=d[n-1]; fonts(p)
    L=list(lines(p))
    kick=min(L,key=lambda x:x[0]['bbox'][1])
    kc=hx(kick[0]['spans'][0]['color'])
    # header link
    t='Ver en la página →'; sz=8.4; w=fm.text_length(t,sz); x=545-w; y=kick[0]['spans'][0]['origin'][1]
    assert kick[0]['bbox'][2]<x-10,(n,kick[1],kick[0]['bbox'])
    p.insert_text((x,y),t,fontname='cemono',fontsize=sz,color=kc); uri(p,(x-3,y-10,545+3,y+4),TOP[n])
    # footer
    ft=[l for l,t in L if t.startswith('Concurso docente 2026 · Guía gratuita')][0]; uri(p,ft['bbox'],TOP[n])
    s0=ft['spans'][0]; t2='WhatsApp 316 698 2472'; w2=fm.text_length(t2,s0['size'])
    x2=525-w2; y2=s0['origin'][1]
    p.insert_text((x2,y2),t2,fontname='cemono',fontsize=s0['size'],color=(0.12,0.62,0.33)); uri(p,(x2-2,y2-9,525+2,y2+3),WA)
    goto(p,(533,812,550,828),2)
# page 2: map chips -> internal pages, contact block
p=d[1]
CH={'Cifras':3,'Fechas':4,'Pruebas':5,'Puntaje':6,'Empleos':7,'Elegir':8,'Antecedentes':9,'Inscripción':10,'Documentos':11,'Prueba':12,'Casos':13,'Plan':14,'Siguiente':15,'Quiénes':16}
chips=[dr['rect'] for dr in p.get_drawings() if 360<dr['rect'].y0<550 and dr['rect'].width>40 and dr.get('fill') and dr['fill'][0]>0.95]
for l,t in lines(p):
    if t in CH:
        c=[r for r in chips if r.contains(pymupdf.Point(l['bbox'][0]+2,l['bbox'][1]+3))][0]; goto(p,c,CH[t])
NAVY=hx(0x0e1a33); BLUE=(0.1176,0.3529,0.6588); SH=(0.0706,0.247,0.486); GREEN=(0.12,0.62,0.33); GSH=(0.07,0.45,0.23)
y0=606
p.insert_text((56,y0+12),'Concursos del Estado: escríbenos',fontname='cebold',fontsize=14,color=NAVY)
BT=[('WhatsApp 316 698 2472',WA,GREEN,GSH),('concursosdelestado.com',S+'/',BLUE,SH),('info@concursosdelestado.com','mailto:info@concursosdelestado.com',BLUE,SH),('Facebook: Concursos del Estado','https://www.facebook.com/concursosdelestado',BLUE,SH)]
for i,(t,u,c,sh) in enumerate(BT):
    x=56+(i%2)*246; y=y0+24+(i//2)*34; r=pymupdf.Rect(x,y,x+238,y+27)
    p.draw_rect(r+(0,2.6,0,2.6),color=None,fill=sh,radius=0.5); p.draw_rect(r,color=None,fill=c,radius=0.5)
    p.insert_text((x+14,y+17.6),t,fontname='cesemi',fontsize=11.5,color=(1,1,1)); uri(p,r,u)
t='Esta guía en la página: concursosdelestado.com/guias/ebook-concurso-docente'
p.insert_text((56,y0+112),t,fontname='cesemi',fontsize=10,color=BLUE); uri(p,(54,y0+102,56+fb.text_length(t,10)+2,y0+115),GUIA)
# cover
p=d[0]; fonts(p)
for l,t in lines(p):
    if t.strip()=='concursosdelestado.com': uri(p,l['bbox'],GUIA); yb=l['spans'][0]['origin'][1]
t='WhatsApp 316 698 2472  ·  info@concursosdelestado.com'
p.insert_text((48.2,yb+18),t,fontname='cesemi',fontsize=10,color=(0.79,0.84,0.93))
w1=fb.text_length('WhatsApp 316 698 2472',10); uri(p,(46,yb+8,48.2+w1+2,yb+21),WA)
x3=48.2+fb.text_length('WhatsApp 316 698 2472  ·  ',10); uri(p,(x3-1,yb+8,x3+fb.text_length('info@concursosdelestado.com',10)+2,yb+21),'mailto:info@concursosdelestado.com')
d.save('/tmp/cce/ruta/v6b.pdf',garbage=3,deflate=True); print('ok')
