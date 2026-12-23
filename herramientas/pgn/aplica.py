import json,sys,re
exec(open('t1.py').read()); C=json.load(open('casos.json')); J=lambda x:json.dumps(x,ensure_ascii=False)
def datos():
    out=[]
    for n,(caso,Q) in T.items():
        c,x,v=C[n]
        if caso==0: caso=M[x]['c']
        r=M.get(x); qs=[]
        for (o,e),q in zip(Q,v):
            if o==0: assert r and r['q']==q['q'],n; o=r['o']; e=e or r['e']
            assert len(o[0])<=max(map(len,o[1:])),(n,o[0]); qs.append((q['q'],o,e or q['e'],q['o'][q['a']]))
        out.append((n,c,x,caso,qs))
    return out
def pon(z):
    D=json.JSONDecoder(); mal=0
    for n,c,x,caso,qs in datos():
        k=z.index(J(x)); assert z.count(J(x))==1; e0=k+len(J(x)); m=re.match(r'\s*,\s*',z[e0:])
        if not m: print(n,'forma',z[k-60:k],'|',z[e0:e0+200]); mal+=1; continue
        try: arr,fin=D.raw_decode(z[e0+m.end():])
        except Exception as ex: print(n,'noarr',z[e0:e0+200]); mal+=1; continue
        ap=e0+m.end(); d={q:(o,e,a) for q,o,e,a in qs}; nue=[]; f=0
        for it in arr:
            if it[0] in d: o,e,a=d[it[0]]; f+=1; nue.append([it[0],o,e]+it[3:]); 
            else: print(n,'q',it[0][:80]); nue.append(it)
            if it[0] in d and it[1][0]!=a: print(n,'corr dif',it[1][0][:60],'|',a[:60])
        if f<3: print(n,'faltan',3-f); mal+=1
        z=z[:k]+J(caso)+z[e0:ap]+J(nue)+z[ap+fin:]
    return z,mal
if __name__=='__main__':
    t=open('../cartilla_t42.html',encoding='utf8').read(); z=re.search(r'<script type="text/x-cartilla" id="s-pgn">(.*?)</script>',t,re.S).group(1)
    z2,m=pon(z); print('mal',m,len(z),len(z2))
