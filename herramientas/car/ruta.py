import json; from fam import *
K=list(R); NM={'almacen e inventarios':'almacén e inventarios','calidad y mipg':'calidad y MIPG','visitas y control':'visitas técnicas y control','apoyo de oficina':'apoyo de oficina','archivo y documentos':'archivo y documentos','bosques, flora y fauna':'bosques, flora y fauna','agua':'agua y cuencas','sig y cartografia':'cartografía y SIG','educacion y participacion':'educación y participación','planeacion y proyectos':'planeación y proyectos','atencion al ciudadano':'atención al ciudadano','juridica':'asuntos jurídicos','contratacion':'contratación','conduccion':'conducción','sst':'seguridad y salud en el trabajo','riesgo y clima':'riesgo y cambio climático','licencias y permisos':'licencias y permisos','sancionatorio ambiental':'sancionatorio ambiental','disciplinario':'asuntos disciplinarios'}
SZ={'ambiental':13,'ambiental-fondo':10,'biodiversidad':9,'residuos-aire':15,'riesgo-clima':6,'participacion':4,'educacion-ambiental':2,'n-estado':19,'n-jur':26,'disciplinario':3,'transparencia':3,'contratacion':8,'n-fin':16,'mipg':7,'n-gestion':15,'planeacion':3,'control-interno':3,'talento-humano':3,'sst':4,'n-ciudadano':32,'documental':5,'n-ofi':27,'ofimatica':4,'gobierno-digital':2,'vial':2}
def sel(n):
    if n in('250293','250301'): return ['riesgo y clima','visitas y control','apoyo de oficina']
    nv=O[n]['den'][0]; f=fam(n)
    if nv=='Profesional': f.pop('apoyo de oficina',None)
    if nv!='Asistencial': f.pop('servicios generales',None)
    if O[n]['den'][2]=='4103': f['conduccion']=9
    for u in(3,2,1):
        s=sorted([k for k in f if f[k]>=u],key=lambda k:-f[k])
        if s and (u==1 or sum(SZ.get(c,0) for c in {c for k in s[:6] for c in R[k][1]})>=9): return s[:6]
    if n not in('249798','250294','261425'): return []
    return {'249798':['comunicaciones','planeacion y proyectos'],'250294':['apoyo de oficina','visitas y control'],'261425':['apoyo de oficina','archivo y documentos']}[n]
M={n:sum(1<<K.index(k) for k in sel(n)) for n in O}
print('vacios',[ (n,O[n]['den'][1],TX[n]['p'][:120]) for n in O if not M[n]][:10],sum(not v for v in M.values()), len(K))
def b36(x):
    s=''
    while x: s='0123456789abcdefghijklmnopqrstuvwxyz'[x%36]+s; x//=36
    return s or '0'
prev=0; out=[]
for n in sorted(M,key=int): out.append(f'{b36(int(n)-prev)}.{b36(M[n])}'); prev=int(n)
js='/* Areas de cada empleo segun el proposito y las funciones de su manual */\nconst CFAM='+json.dumps([[NM.get(k,k),R[k][1]] for k in K],ensure_ascii=False)+';\nconst CFND="'+' '.join(out)+'";let CFNM=null;\nconst famOf=c=>{if(!CFNM){CFNM={};let u=0;CFND.split(" ").forEach(x=>{const q=x.split(".");u+=parseInt(q[0],36);CFNM[u]=parseInt(q[1],36);});}const m=CFNM[c.n]||0;return CFAM.filter((f,i)=>Math.floor(m/Math.pow(2,i))%2===1);};\nconst _prioC=prio;prio=function(id){const r=_prioC(id);if(r==="A")return r;const c=conv();if(id==="n-fin"&&c&&c.niv==="Asistencial"&&!famOf(c).some(f=>f[1].includes(id)))return "R";return c&&famOf(c).some(f=>f[1].includes(id))?"A":r;};\n'
json.dump(M,open('M.json','w')); open('/home/claude/cart/car_ruta.js','w').write(js); print(len(js))
import random; random.seed(4)
for n in ['246055']+random.sample(list(O),16): print(n,O[n]['den'][1],'|',TX[n]['p'][:230].replace('\n',' '),'=>',{k:fam(n)[k] for k in sel(n) if k in fam(n)})
