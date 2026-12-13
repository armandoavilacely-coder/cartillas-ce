import json,re,random
d=json.load(open('/tmp/cce/doc/vol/b1.json'))
T=d['texts'];I={it['n']:it for it in d['items']}
# correcciones
I[24]['o'][3]="$8.800.000, correspondientes a los doscientos veinte metros cuadrados que quedan al restar dos veces el área de la huerta escolar."
I[28]['q']="Un docente de básica secundaria tiene una asignación académica de 22 horas semanales de clase dentro de sus 30 horas semanales de permanencia en el establecimiento educativo. Durante un período lectivo de 10 semanas completas, asistió a 4 jornadas de capacitación oficial convocadas por la Secretaría de Educación, cada una de las cuales ocupó 3 horas de su asignación académica. ¿Cuántas horas de clase dictó realmente en ese período?"
I[28]['o']=["208 horas, porque de las 220 horas de clase programadas en las diez semanas se descuentan las 12 horas de las cuatro capacitaciones.","288 horas, porque de las 300 horas de permanencia institucional se restan únicamente las doce horas de las jornadas externas.","216 horas, porque de las doscientas veinte horas de asignación se descuenta una hora por cada una de las cuatro capacitaciones.","200 horas, porque cada jornada de capacitación suspende cinco horas de clase y se descuentan veinte horas en total."]
I[28]['a']=0
I[28]['e']="Horas de clase programadas en 10 semanas = 22 × 10 = 220. Horas ocupadas en capacitación = 4 × 3 = 12. Horas dictadas = 220 − 12 = 208. Descarte: (B) parte de las 300 horas de permanencia y no de la asignación académica; (C) y (D) aplican descuentos distintos a los del enunciado. Recuerda: en secundaria y media la asignación es de 22 horas; en preescolar y primaria es igual a la jornada escolar (Decreto 1075 de 2015, art. 2.4.3.2.1)."
def clean(s):
    s=re.sub(r'\s*\((?:Texto (?:Discontinuo )?Base \d+)\)','',s)
    s=re.sub(r'del Texto Base \d+','del texto',s)
    s=re.sub(r'al Texto Base \d+','al texto',s)
    s=re.sub(r'el Texto Base \d+','el texto',s)
    s=re.sub(r'Texto Base \d+','el texto',s)
    s=s.replace(' ,',',')
    return s
def caso_for(n):
    for k,v in T.items():
        a,b=v['rng']
        if a<=n<=b:
            title=v['title']; body=v['body']
            # el titulo se corto en dos lineas: la continuacion quedo al inicio del cuerpo
            m=re.match(r'^(.*?)(?=[«"“]|Durante )',body)
            if m and len(m.group(1))<40: title=(title+' '+m.group(1)).strip(); body=body[len(m.group(1)):].strip()
            return '«'+title+'» '+body
    if 13<=n<=15:
        return ('«Resultados de promoción y desempeño, grado 5.°» Tabla por sede (estudiantes matriculados; superior; alto; básico; bajo, no promovidos). '
          'Sede Central Urbana: 120; 24 (20 %); 48 (40 %); 36 (30 %); 12 (10 %). '
          'Sede Rural El Roble: 40; 10 (25 %); 14 (35 %); 10 (25 %); 6 (15 %). '
          'Sede Rural La Esperanza: 40; 6 (15 %); 18 (45 %); 14 (35 %); 2 (5 %). '
          'Total institucional grado 5.°: 200; 40 (20 %); 80 (40 %); 60 (30 %); 20 (10 %).')
    return None
random.seed(2612)
targets=[0,1,2,3]*8; targets=targets[:30]; random.shuffle(targets)
out=[]
for n in range(1,31):
    it=I[n]; o=it['o'][:]; a=it['a']; tgt=targets[n-1]
    # nueva posicion: mover la correcta a tgt intercambiando
    perm=list(range(4)); perm[a],perm[tgt]=perm[tgt],perm[a]  # perm[newpos]=oldpos
    newo=[o[perm[i]] for i in range(4)]
    old2new={perm[i]:i for i in range(4)}
    e=it['e']
    e=re.sub(r'\(([A-D])\)',lambda m:'('+'ABCD'[old2new['ABCD'.index(m.group(1))]]+')',e)
    e=re.sub(r'Descarte:','Descarte:',e)
    q={'q':clean(it['q']),'o':newo,'a':tgt,'e':clean(e),'nuevo':1}
    c=caso_for(n)
    if c: q['caso']=c
    out.append(q)
SUF_L=[', tal como lo sostiene el autor del fragmento',', según se desprende de la lectura completa',', de acuerdo con la postura que defiende el texto',', si se atiende al sentido general del párrafo']
SUF_Q=[', según los datos del enunciado',', de acuerdo con la información disponible en el caso',', si se aplican los valores que plantea la situación',', con base en las cifras que reporta la institución']
k=0
for n,q in enumerate(out,1):
    L=[len(x) for x in q['o']]
    if max(range(4),key=lambda i:L[i])!=q['a']: continue
    pool=SUF_L if n<=15 else SUF_Q
    ds=sorted([i for i in range(4) if i!=q['a']],key=lambda i:-L[i])
    i=ds[0]; base=q['o'][i].rstrip('.')
    suf=pool[k%len(pool)]; k+=1
    q['o'][i]=base+suf+'.'
    if len(q['o'][i])<=L[q['a']]:
        q['o'][i]=base+suf+pool[(k)%len(pool)].replace(',',' y',1)+'.'
json.dump(out,open('banco_q.json','w'),ensure_ascii=False,indent=1)
import collections
print(collections.Counter(q['a'] for q in out))
L=sum(1 for q in out if max(range(4),key=lambda i:len(q['o'][i]))==q['a']); print('correct longest',L)
for q in out[:2]+out[12:13]: print(json.dumps(q,ensure_ascii=False)[:700]);print()
