import re,brotli,base64,json,sys
sys.path.insert(0,'.'); from aplica import datos,J
from leyes44 import SUBS
B='../cartilla_t42.html'; S='../cartilla_t44.html'
t=open(B,encoding='utf8').read()
def hs(s):
    x=5381; b=s.encode('utf-16-le')
    for i in range(0,len(b),2): x=(x*33+b[i]+256*b[i+1])&0xffffffff
    return '%x'%x
N={}
for n,c,x,caso,qs in datos(): N[hs(x)]=[caso,{hs(q):[o,e] for q,o,e,a in qs}]
MOD='''

/* --- pgn_casos_2027.js --- */
/* Casos reescritos: enunciados con datos que distraen, opciones creíbles y correcta nunca más larga. p.c0 guarda el texto anterior para los quiz por lección. */
(function(){try{
const N=%s;
const hz=s=>{let x=5381;for(let i=0;i<s.length;i++)x=((x<<5)+x+s.charCodeAt(i))>>>0;return x.toString(16);};
const op=(it,u)=>{const a=it.a%%3,r=u[0].slice(1);r.splice(a,0,u[0][0]);it.o=r;it.a=a;it.e=u[1];};let n=0;
PCASOS.forEach(c=>{const v=N[hz(String(c.c))];if(!v)return;(c.i||[]).forEach(it=>{const u=v[1][hz(it.q)];if(u)op(it,u);});c.c0=c.c;c.c=v[0];});
PJS.forEach(p=>{const v=N[hz(String(p.caso))];if(!v)return;const u=v[1][hz(p.q)];if(u){op(p,u);n++;}p.c0=p.caso;p.caso=v[0];});
window.__pgnCasos=n;}catch(e){window.__pgnCasos=String(e);}})();
'''%J(N).replace('</','<\\/')
def edit(i,subs,add=''):
    global t
    m=re.search(r'(<script type="text/x-cartilla" id="s-%s">)(.*?)(</script>)'%i,t,re.S); z=m.group(2)
    for a,b in subs: assert z.count(a)==1,(z.count(a),a); z=z.replace(a,b)
    z=z.rstrip('\n')+add
    t=t[:m.start(2)]+z+t[m.end(2):]
    m2=re.search(r'(<script[^>]*id="br-%s"[^>]*>)(.*?)(</script>)'%i,t,re.S)
    assert brotli.decompress(base64.b64decode(m2.group(2))).decode()==m.group(2)
    t=t[:m2.start(2)]+base64.b64encode(brotli.compress(z.encode(),quality=10)).decode()+t[m2.end(2):]
edit('pgn',[('HM[hs(p.caso+"|"+p.q)]=p;','HM[hs((p.c0||p.caso)+"|"+p.q)]=p;')]+SUBS,MOD)
tg='<script type="application/json" id="pub-data">'; t=re.sub(r'\n?<!--CE-PUB@\d+-->\s*$','',t); t+='\n<!--CE-PUB@%d-->'%len(t[:t.rfind(tg)].encode()); open(S,'w',encoding='utf8').write(t); print(len(t),len(N),len(MOD))
