import json,re,base64,brotli,sys
sys.path.insert(0,'/tmp/cce/gl')
HOY='2026-12-13'
t=open('c.html').read()
t=re.sub(r'\n?<!--CE-PUB@\d+-->\s*$','',t)
# --- d-doc
m=re.search(r'(<script id="d-doc">)(.*?)(</script>)',t,re.S)
s=m.group(2); D=json.loads(s[len('window.DOCDATA='):s.rstrip().rindex(';')])
assert 'window.DOCDATA='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';'==s
# glosario
from glos import G
Q=json.load(open('normas.json'))
bl={b['id']:b for b in D['bloques']}
ng=0
for bid,tt,d,ref,seg in G:
    c='';n=''
    if ref.startswith('REF:'): c=ref[4:]
    elif ref.startswith('LIT:'): c,n=ref[4:].split('|',1); n='“'+n+'”'
    elif ref:
        v=Q[ref]; c=ref
        if seg is None: n=v
        else:
            parts=v.split('<br>'); p=parts[seg] if isinstance(seg,int) else [x for x in parts if seg in x][0]
            n='“'+p.strip().strip('“”"').strip()+'”'
    b=bl[bid]; b.setdefault('conceptos',[])
    if any(x['t']==tt for x in b['conceptos']): continue
    b['conceptos'].append({"t":tt,"d":d,"c":c,"n":n}); ng+=1
# banco
lec=bl['lectura']; new=json.load(open('banco_q.json')); have={q['q'] for q in lec['preguntas']}
nb=0
for q in new:
    if q['q'] in have: continue
    q=dict(q); q.pop('nuevo',None); lec['preguntas'].append(q); nb+=1
lec['nuevo']=HOY
out='window.DOCDATA='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';'
assert '</script' not in out.lower()
t=t[:m.start(2)]+out+t[m.end(2):]
print('glosario',ng,'banco',nb)
# --- CE_NUEVOS
k='window.CE_NUEVOS=Object.assign({'
assert t.count(k)==1
i=t.index(k)+len(k); j=t.index('}',i); obj=json.loads('{'+t[i:j]+'}')
for x in ['lectura','prueba','nor-conv','nor-1278','cc']: obj[x]=HOY
t=t[:i]+json.dumps(obj,ensure_ascii=False,separators=(',',':'))[1:-1]+t[j:]
# --- br-pgn regenerado desde s-pgn
def span(i):
    m=re.search(r'<script[^>]*id="%s"[^>]*>(.*?)</script>'%i,t,re.S); return m.start(1),m.end(1),m.group(1)
for s_id,b_id in [('s-pgn','br-pgn'),('s-doc','br-doc'),('s-dian','br-dian'),('s-car','br-car')]:
    _,_,src=span(s_id); a,e,br=span(b_id)
    if brotli.decompress(base64.b64decode(br.strip())).decode()!=src:
        nbr=base64.b64encode(brotli.compress(src.encode(),quality=11)).decode()
        assert brotli.decompress(base64.b64decode(nbr)).decode()==src
        t=t[:a]+nbr+t[e:]; print('regenerado',b_id)
# --- CE-PUB
k2='<script type="application/json" id="pub-data">'
off=len(t[:t.find(k2)].encode()); t=t+'\n<!--CE-PUB@%d-->'%off
open('c_final.html','w').write(t); print('CE-PUB',off,len(t))
