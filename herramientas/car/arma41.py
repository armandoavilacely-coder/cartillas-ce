import re,json; from opc import *; from edit256 import E as ED
P=json.load(open('pend.json')); MAP={}; bad=[]
for i,(k,o,a) in enumerate(P):
    e=ED[i]; o=list(o)
    for x in (e if isinstance(e,list) else [e]):
        if isinstance(x,str): o[a]=x
        else: o[[j for j in range(len(o)) if j!=a][x[0]]]=x[1]
    if larga(o,a): bad.append((i,o[a],max((x for j,x in enumerate(o) if j!=a),key=len)))
    MAP[(k[0],k[1],k[2],tuple(k[3]))]=(o,a)
t,R=carga(); n3=0; tot=0; EX=[]
for l in('asi','tec','pro'):
    m=re.search(r'(<script id="d-car-%s"[^>]*>)(.*?)(</script>)'%l,t,re.S); s=m.group(2); i=s.find('({"')+1; X,_=json.JSONDecoder().raw_decode(s[i:]); 
    for b in X['bloques']+X['nuc']:
        for q in b.get('preguntas',b.get('Q',[])):
            k=(b['id'],q['q'],q.get('caso',''),tuple(q['o'])); o,a=MAP.get(k) or tres(q)
            if o==q['o'] and a==q['a']: continue
            v='"o":'+json.dumps(q['o'],ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+',"a":%d'%q['a']; w='"o":'+json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+',"a":%d'%a
            c=s.count(v); 
            if not c:
                if s.count(w): continue
                EX.append((l,k[0],k[1])); continue
            s=s.replace(v,w); tot+=1
    t=t[:m.start(2)]+s+t[m.end(2):]
print('sin acortar',len(bad)); [print(b) for b in bad]; print('cambios',tot,'no hallados',len(EX),EX[:5])
import brotli,base64
rs=re.compile(r'(<script type="text/x-cartilla" id="s-car">)(.*?)(</script>)',re.S); rb=re.compile(r'(<script[^>]*id="br-car"[^>]*>)(.*?)(</script>)',re.S); z=rs.search(t).group(2)
def r(x,y,n=1):
    global z; assert z.count(x)==n,(z.count(x),x[:60]); z=z.replace(x,y)
r('let B=glosItems(id).concat(','let B=glosItems(id).filter(x=>x.o[x.a].length<=Math.max(...x.o.filter((_,i)=>i!==x.a).map(s=>s.length))).concat('); r('e:p.e})),fichaItems(id));','e:p.e})));'); r('10 preguntas al azar de un banco de ${B.length} sobre este capítulo. Cada intento trae preguntas distintas.','${B.length>10?"10 preguntas al azar de un banco de "+B.length+" sobre este capítulo. Cada intento trae preguntas distintas.":B.length+" preguntas sobre este capítulo, con la razón de cada respuesta."}'); r('10 preguntas al azar de un banco de ${n} sobre este capítulo.','${n>10?"10 preguntas al azar de un banco de "+n:n+" preguntas"} sobre este capítulo.')
t=rs.sub(lambda q:q.group(1)+z+q.group(3),t,1); t=rb.sub(lambda q:q.group(1)+base64.b64encode(brotli.compress(z.encode(),quality=11)).decode()+q.group(3),t,1)
tg='<script type="application/json" id="pub-data">'; t=re.sub(r'\n?<!--CE-PUB@\d+-->\s*$','',t); t+='\n<!--CE-PUB@%d-->'%len(t[:t.rfind(tg)].encode()); open('cartilla_t41.html','w',encoding='utf8').write(t)
_,R=carga('cartilla_t41.html'); print('letras',[q['e'][:160] for q in R.values() if re.search(r'opci[oó]n(es)? [A-D]\b|literal [ABCD]\)|\(la [ABCD]\)',q['e'])][:8]); print(len(R),'largas',sum(larga(q['o'],q['a']) for q in R.values()),'con !=3',sum(len(q['o'])!=3 for q in R.values()),'repetidas',sum(len(set(q['o']))!=len(q['o']) for q in R.values()))
