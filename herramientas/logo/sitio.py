import sys,re; sys.path.insert(0,'/home/claude/logo'); import lk
R=lk.lockup(50,'css').split('viewBox="532 314 ')[1].split(' ')[0]; ratio=int(R)/828
OLD=re.compile(r'(<svg[^>]{0,200}?)viewBox="0 0 64 60"([^>]{0,200}>)<path d="M3 25 32 6l29 19v4H3z".{100,1200}?</svg>',re.S)
inner=lambda d:lk.solo(10,d).split('>',1)[1]
ST='<style>:root[data-theme="dark"],html.dark{'+lk.DARK+'}header.cehd .cebrand svg.lgn{--h:clamp(35px,10.6vw,50px);height:var(--h)!important;width:calc(var(--h)*%.3f)!important}header.cehd .cebrand:hover svg.lgn{transform:none}@media(min-width:641px) and (max-width:1100px){header.cehd .cebrand svg.lgn{--h:44px}}</style>'%ratio
LK=lk.lockup(50,'css','lg lgn')
HEAD=re.compile(r'(<a class="cebrand" href="/" aria-label="Concursos del Estado, inicio">)<svg.{100,1300}?</svg><span class="lgt"><b>CONCURSOS</b><em>DEL ESTADO</em></span></a>',re.S)
def cambia(d,pal=0):
    d,a=HEAD.subn(lambda m:ST+m.group(1)+LK+'</a>',d)
    d,b=OLD.subn(lambda m:m.group(1)+'viewBox="532 314 910 828"'+m.group(2)+inner(pal),d)
    return d,a,b
