import re,brotli,base64
t=open('cartilla_t41.html',encoding='utf8').read()
F='x=>x.o[x.a].length<=Math.max(...x.o.filter((_,i)=>i!==x.a).map(s=>String(s).length))'
def edit(i,subs):
    global t
    rs=re.compile(r'(<script type="text/x-cartilla" id="s-%s">)(.*?)(</script>)'%i,re.S); m=rs.search(t); z=m.group(2)
    for a,b in subs: assert z.count(a)==1,(i,z.count(a),a); z=z.replace(a,b)
    t=t[:m.start(2)]+z+t[m.end(2):]
    rb=re.compile(r'(<script[^>]*id="br-%s"[^>]*>)(.*?)(</script>)'%i,re.S); m2=rb.search(t)
    if m2:
        assert brotli.decompress(base64.b64decode(m2.group(2))).decode()==m.group(2),i
        t=t[:m2.start(2)]+base64.b64encode(brotli.compress(z.encode(),quality=10)).decode()+t[m2.end(2):]
    print(i,'ok',bool(m2),flush=True)
for i in('pgn','dian'): edit(i,[('B=B.concat(caseItems(id),fichaItems(id,UXF()),UXEXTRA(id));','B=B.filter('+F+').concat(caseItems(id),UXEXTRA(id));if(B.length<5)B=B.concat(fichaItems(id,UXF()));')])
for i in('doc','ese'): edit(i,[('let B=glosItems(id).concat(','let B=glosItems(id).filter('+F+').concat('),('e:p.e})),fichaItems(id));','e:p.e})));if(B.length<5)B=B.concat(fichaItems(id));')])
tg='<script type="application/json" id="pub-data">'; t=re.sub(r'\n?<!--CE-PUB@\d+-->\s*$','',t); t+='\n<!--CE-PUB@%d-->'%len(t[:t.rfind(tg)].encode()); open('cartilla_t42.html','w',encoding='utf8').write(t); print(len(t))
