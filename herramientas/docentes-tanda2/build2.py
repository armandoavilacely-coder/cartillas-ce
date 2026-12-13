import json,re,base64,brotli,sys,random
sys.path.insert(0,'/tmp/cce/gl')
from d4 import D4
from d4b import R
import lec_entrevista as LE
HOY='2026-12-13'
L=json.load(open('q3.json')); REM=json.load(open('q3_rem.json'))
NEW={}
for i,v in D4.items(): NEW[(L[i]['b'],L[i]['q'])]=v
for i,v in R.items(): NEW[(REM[i]['b'],REM[i]['q'])]=v
t=open('c.html').read()
t=re.sub(r'\n?<!--CE-PUB@\d+-->\s*$','',t)
cnt={'n':0}; pos={0:0,1:0,2:0,3:0}
def fix(b):
    for q in b.get('preguntas',[]):
        if len(q['o'])!=3: continue
        k=(b['id'],q['q']); 
        if k not in NEW: raise SystemExit('missing '+str(k)[:120])
        nd=NEW[k]; a=q['a']
        TAILS=[', como se ha hecho en años anteriores en la institución',', porque así lo sugirieron varios colegas del área',', para cumplir a tiempo con lo que pide la coordinación',', según la costumbre que se mantiene en el colegio',', que es la salida más rápida en ese momento']
        ti=sum(map(ord,q['q']))%len(TAILS)
        while len(q['o'][a])>=max(len(x) for i,x in enumerate(q['o']) if i!=a) and len(nd)<=len(q['o'][a]):
            nd=nd.rstrip('.')+TAILS[ti%len(TAILS)]; ti+=1
            if len(nd)>400: break
        o=q['o']+[nd]
        rnd=random.Random(q['q'])
        perm=list(range(4)); rnd.shuffle(perm)   # newo[i]=o[perm[i]]
        newo=[o[perm[i]] for i in range(4)]
        q['o']=newo; q['a']=perm.index(a); cnt['n']+=1; pos[q['a']]+=1
# d-doc base
m=re.search(r'(<script id="d-doc">)(.*?)(</script>)',t,re.S); s=m.group(2)
D=json.loads(s[len('window.DOCDATA='):s.rstrip().rindex(';')])
assert 'window.DOCDATA='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';'==s
for b in D['bloques']: fix(b)
cc=[b for b in D['bloques'] if b['id']=='cc'][0]
if not any(l['t']==LE.L['t'] for l in cc['lecciones']):
    cc['lecciones'].append(LE.L); cc['preguntas']+= [dict(x) for x in LE.QS]; cc['nuevo']=HOY
out='window.DOCDATA='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';'
assert '</script' not in out.lower()
t=t[:m.start(2)]+out+t[m.end(2):]
# level scripts
for lv in ['pri','sec','ori','dir']:
    m=re.search(r'(<script id="d-doc-%s">)(.*?)(</script>)'%lv,t,re.S); s=m.group(2)
    a=s.index('})(')+3; obj,end=json.JSONDecoder().raw_decode(s[a:])
    def dump(x): return json.dumps(x,ensure_ascii=False,separators=(',',':'))
    assert s[:a]+dump(obj)+s[a+end:]==s, lv
    for b in obj['bloques']: fix(b)
    s2=s[:a]+dump(obj)+s[a+end:]
    t=t[:m.start(2)]+s2+t[m.end(2):]
print('preguntas 3->4:',cnt['n'],'posiciones',pos)
# CE_NUEVOS
k='window.CE_NUEVOS=Object.assign({'
i=t.index(k)+len(k); j=t.index('}',i); obj=json.loads('{'+t[i:j]+'}'); obj['cc']=HOY
t=t[:i]+json.dumps(obj,ensure_ascii=False,separators=(',',':'))[1:-1]+t[j:]
# br-* check
def span(i):
    m=re.search(r'<script[^>]*id="%s"[^>]*>(.*?)</script>'%i,t,re.S); return m.start(1),m.end(1),m.group(1)
for s_id,b_id in [('s-pgn','br-pgn'),('s-doc','br-doc'),('s-dian','br-dian'),('s-car','br-car')]:
    _,_,src=span(s_id); a,e,br=span(b_id)
    if brotli.decompress(base64.b64decode(br.strip())).decode()!=src:
        nbr=base64.b64encode(brotli.compress(src.encode(),quality=11)).decode(); t=t[:a]+nbr+t[e:]; print('regenerado',b_id)
k2='<script type="application/json" id="pub-data">'
off=len(t[:t.find(k2)].encode()); t=t+'\n<!--CE-PUB@%d-->'%off
assert t.encode()[off:off+len(k2.encode())]==k2.encode()
open('c_final2.html','w').write(t); print('CE-PUB',off)
