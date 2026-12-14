import json,re,base64,brotli
HOY='2026-12-13'
t=open('/tmp/cce/gl/c_final3.html').read()
t=re.sub(r'\n?<!--CE-PUB@\d+-->\s*$','',t)
NQ=json.load(open('newq.json'))
dump=lambda x: json.dumps(x,ensure_ascii=False,separators=(',',':'))
added={};touched=set();fixmat=0
def clean(q): return {k:v for k,v in q.items() if k!='src'}
def addto(b,lv):
    global fixmat
    key=f'{lv}|{b["id"]}'
    for q in b.get('preguntas',[]):
        for i,x in enumerate(q['o']):
            if x.endswith(', porque así lo sugirieron varios colegas del área') and '=' in x:
                q['o'][i]=x.replace(', porque así lo sugirieron varios colegas del área',''); fixmat+=1
    if key not in NQ: return
    ex={q['q'] for q in b['preguntas']}
    mo=max([q.get('_o',0) for q in b['preguntas']] or [0])
    for q in NQ[key]:
        if q['q'] in ex: continue
        q=clean(q)
        if lv!='base': mo+=1; q['_o']=mo
        b['preguntas'].append(q); added[key]=added.get(key,0)+1
    b['nuevo']=HOY; touched.add(b['id'])
m=re.search(r'(<script id="d-doc">)(.*?)(</script>)',t,re.S); s=m.group(2)
D=json.loads(s[len('window.DOCDATA='):s.rstrip().rindex(';')]); assert 'window.DOCDATA='+dump(D)+';'==s
for b in D['bloques']: addto(b,'base')
t=t[:m.start(2)]+'window.DOCDATA='+dump(D)+';'+t[m.end(2):]
for lv in ['pri','sec','ori','dir']:
    m=re.search(r'(<script id="d-doc-%s">)(.*?)(</script>)'%lv,t,re.S); s=m.group(2)
    a=s.index('})(')+3; o,end=json.JSONDecoder().raw_decode(s[a:]); assert s[:a]+dump(o)+s[a+end:]==s
    for b in o['bloques']: addto(b,lv)
    t=t[:m.start(2)]+s[:a]+dump(o)+s[a+end:]+t[m.end(2):]
print('añadidas',sum(added.values()),added); print('mat corregida',fixmat)
assert sum(added.values())==140
k='window.CE_NUEVOS=Object.assign({'
i=t.index(k)+len(k); j=t.index('}',i); obj=json.loads('{'+t[i:j]+'}')
for bid in touched: obj[bid]=HOY
t=t[:i]+dump(obj)[1:-1]+t[j:]
assert '</script' not in dump(D).lower()
def span(i):
    m=re.search(r'<script[^>]*id="%s"[^>]*>(.*?)</script>'%i,t,re.S); return m.start(1),m.end(1),m.group(1)
for s_id,b_id in [('s-pgn','br-pgn'),('s-doc','br-doc'),('s-dian','br-dian'),('s-car','br-car')]:
    _,_,src=span(s_id); a,e,br=span(b_id)
    if brotli.decompress(base64.b64decode(br.strip())).decode()!=src:
        t=t[:a]+base64.b64encode(brotli.compress(src.encode(),quality=11)).decode()+t[e:]; print('regenerado',b_id)
k2='<script type="application/json" id="pub-data">'
off=len(t[:t.find(k2)].encode()); t=t+'\n<!--CE-PUB@%d-->'%off
assert t.encode()[off:off+len(k2.encode())]==k2.encode()
open('/tmp/cce/gl/c_final4.html','w').write(t); print('CE-PUB',off,'touched',sorted(touched))
