"""Logo nuevo en un solo SVG, letras en trazos. lockup(h,d): d=1 fondo oscuro, d='css' variables para modo oscuro."""
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as inst
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import itertools
f=TTFont('/home/claude/logo/pjs.ttf'); gs=f.getGlyphSet(); cm=f.getBestCmap(); U=f['head'].unitsPerEm; _i=itertools.count(1)
def _t(s,x,y,z):
    k=z/U; p=SVGPathPen(gs,ntos=lambda v:f'{v:.0f}')
    for c in s: g=gs[cm[ord(c)]]; g.draw(TransformPen(p,(k,0,0,-k,x,y))); x+=g.width*k-.035*z
    return p.getCommands(),x
A,xa=_t('Concursos',1030,690,390); E,xe=_t('del Estado',1030,1072,390); W=int(max(xa,xe)+16)
PAL={0:('#007CF0','#002D6E','#5B87C4','#fff','#002D6E','#0068D6'),1:('#4DA8FF','#fff','#BFE0FF','#0F3C92','#fff','#FFD63A')}
def icon(b,doc,fold,ln):
    return f'<path style="fill:{b};stroke:{b}" stroke-width="36" stroke-linejoin="round" d="M563 572 965 338l402 234z"/><path style="fill:{b}" d="M623 618h128a9 9 0 0 1 9 9v33a9 9 0 0 1-9 9h-26v286h98V669h-26a9 9 0 0 1-9-9v-33a9 9 0 0 1 9-9h128a9 9 0 0 1 9 9v33a9 9 0 0 1-9 9h-26v286h26a9 9 0 0 1 9 9v39H623a9 9 0 0 1-9-9v-30a9 9 0 0 1 9-9h26V669h-26a9 9 0 0 1-9-9v-33a9 9 0 0 1 9-9zM575 1020h359v24a22 22 0 0 0 22 22h172A174 174 0 0 0 1161 1108H547a9 9 0 0 1-9-9v-24a9 9 0 0 1 9-9h18v-36a10 10 0 0 1 10-10z"/><circle cx="965" cy="482" r="69" fill="#FFD63A"/><path style="fill:{doc}" d="M985 626h193a18 18 0 0 1 18 18v70a20 20 0 0 0 20 20h67a14 14 0 0 1 14 14v297H985a20 20 0 0 1-20-20V646a20 20 0 0 1 20-20z"/><path style="fill:{fold}" d="M1216 646l72 68h-62a10 10 0 0 1-10-10z"/><path style="fill:{ln}" d="M1018 741h152a19 19 0 0 1 0 38h-152a19 19 0 0 1 0-38zM1018 807h202a19 19 0 0 1 15 6A174 174 0 0 0 1171 845H1018a19 19 0 0 1 0-38zM1018 872h126A174 174 0 0 0 1121 910H1018a19 19 0 0 1 0-38zM1018 938h93A174 174 0 0 0 1106 976h-88a19 19 0 0 1 0-38z"/><circle cx="1280" cy="981" r="155" fill="#00C2BE"/><path d="M1190 975l47 58 126-124" fill="none" stroke="#fff" stroke-width="50"/>'
def pal(d): return tuple(f'var(--l{n},{c})' for n,c in enumerate(PAL[0])) if d=='css' else PAL[d]
DARK=';'.join(f'--l{n}:{c}' for n,c in enumerate(PAL[1]))
X0=532; OX=480  # el texto va a la derecha del edificio
def lockup(h,d=0,cls='lg',extra=''):
    b,doc,fo,ln,c1,c2=pal(d); w=W+OX-X0
    return f'<svg class="{cls}" xmlns="http://www.w3.org/2000/svg" viewBox="{X0} 314 {w} 828" height="{h}" width="{h*w/828:.0f}" {extra}aria-hidden="true" focusable="false">{icon(b,doc,fo,ln)}<g transform="translate({OX} 0)"><path style="fill:{c1}" d="{A}"/><path style="fill:{c2}" d="{E}"/></g></svg>'
def solo(h,d=0,cls='lg',extra='',w=None):
    b,doc,fo,ln,_,_=pal(d); return f'<svg class="{cls}" xmlns="http://www.w3.org/2000/svg" viewBox="{X0} 314 910 828" height="{h}" width="{w or round(h*910/828)}" {extra}aria-hidden="true" focusable="false">{icon(b,doc,fo,ln)}</svg>'
