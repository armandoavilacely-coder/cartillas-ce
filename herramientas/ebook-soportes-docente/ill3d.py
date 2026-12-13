# -*- coding: utf-8 -*-
# Ilustraciones 3D (degradados, brillos, sombras y paneles translúcidos). Reemplaza icon() y cover_scene() de ill.py.
_C=[0]
def _uid():
    _C[0]+=1; return 'g%d'%_C[0]

def _grad(i,c1,c2,x2=0,y2=1):
    return '<linearGradient id="%s" x1="0" y1="0" x2="%s" y2="%s"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>'%(i,x2,y2,c1,c2)
def _rgrad(i,c1,c2):
    return '<radialGradient id="%s" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></radialGradient>'%(i,c1,c2)

PAL={'b':('#6FA8FF','#1E4FA8'),'t':('#7FF2E0','#0F9C8C'),'g':('#FFE08A','#D99A12'),'v':('#5FE39A','#0C7A43'),'r':('#FF8A97','#B32539'),'n':('#3A5A9A','#0B1B3F'),'w':('#FFFFFF','#DCE4F2'),'s':('#FFD9B8','#D9925F'),'p':('#C9B5FF','#6A48C9')}

def icon(kind,size=64):
    u=_uid();d=''
    for k,(a,b) in PAL.items(): d+=_grad(u+k,a,b)
    d+='<linearGradient id="%sgl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset=".55" stop-color="#fff" stop-opacity="0"/></linearGradient>'%u
    d+='<filter id="%sf" x="-30%%" y="-30%%" width="160%%" height="170%%"><feDropShadow dx="0" dy="2.4" stdDeviation="1.8" flood-color="#0B1B3F" flood-opacity=".32"/></filter>'%u
    F=lambda k:'url(#%s%s)'%(u,k)
    sh='<ellipse cx="32" cy="58" rx="20" ry="3.6" fill="#0B1B3F" opacity=".16"/>'
    G=lambda body:'<g filter="url(#%sf)">%s</g>'%(u,body)
    gl=lambda x,y,w,h,rx=4:'<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s"/>'%(x,y,w,h,rx,F('gl'))
    if kind=='libro':
        s=G('<path d="M8 16 c10 -5 18 -5 24 2 v36 c-6 -6 -14 -6 -24 -2z" fill="%s"/><path d="M56 16 c-10 -5 -18 -5 -24 2 v36 c6 -6 14 -6 24 -2z" fill="%s"/><path d="M8 52 c10 -4 18 -4 24 2 c6 -6 14 -6 24 -2 v4 c-10 -4 -18 -4 -24 2 c-6 -6 -14 -6 -24 -2z" fill="%s"/>'%(F('b'),F('t'),F('n')))+'<path d="M12 18 c7 -3 13 -3 18 1 v10 c-5 -3 -11 -3 -18 0z" fill="%s"/>'%F('gl')
    elif kind=='ruta':
        s='<path d="M10 52 c20 0 10 -22 26 -22 s10 -18 20 -18" stroke="%s" stroke-width="7" fill="none" stroke-linecap="round" opacity=".35"/>'%F('n')
        s+='<path d="M10 52 c20 0 10 -22 26 -22 s10 -18 20 -18" stroke="#fff" stroke-width="2.4" fill="none" stroke-dasharray="4 4" stroke-linecap="round"/>'
        s+=G('<circle cx="10" cy="52" r="7" fill="%s"/><path d="M50 4 c-7 0 -11 5 -11 10 c0 8 11 18 11 18 s11 -10 11 -18 c0 -5 -4 -10 -11 -10z" fill="%s"/><circle cx="50" cy="14" r="4" fill="#fff"/>'%(F('v'),F('r')))+gl(42,5,13,7,4)
    elif kind=='eval':
        s=G('<rect x="12" y="9" width="40" height="48" rx="6" fill="%s"/><rect x="23" y="4" width="18" height="10" rx="4" fill="%s"/>'%(F('w'),F('n')))
        s+=G('<circle cx="22" cy="26" r="5" fill="%s"/><circle cx="22" cy="42" r="5" fill="%s"/>'%(F('v'),F('v')))+'<path d="M19.5 26 l2 2 l3.5 -4 M19.5 42 l2 2 l3.5 -4" stroke="#fff" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
        s+='<rect x="31" y="24" width="15" height="4" rx="2" fill="%s"/><rect x="31" y="40" width="12" height="4" rx="2" fill="%s"/>'%(F('b'),F('b'))+gl(13,10,38,16,6)
    elif kind=='cargo':
        s=G('<rect x="6" y="40" width="52" height="15" rx="4" fill="%s"/>'%F('b'))+G('<rect x="13" y="26" width="38" height="15" rx="4" fill="%s"/>'%F('t'))+G('<rect x="21" y="12" width="22" height="15" rx="4" fill="%s"/>'%F('g'))
        s+=gl(7,41,50,6)+gl(14,27,36,6)+gl(22,13,20,6)
    elif kind=='ley':
        s=G('<rect x="29" y="12" width="6" height="40" rx="3" fill="%s"/><rect x="16" y="50" width="32" height="7" rx="3.5" fill="%s"/><rect x="9" y="19" width="46" height="5" rx="2.5" fill="%s"/>'%(F('n'),F('n'),F('n')))
        s+=G('<path d="M5 38 a9 5 0 0 0 18 0z" fill="%s"/><path d="M41 38 a9 5 0 0 0 18 0z" fill="%s"/><circle cx="32" cy="11" r="5" fill="%s"/>'%(F('g'),F('g'),F('g')))
        s+='<path d="M14 24 l-7 14 M14 24 l7 14 M50 24 l-7 14 M50 24 l7 14" stroke="#33415C" stroke-width="1.2"/>'
    elif kind=='lapiz':
        s=G('<path d="M12 50 l30 -30 l9 9 l-30 30 h-9z" fill="%s"/><path d="M42 20 l6 -6 l9 9 l-6 6z" fill="%s"/><path d="M12 50 v9 h9z" fill="%s"/>'%(F('g'),F('r'),F('s')))+'<path d="M15 47 l26 -26 l3 3 l-26 26z" fill="%s"/>'%F('gl')
    elif kind=='ped':
        s=G('<path d="M16 32 v12 c0 6 32 6 32 0 v-12 l-16 8z" fill="%s"/>'%F('b'))+G('<path d="M4 26 l28 -15 l28 15 l-28 15z" fill="%s"/>'%F('n'))+'<path d="M10 25 l22 -11 l22 11 l-22 4z" fill="%s"/>'%F('gl')
        s+='<path d="M54 28 v15" stroke="%s" stroke-width="2.6"/>'%F('g')+G('<circle cx="54" cy="46" r="4" fill="%s"/>'%F('g'))
    elif kind=='mente':
        s=G('<path d="M20 56 v-10 c-9 -5 -12 -14 -10 -22 c3 -12 15 -18 27 -16 c11 2 18 11 17 22 l5 8 h-6 v8 c0 4 -3 6 -7 6 h-6 v4z" fill="%s"/>'%F('p'))
        s+=G('<circle cx="34" cy="27" r="9" fill="%s"/>'%F('g'))+'<path d="M30 27 l3 3 l6 -6" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round"/>'+gl(14,10,30,14,7)
    elif kind=='num':
        s=G('<rect x="10" y="6" width="44" height="52" rx="7" fill="%s"/>'%F('n'))+'<rect x="16" y="12" width="32" height="13" rx="3" fill="%s"/><text x="45" y="22" font-family="PS" font-size="9" fill="#0B1B3F" text-anchor="end">3,95</text>'%F('t')
        for i in range(9):
            s+='<circle cx="%d" cy="%d" r="4" fill="%s"/>'%(20+12*(i%3),33+9*(i//3),F('g') if i==8 else F('w'))
        s+=gl(11,7,42,16,7)
    elif kind=='conv':
        s=G('<path d="M6 56 c0 -15 30 -15 30 0z" fill="%s"/><path d="M28 56 c0 -15 30 -15 30 0z" fill="%s"/>'%(F('b'),F('v')))+G('<circle cx="21" cy="25" r="10" fill="%s"/><circle cx="43" cy="25" r="10" fill="%s"/>'%(F('s'),F('s')))
        s+='<rect x="24" y="2" width="16" height="11" rx="4" fill="#fff" opacity=".85"/><path d="M29 13 l3 4 l3 -4" fill="#fff" opacity=".85"/>'
    else:
        return _icon_flat(kind,size)
    return '<svg viewBox="0 0 64 64" width="%d" height="%d" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><defs>%s</defs>%s%s</svg>'%(size,size,d,sh,s)

def _cert(x,y,rot,u,col,seal):
    return ('<g transform="translate(%s %s) rotate(%s)" filter="url(#%sf)">'
      '<rect x="0" y="0" width="150" height="104" rx="8" fill="url(#%sw)"/>'
      '<rect x="8" y="8" width="134" height="88" rx="5" fill="none" stroke="%s" stroke-width="2" opacity=".6"/>'
      '<rect x="22" y="20" width="80" height="7" rx="3.5" fill="#0B1B3F" opacity=".75"/>'
      '<rect x="22" y="36" width="104" height="5" rx="2.5" fill="#9AA8C4"/><rect x="22" y="48" width="90" height="5" rx="2.5" fill="#9AA8C4"/><rect x="22" y="60" width="70" height="5" rx="2.5" fill="#9AA8C4"/>'
      '<circle cx="120" cy="78" r="14" fill="url(#%s%s)"/><path d="M113 90 l-4 14 l11 -6 l11 6 l-4 -14" fill="url(#%s%s)"/>'
      '<rect x="2" y="2" width="146" height="40" rx="7" fill="url(#%sgl)"/></g>')%(x,y,rot,u,u,col,u,seal,u,seal,u)

def cover_scene():
    u=_uid();d=''
    for k,(a,b) in PAL.items(): d+=_grad(u+k,a,b)
    d+='<linearGradient id="%sgl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'%u
    d+='<linearGradient id="%sglass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".42"/><stop offset="1" stop-color="#fff" stop-opacity=".10"/></linearGradient>'%u
    d+='<linearGradient id="%sdesk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2E5BB8"/><stop offset="1" stop-color="#132E6E"/></linearGradient>'%u
    d+=_rgrad(u+'orb','#8CFFE9','#0E8F80')+_rgrad(u+'orb2','#FFE9A6','#D2900F')
    d+='<filter id="%sf" x="-20%%" y="-20%%" width="140%%" height="150%%"><feDropShadow dx="0" dy="8" stdDeviation="7" flood-color="#000" flood-opacity=".35"/></filter>'%u
    d+='<filter id="%sblur"><feGaussianBlur stdDeviation="14"/></filter>'%u
    F=lambda k:'url(#%s%s)'%(u,k)
    b=('<ellipse cx="270" cy="210" rx="250" ry="70" fill="#2DD4BF" opacity=".22" filter="url(#%sblur)"/>'%u)
    # plataforma isométrica
    b+='<path d="M60 220 L270 150 L480 220 L270 290z" fill="%s"/><path d="M60 220 L270 290 v14 L60 234z" fill="#0B1B3F"/><path d="M480 220 L270 290 v14 L480 234z" fill="#091634"/>'%F('desk')
    b+='<path d="M60 220 L270 150 L480 220" stroke="#fff" stroke-opacity=".35" stroke-width="2" fill="none"/>'
    # certificados apilados
    b+=_cert(150,96,-14,u,'#2A6FC4','b')+_cert(178,84,-6,u,'#12A05A','v')+_cert(206,74,3,u,'#D99A12','g')
    # birrete 3D
    b+='<g filter="url(#%sf)" transform="translate(372 92)"><path d="M-10 22 v14 c0 9 56 9 56 0 v-14 l-28 12z" fill="%s"/><path d="M-30 12 l48 -26 l48 26 l-48 26z" fill="%s"/><path d="M-20 11 l38 -20 l38 20 l-38 6z" fill="url(#%sgl)"/><path d="M58 14 v22" stroke="%s" stroke-width="3"/><circle cx="58" cy="40" r="5" fill="%s"/></g>'%(u,F('b'),F('n'),u,F('g'),F('g'))
    # tarjeta de vidrio con lista
    b+='<g transform="translate(36 40) rotate(-6)"><rect x="0" y="0" width="150" height="120" rx="16" fill="url(#%sglass)" stroke="#fff" stroke-opacity=".7" stroke-width="1.6"/>'%u
    for i in range(3):
        yy=26+i*30
        b+='<circle cx="24" cy="%d" r="9" fill="%s"/><path d="M19.5 %d l3 3 l6 -7" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round"/><rect x="42" y="%d" width="%d" height="7" rx="3.5" fill="#fff" opacity=".85"/>'%(yy,F('v'),yy,yy-4,88-i*14)
    b+='</g>'
    # orbes
    b+='<circle cx="470" cy="60" r="22" fill="%s" filter="url(#%sf)"/><ellipse cx="463" cy="51" rx="8" ry="5" fill="#fff" opacity=".6"/>'%(F('orb'),u)
    b+='<circle cx="120" cy="250" r="14" fill="%s" filter="url(#%sf)"/><ellipse cx="116" cy="244" rx="5" ry="3" fill="#fff" opacity=".6"/>'%(F('orb2'),u)
    b+='<circle cx="430" cy="170" r="10" fill="%s" opacity=".8"/>'%F('orb')
    return svg(520,280,'<defs>%s</defs>%s'%(d,b),vb='20 30 520 280')
