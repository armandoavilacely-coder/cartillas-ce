import re
h=open('HEAD.html').read()
m=re.search(r'<style id="azul">(.*?)</style>',h,re.S); az=m.group(1)
n=re.sub(r'(?m)html body( \.sbl)',r'html[data-theme="dark"] body\1',az)
luz='''
/* modo claro (23-dic-2026): las franjas pasan de azul, verde y morado oscuros a tonos claros */
html[data-theme="light"] body .sbl{background:linear-gradient(135deg,#EAF3FF,#D9E9FF)!important;border:0!important;--line:#C3D6F2;--muted:#44546F}
html[data-theme="light"] body .sbl.v2{background:linear-gradient(135deg,#E9F9F5,#D3F1EA)!important;--line:#B5DED5}
html[data-theme="light"] body .sbl.v3{background:linear-gradient(135deg,#F1F0FF,#E2E1FC)!important;--line:#CBC8F2}
html[data-theme="light"] body .sbl a.gc,html[data-theme="light"] body .sbl .fxf{background:#fff}
html[data-theme="light"] body .ebb{background:linear-gradient(135deg,#FFF6DC,#FFE9AE);color:#0B1B3F}
html[data-theme="light"] body .ebb span{color:#44546F}
html[data-theme="light"] body .ebb a{background:#0B1B3F;color:#fff}
html[data-theme="light"] body .ebb a.b2{background:#fff;color:#0B1B3F;border-color:#0B1B3F}
html[data-theme="light"] body .sbl :is(a:not([class*=btn]),.eyebrow,a.gc i){--ac2:#075E54}
html[data-theme="light"] body .sbl.v2 a:not([class*=btn]):not(.gc){color:#075E54!important}
html[data-theme="light"] body .fxf .fxe{color:color-mix(in srgb,var(--k) 62%,#0B1B3F)!important}
html[data-theme="dark"] body .sbl .fxf .fxe{color:#D5E0F5!important}
'''
h=h[:m.start(1)]+n+luz+h[m.end(1):]
open('claro.html','w').write(h); print(az)
