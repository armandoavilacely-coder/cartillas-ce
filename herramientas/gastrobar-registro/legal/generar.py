import sys,json
exec(open('base.py').read())
vals=json.loads(sys.argv[1]) if len(sys.argv)>1 else {}
def rell(s):
    for k in ['NIT','DOMICILIO','CORREO']:
        v=vals.get(k) or f'<mark>[{k.lower()} pendiente]</mark>'
        s=s.replace('{'+k+'}',v)
    return s
for slug,parte,tit,desc in [('gastrobar-terminos','terminos.html.part','Términos de uso','Términos de uso de Gastrobar POS System: prueba gratis, planes, pagos, cancelación, responsabilidades y soporte.'),
                            ('gastrobar-privacidad','privacidad.html.part','Política de tratamiento de datos personales','Cómo trata AVILA SYSTEM S.A.S. los datos personales en Gastrobar POS System, según la Ley 1581 de 2012.')]:
    html=CAB.format(titulo=tit,desc=desc,slug=slug)+rell(open(parte).read())+PIE
    open(slug+'.html','w',encoding='utf8').write(html); print(slug, '{' in html.replace('{{','').split('<main>')[1])
