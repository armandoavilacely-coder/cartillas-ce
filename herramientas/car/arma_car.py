import re,brotli,base64
t=open('cartilla_t37.html',encoding='utf8').read()
rs=re.compile(r'(<script type="text/x-cartilla" id="s-car">)(.*?)(</script>)',re.S); rb=re.compile(r'(<script[^>]*id="br-car"[^>]*>)(.*?)(</script>)',re.S)
old=rs.search(t).group(2); print(rb.search(t).group(1)); assert brotli.decompress(base64.b64decode(rb.search(t).group(2))).decode()==old
j=old.find('window.CARRUN=function(){V=$("#view")'); new=old[:j]+open('car_ruta.js').read()+open('car_nuc.js').read()+old[j:]
import json
g=[x for x in json.load(open('/tmp/carN.json'))['tec']['nuc'] if x['id']=='n-fin'][0]; gj=json.dumps(g,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
m=re.search(r'<script id="d-car-asi"[^>]*>(.*?)</script>',t,re.S); a=m.group(1); k=a.index('"nuc":[')+7; b=a[:k]+gj+','+a[k:]
X=json.JSONDecoder().raw_decode(b[b.find('({"')+1:])[0]; Y=json.JSONDecoder().raw_decode(a[a.find('({"')+1:])[0]; assert [q['id'] for q in X['nuc']][1:]==[q['id'] for q in Y['nuc']] and X['nuc'][0]==g and X['F']==Y['F'] and X['bloques']==Y['bloques']
t=t[:m.start(1)]+b+t[m.end(1):]
o='"n-ofi","n-gestion","sst","vial","educacion-ambiental","gobierno-digital"]}'; i=t.index('"car-asi":{n:"Asistencial",b:['); k=t.index(o,i); assert k-i<260; t=t[:k]+o.replace('"gobierno-digital"]','"gobierno-digital","n-fin"]')+t[k+len(o):]
n=rs.sub(lambda m:m.group(1)+new+m.group(3),t,1); n=rb.sub(lambda m:m.group(1)+base64.b64encode(brotli.compress(new.encode(),quality=11)).decode()+m.group(3),n,1)
assert brotli.decompress(base64.b64decode(rb.search(n).group(2))).decode()==rs.search(n).group(2)
tg='<script type="application/json" id="pub-data">'; n=re.sub(r'\n?<!--CE-PUB@\d+-->\s*$','',n); n+='\n<!--CE-PUB@%d-->'%len(n[:n.rfind(tg)].encode()); open('cartilla_t38.html','w',encoding='utf8').write(n); print('ok',len(new)-len(old))
