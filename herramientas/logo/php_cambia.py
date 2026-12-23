import sys,re; sys.path.insert(0,'/home/claude/logo'); import lk,sitio
def r1(d,a,b,rx=False):
    n=len(re.findall(a,d,re.S)) if rx else d.count(a); assert n==1,(n,a[:80]); return re.sub(a,lambda m:b,d,flags=re.S) if rx else d.replace(a,b)
def php(n,d):
    if n=='acceso/index.php': return r1(d,r'<span class="lgm"><svg viewBox="0 0 64 60".{100,1300}?</svg></span><b style="font:inherit">Concursos <span>del Estado</span></b>',lk.lockup(46,1),True)
    if n=='admin/index.php': return r1(d,r'<div class="lgo"><span class="lgm"><svg.{100,1300}?</svg></span><span>Concursos del Estado</span></div>','<style>@media(prefers-color-scheme:dark){:root{'+lk.DARK+'}}</style><div class="lgo">'+lk.lockup(52,'css')+'</div>',True)
    if n=='acceso/lib.php':
        d,_,b=sitio.cambia(d,'css'); assert b==1; return r1(d,'.rail .lg{width:44px;height:44px;',':root[data-theme="dark"],html.dark{'+lk.DARK+'}.rail .lg{width:46px;height:42px;')
    if n=='_correo.php': return r1(d,r'''      \. '<td valign="middle" style="padding-right:12px"><img src="' \. \$site \. '/og-logo-firma\.png".{20,300}?del Estado</span></td></tr></table></td></tr>\'''','''      . '<td valign="middle"><img src="' . $site . '/og-logo-correo.png" width="202" height="57" alt="Concursos del Estado" style="display:block;border:0;font:700 20px/1.1 Arial,sans-serif;color:#ffffff"></td></tr></table></td></tr>\'''',True)
    return d
