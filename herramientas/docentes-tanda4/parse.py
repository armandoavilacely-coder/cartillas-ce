import re,json
out=[]
for f,src in [('banco2','B2'),('banco3','B3'),('banco4','B4'),('tanda7','T7')]:
    t=open(f+'.txt').read()
    t=re.sub(r'\n?Concursos del Estado · T[^\n]*\n(?:[^\n]*Docente 2026[^\n]*\n|\s*\d+\n)?','\n',t)
    parts=re.split(r'\n\s*(ÍTEM(?: PSICOTÉCNICO)? \d+ · [^\n]*)',t)
    for i in range(1,len(parts),2):
        hdr=parts[i].strip(); body=parts[i+1]
        m=re.search(r'Clave correcta:\s*([A-D])\.?\s*(.*)',body,re.S)
        if not m: continue
        pre=body[:m.start()]
        om=re.split(r'\n\s*([A-D])\.\s',pre)
        stem=' '.join(om[0].split())
        opts={om[k]:' '.join(om[k+1].split()) for k in range(1,len(om)-1,2)}
        just=' '.join(re.split(r'\n\s*(?:Parte [IVX]+|  [0-9]\.)',m.group(2))[0].split())
        num=int(re.search(r'\d+',hdr).group())
        out.append({'src':src,'n':num,'hdr':hdr,'q':stem,'o':[opts.get(x,'') for x in 'ABCD'],'k':'ABCD'.index(m.group(1)),'e':just})
json.dump(out,open('items.json','w'),ensure_ascii=False,indent=0)
print(len(out))
bad=[ (x['src'],x['n']) for x in out if any(not o for o in x['o'])]
print('incompletos',bad)
for x in out: print(x['src'],x['n'],x['hdr'][:110])
