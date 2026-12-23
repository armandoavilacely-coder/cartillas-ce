import json,re,unicodedata,collections
N=json.load(open('carN.json')); D=json.load(open('carD.json'))
nz=lambda s:unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()
O={}; cs=D['ofertas']['c']
for x in D['ofertas']['r'].split(';'):
    a=x.split(','); O[a[0]]=dict(den=cs[int(a[1])],g=a[2],ent=D['ofertas']['e'][int(a[3])],v=int(a[4]))
TX={}
for l,X in N.items():
    S=X['S']
    for n,F in X['F'].items():
        g=lambda i:S.get(str(i),'') if isinstance(S,dict) else S[i]
        TX[n]=dict(p=nz(g(F[0])),f=[nz(g(i)) for i in F[1]],c=[nz(g(i)) for i in F[3]])
# familia: (regex, capitulos que suben a A)
R={
'agua':(r'recurso hidrico|concesion(es)? de agua|vertimiento|cuenca|pomca|acuifer|aguas subterr|calidad del agua|tasa(s)? (retributiva|por uso)',['ambiental-fondo','ambiental']),
'licencias y permisos':(r'licencia(s)? ambiental|permiso(s)? ambiental|autorizacion(es)? ambiental|tramite(s)? ambiental|instrumento(s)? de control ambiental|evaluacion ambiental|estudio(s)? de impacto',['ambiental-fondo','ambiental']),
'sancionatorio ambiental':(r'sancionatori|infraccion(es)? ambiental|medida(s)? preventiva|ley 1333|decomiso',['ambiental']),
'bosques, flora y fauna':(r'forestal|fauna|flora|biodivers|areas? protegida|ecosistema|paramo|humedal|vivero|reforest|restauracion ecolog',['biodiversidad','ambiental']),
'residuos y aire':(r'residuo|calidad del aire|emision|ruido|respel|relleno',['residuos-aire','ambiental']),
'riesgo y clima':(r'gestion del riesgo (de desastre|ambiental|y |de los municipios)|variabilidad climatic|cambio climatic|amenaza|inundacion|desastre|emergencia(s)? ambiental',['riesgo-clima']),
'educacion y participacion':(r'educacion ambiental|participacion (ciudadana|comunitaria|social)|praes?\b|proceda|comunidades (etnicas|indigenas)|consulta previa',['educacion-ambiental','participacion']),
'visitas y control':(r'visita(s)? (tecnica|de campo|de seguimiento|de control|de inspeccion)|concepto(s)? tecnico|seguimiento y control ambiental|autoridad ambiental|recursos naturales',['ambiental']),
'laboratorio':(r'laborator|muestreo|toma de muestra|17025',['ambiental-fondo']),
'sig y cartografia':(r'sistema(s)? de informacion geografic|\bsig\b|cartograf|geografica|topograf|geodatabase|ordenamiento territorial|determinantes ambientales',['ambiental-fondo']),
'contratacion':(r'contratacion|contractual|supervision (de|e interventoria)|interventoria|licitaci|secop|estudios previos',['contratacion']),
'presupuesto y contabilidad':(r'presupuest|contab|tesorer|financier|cartera|recaudo|facturacion|conciliacion(es)? bancari|estados? financier|tributari|pagos?\b.*(proveedor|cuenta)',['n-fin']),
'cobro coactivo':(r'coactiv|cobro persuasiv',['n-jur','n-estado','n-fin']),
'almacen e inventarios':(r'almacen|inventario|bienes (muebles|devolutivos)|kardex|suministro de elementos',['n-fin']),
'juridica':(r'defensa judicial|representacion judicial|procesos? judicial|concepto(s)? juridic|asesoria juridic|tutela|demanda|actos? administrativos',['n-estado','n-jur']),
'disciplinario':(r'disciplinari',['disciplinario']),
'talento humano':(r'talento humano|nomina|carrera administrativa|bienestar social|capacitacion(es)? (de|a) (los )?(funcionarios|servidores)|situaciones administrativas|gestion humana',['talento-humano','n-gestion']),
'sst':(r'seguridad y salud en el trabajo|salud ocupacional|sg-?sst|riesgos laborales',['sst']),
'planeacion y proyectos':(r'plan de accion|pgar|plan de gestion ambiental regional|formulacion.*proyecto|proyectos de inversion|banco de proyectos|indicador',['planeacion','n-gestion']),
'control interno':(r'control interno|auditoria|plan(es)? de mejoramiento|administracion (de|del) (los )?riesgo|gestion de riesgos de los procesos',['control-interno']),
'calidad y mipg':(r'mipg|sistema(s)? de gestion|sistema integrado|gestion de calidad|mejora continua',['mipg','n-gestion']),
'archivo y documentos':(r'archiv|gestion documental|correspondencia|retencion documental|radica|expediente|foliar|documentos? (recibid|que (ingres|sal))',['documental','n-ciudadano']),
'atencion al ciudadano':(r'atencion al (usuario|ciudadano|publico)|atender (al|a los|y orientar|personal)|pqr|peticiones|quejas|orientar a los (usuarios|visitantes)|llamadas telefonicas',['n-ciudadano']),
'apoyo de oficina':(r'transcri|digitar|oficios|agenda|reuniones|cuadros|informes|actividades de apoyo|apoyo administrativ|comunicaciones',['n-ofi','ofimatica']),
'sistemas':(r'sistemas de informacion|software|hardware|soporte tecnico|infraestructura tecnolog|redes de datos|seguridad de la informacion|gobierno digital|base(s)? de datos',['gobierno-digital','n-ofi']),
'comunicaciones':(r'comunicacion(es)? (institucional|extern|intern|social)|prensa|medios de comunicacion|boletin|pagina web|divulgacion',['transparencia']),
'conduccion':(r'conducir|conduccion|vehiculo|lancha|transportar',['vial']),
'servicios generales':(r'aseo|limpieza|cafeteria|mantenimiento|reparaciones locativas|jardin|vigilancia|mensajeria',['sst'])}
FX={k:re.compile(v[0]) for k,v in R.items()}
def fam(n):
    t=TX.get(n)
    if not t: return {}
    r={}
    for k,x in FX.items():
        c=3*bool(x.search(t['p']))+sum(bool(x.search(f)) for f in t['f'])+sum(bool(x.search(q)) for q in t['c'])
        if c: r[k]=c
    return r
if __name__=='__main__':
    print(len(O),len(TX),'sin funciones',[ (n,O[n]['den'][1]) for n in O if n not in TX or not TX[n]['f']][:20],sum(1 for n in O if n not in TX or not TX[n]['f']))
    T=collections.defaultdict(collections.Counter)
    for n in O:
        nv=O[n]['den'][0]; T['n'][nv]+=1
        for k,c in fam(n).items():
            if c>=3: T[k][nv]+=1
    for k,c in sorted(T.items(),key=lambda x:-sum(x[1].values())): print(f"{k:30}{sum(c.values()):5} asi {c['Asistencial']:4} tec {c['Técnico']:4} pro {c['Profesional']:4}")
    A=[n for n in O if not any(c>=3 for c in fam(n).values())]; print('sin familia',len(A)); 
    for n in A[:12]: print(n,O[n]['den'][1],TX.get(n,{}).get('p','')[:150],[f[:60] for f in TX.get(n,{}).get('f',[])[:3]])
