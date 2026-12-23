import re,json,brotli,base64
from car_oficios import CON,SER
t=open('cartilla_t39.html',encoding='utf8').read()
def u(a,b,n=1):
    global t; assert t.count(a)==n,(t.count(a),a[:80]); t=t.replace(a,b)
# datos del nivel asistencial
m=re.search(r'(<script id="d-car-asi"[^>]*>)(.*?)(</script>)',t,re.S); a=m.group(2); i=a.find('({"')+1; X,e=json.JSONDecoder().raw_decode(a[i:])
k='"bloques":['; j=a.index(k,i)+len(k); add=','.join(json.dumps(b,ensure_ascii=False,separators=(',',':')).replace('</','<\\/') for b in(CON,SER))+','
b=a[:j]+add+a[j:]; Y=json.JSONDecoder().raw_decode(b[b.find('({"')+1:])[0]; assert Y['bloques'][:2]==[CON,SER] and Y['bloques'][2:]==X['bloques'] and Y['F']==X['F']
t=t[:m.start(2)]+b+t[m.end(2):]
# motor
rs=re.compile(r'(<script type="text/x-cartilla" id="s-car">)(.*?)(</script>)',re.S); rb=re.compile(r'(<script[^>]*id="br-car"[^>]*>)(.*?)(</script>)',re.S); s=rs.search(t).group(2)
def r(x,y):
    global s; assert s.count(x)==1,(s.count(x),x[:70]); s=s.replace(x,y)
r('vial:"🚗",','vial:"🚗",conductor:"🚙",servicios:"🧹",')
r('["conducción", ["vial"]]','["conducción", ["conductor", "vial"]]'); r('["servicios generales", ["sst"]]','["servicios generales", ["servicios", "sst"]]')
r('"Ofimática, gobierno digital y conducción.",["n-ofi","ofimatica","gobierno-digital","vial"]','"Ofimática, gobierno digital, conducción y servicios generales.",["conductor","vial","servicios","n-ofi","ofimatica","gobierno-digital"]')
A='246102 248564 248611 248641 249216 249233 249275 249766 249905 250028 250131 250372 250377 250571 250859 250917 250920 251119 251187 251286 251287 251290 253361 255250 255255'; M='246096 248357 248358 248370 250922'
g='const _prioC=prio;prio=function(id){'; r(g,'''/* Oficios: conductores y servicios generales */
const SGA=new Set("'''+A+'''".split(" ")),SGM=new Set("'''+M+'''".split(" "));
const _famS=famOf;famOf=c=>_famS(c).filter(f=>f[0]!=="servicios generales"||String(c.cod)!=="4103"||SGA.has(String(c.n)));
'''+g+'''if(id==="conductor"||id==="servicios"){const c=conv();if(!c)return "R";const cd=String(c.cod);if(id==="conductor")return cd==="4103"||famOf(c).some(f=>f[0]==="conducción")?"A":"R";return SGA.has(String(c.n))||["4064","4069"].includes(cd)?"A":(SGM.has(String(c.n))||["4103","4169","4167"].includes(cd))?"M":"R";}''')
r('const famOf=c=>','let famOf=c=>')
r('ids.some(id=>prio(id)==="A"&&id!=="comun")?1:0;','ids.some(id=>prio(id)==="A"&&(id==="conductor"||id==="servicios"))?2:ids.some(id=>prio(id)==="A"&&id!=="comun")?1:0;')
t=rs.sub(lambda q:q.group(1)+s+q.group(3),t,1); t=rb.sub(lambda q:q.group(1)+base64.b64encode(brotli.compress(s.encode(),quality=11)).decode()+q.group(3),t,1)
u('"car-asi":{n:"Asistencial",b:["prueba","comportamental",','"car-asi":{n:"Asistencial",b:["prueba","comportamental","conductor","servicios",')
u('window.CE_NUEVOS=Object.assign({','window.CE_NUEVOS=Object.assign({"conductor":"2026-12-23","servicios":"2026-12-23",')
tg='<script type="application/json" id="pub-data">'; t=re.sub(r'\n?<!--CE-PUB@\d+-->\s*$','',t); t+='\n<!--CE-PUB@%d-->'%len(t[:t.rfind(tg)].encode()); open('cartilla_t40.html','w',encoding='utf8').write(t); print('ok',len(t))
