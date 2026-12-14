import json,re,sys,base64,brotli
sys.path.insert(0,'/tmp/cce/nv')
HOY='2026-12-13'
it=json.load(open('items.json'))
P={};Q={}
for f in ['patch_b2','patch_b3','patch_b4','patch_t7']:
    g={};exec(open(f+'.py').read(),g);P.update(g['P']);Q.update(g.get('Q',{}))
Q.setdefault('B4-42',[])
exec(open('/tmp/cce/nv/patch_ext.py').read())
MAP={}
for n in range(1,36): MAP['B2-%d'%n]=('base','nor-conv')
for n in [5,6,10,13,15,16,17,19,24,27,28,32,33,34]: MAP['B2-%d'%n]=('base','nor-1278')
MAP['B2-11']=('dir','esp-rec')
for n in range(1,31): MAP['B3-%d'%n]=('pri','esp-dpri')
for n in [9,13,15,16,17,20,26,27,30]: MAP['B3-%d'%n]=('pri','esp-prim')
for n in range(31,41): MAP['B3-%d'%n]=('pri','esp-pre')
B4={'esp-rec':[1,31],'esp-dru':[2,32],'esp-coo':[3,6,33],'fd-gd':[4,5,7,8,9,10],'esp-ori':[11,12,13,14,15,34,35],
'esp-mat':[16,36,37],'esp-len':[17,38],'esp-nat':[18,39],'esp-fis':[19,40],'esp-qui':[20,41],'esp-soc':[21,42],'esp-eco':[22,43],'esp-fil':[23,44],
'esp-ing':[24,45],'esp-art':[25,46],'esp-efi':[26,47],'esp-eti':[27],'esp-tec':[28,49],'esp-rel':[48],'esp-fare':[29,30]}
LV={'esp-rec':'dir','esp-dru':'dir','esp-coo':'dir','fd-gd':'dir','esp-ori':'ori'}
for bid,ns in B4.items():
    for n in ns: MAP['B4-%d'%n]=(LV.get(bid,'sec'),bid)
MAP['B4-50']=('base','nor-1278')
for n in range(1,16): MAP['T7-%d'%n]=('base','cc')
NEWQ={}
REF=[r' \((?:Lineamientos(?: Sociales)? 2026[^)]*)\)',r' y los Lineamientos[^,?]*2026[^,?]*',r'Lineamientos Curriculares de Ciencias Sociales 2026']
stats={'longest':0,'n':0}
for idx,x in enumerate(it):
    k=f"{x['src']}-{x['n']}"; o=list(x['o']); q=x['q']; e=x['e']
    for i,v in P.get(k,{}).items(): o[i]=v
    if k in EXT:
        i=list(P[k].keys())[0]; o[i]=o[i].rstrip('.')+EXT[k]+'.'
    for fld,a,b in Q.get(k,[]):
        if fld=='q': assert a in q,(k,a); q=q.replace(a,b)
        else: assert a in e,(k,a); e=e.replace(a,b)
    q=q.replace('Lineamientos Curriculares de Ciencias Sociales 2026','Lineamientos Curriculares de Ciencias Sociales')
    e=re.sub(r' \(Lineamientos Sociales 2026\)','',e)
    assert not re.search(r'2026|434 de 2020',q+e),(k,re.findall(r'.{30}(?:2026|434 de 2020)',q+e))
    def rep(m):
        L='ABCD'.index(m.group(1)); w=o[L].split(); s=' '.join(w[:6]).rstrip('.,;:')
        return '«'+s+('…' if len(w)>6 else '')+'»'
    e=re.sub(r'\(([A-D])\)',rep,e)
    e=re.sub(r'^Justificación:\s*','',e)
    assert not re.search(r'\b[A-D]\)',e),(k,e[:200])
    a=x['k']
    if len(o[a])==max(map(len,o)): stats['longest']+=1
    stats['n']+=1
    NEWQ.setdefault(MAP[k],[]).append({'q':q,'o':o,'a':a,'e':e,'nuevo':HOY,'src':k})
print(stats, {k:len(v) for k,v in NEWQ.items()})
json.dump({f'{a}|{b}':v for (a,b),v in NEWQ.items()},open('newq.json','w'),ensure_ascii=False,indent=1)
