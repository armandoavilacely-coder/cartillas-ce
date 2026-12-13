import json,re,base64,brotli,sys
sys.path.insert(0,'/tmp/cce/gl'); import fuentes as FU
HOY='2026-12-13'
t=open('c.html').read(); FU.load_all(t)
t=re.sub(r'\n?<!--CE-PUB@\d+-->\s*$','',t)
dump=lambda x: json.dumps(x,ensure_ascii=False,separators=(',',':'))
done=[]
def fix(b):
    if b['id'] in FU.M: b['fuentes']=FU.fuentes_for(b['id']); done.append(b['id'])
m=re.search(r'(<script id="d-doc">)(.*?)(</script>)',t,re.S); s=m.group(2)
D=json.loads(s[len('window.DOCDATA='):s.rstrip().rindex(';')]); assert 'window.DOCDATA='+dump(D)+';'==s
for b in D['bloques']: fix(b)
t=t[:m.start(2)]+'window.DOCDATA='+dump(D)+';'+t[m.end(2):]
for lv in ['pri','sec','ori','dir']:
    m=re.search(r'(<script id="d-doc-%s">)(.*?)(</script>)'%lv,t,re.S); s=m.group(2)
    a=s.index('})(')+3; obj,end=json.JSONDecoder().raw_decode(s[a:]); assert s[:a]+dump(obj)+s[a+end:]==s
    for b in obj['bloques']: fix(b)
    t=t[:m.start(2)]+s[:a]+dump(obj)+s[a+end:]+t[m.end(2):]
print('bloques',len(done))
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
open('c_final3.html','w').write(t); print('CE-PUB',off)
