import json,re
F={}
def load_all(t):
    def lvl(lv):
        s=re.search(r'<script id="d-doc-%s">(.*?)</script>'%lv,t,re.S).group(1); a=s.index('})(')+3; return json.JSONDecoder().raw_decode(s[a:])[0]
    s=re.search(r'<script id="d-doc">(.*?)</script>',t,re.S).group(1);D=json.loads(s[len('window.DOCDATA='):s.rstrip().rindex(';')])
    for obj in [D]+[lvl(l) for l in ['pri','sec','ori','dir']]:
        for b in obj['bloques']:
            for f in b.get('fuentes',[]): F.setdefault(f['t'],f['u'])
K={'cnsc':'CNSC: información oficial del proceso (cnsc.gov.co)','simo':'SIMO (inscripción y OPEC)',
'res':'MEN: Resolución 3842 de 2022, Anexo Técnico I (Manual de Funciones, Requisitos y Competencias de directivos docentes, docentes de aula y docente orientador)',
'd1075c':'Decreto 1075 de 2015, arts. 2.4.1.5.2.3 a 2.4.1.5.2.5 (competencias) y 2.4.6.3.3 a 2.4.6.3.7 (cargos y perfil)',
'ebc':'MEN: Estándares Básicos de Competencias en Lenguaje, Matemáticas, Ciencias y Ciudadanas (2006)',
'dba':'MEN: Derechos Básicos de Aprendizaje (DBA)','l115p':'Ley 115 de 1994, arts. 21 y 23 (objetivos de la básica primaria y áreas obligatorias)',
'l115':'Ley 115 de 1994, Ley General de Educación (MinEducación, normativa)','d1421':'MinEducación: circular sobre educación inclusiva (Decreto 1421 de 2017)',
'l1620':'MinEducación: Ley 1620 de 2013 y decreto reglamentario (convivencia escolar)','l1098':'Ley 1098 de 2006 (Código de la Infancia y la Adolescencia)',
'mat':'MEN: Estándares Básicos de Competencias en Matemáticas (2006)','matl':'MEN: Lineamientos Curriculares de Matemáticas (1998)',
'len':'MEN: Estándares Básicos de Competencias del Lenguaje (2006)','ing':'MEN: Guía 22, Estándares Básicos de Competencias en Lenguas Extranjeras: Inglés',
'nat':'MEN: Estándares Básicos de Competencias en Ciencias Naturales (2004)','g7':'MEN: Estándares Básicos de Competencias en Ciencias Naturales y Ciencias Sociales (Serie Guías 7)',
'dbanat':'MEN: Derechos Básicos de Aprendizaje de Ciencias Naturales','soc':'MEN: Estándares Básicos de Competencias en Ciencias Sociales y Ciudadanas (2004)',
'g6':'MEN: Guía n.º 6, Estándares Básicos de Competencias Ciudadanas','art':'MEN: Documento 16, Orientaciones Pedagógicas para la Educación Artística en Básica y Media (2010)',
'efi':'MEN: Documento 15, Orientaciones Pedagógicas para la Educación Física, Recreación y Deporte (2010)','rel':'MEN: Decreto 4500 de 2006, educación religiosa en establecimientos oficiales y privados',
'fil':'MEN: Documento 14, Orientaciones Pedagógicas para la Filosofía en la Educación Media (2010)','tec':'MEN: Guía 30, Ser competente en tecnología: ¡una necesidad para el desarrollo! (2008)',
'l715':'Ley 715 de 2001 (MinEducación, normativa)','dur':'MEN: Decreto 1075 de 2015, Decreto Único Reglamentario del Sector Educación',
'd1278':'Decreto 1278 de 2002 (Estatuto de Profesionalización Docente), texto','d1290':'MEN: Decreto 1290 de 2009 (evaluación del aprendizaje y promoción), compilado en el Decreto 1075 de 2015, sección 3 (arts. 2.3.3.3.3.1 y ss.)',
'l1616':'Ley 1616 de 2013, salud mental','l2025':'Ley 2025 de 2020, escuelas para padres y madres','c41':'Constitución Política de Colombia, art. 41'}
CORE=['cnsc','simo','res','d1075c']
M={
'man-pri':CORE+['ebc','dba','l115p','d1290'],'man-sec':CORE+['ebc','l115','d1290'],'manual':CORE+['l115','d1290','d1421'],
'fun-aula':CORE+['l115','d1290','d1421','l1620'],'esp-fare':CORE+['l115','d1290'],
'esp-fpre':CORE+['l115','dba','l1098'],'esp-pre':CORE+['l115','dba','l1098','d1421'],
'esp-fpri':CORE+['ebc','dba','l115p'],'esp-prim':CORE+['ebc','dba','l115p','d1421'],
'esp-mat':CORE+['mat','matl'],'esp-len':CORE+['len'],'esp-ing':CORE+['ing'],
'esp-nat':CORE+['nat','g7','dbanat'],'esp-soc':CORE+['soc','g6'],'esp-art':CORE+['art'],'esp-efi':CORE+['efi'],
'esp-rel':CORE+['rel'],'esp-eti':CORE+['g6','l1620'],'esp-fil':CORE+['fil'],'esp-tec':CORE+['tec'],'esp-eco':CORE+['soc','l115'],
'man-ori':CORE+['l1620','l1098','d1421','l1616'],'fun-ori':CORE+['l1620','l1098','d1421','l1616','l2025'],
'man-dir':CORE+['l715','dur','l115','d1278'],'esp-frec':CORE+['l715','dur','l115','l1620'],'esp-fcoo':CORE+['dur','l115','d1290','l1620'],
'esp-rec':CORE+['l715','dur','d1278'],'esp-coo':CORE+['dur','d1290','l1620'],'esp-dru':CORE+['l715','dur','l115'],
}
def fuentes_for(bid):
    out=[]
    for k in M[bid]:
        tt=K[k]; assert tt in F,(bid,k,tt); out.append({'t':tt,'u':F[tt]})
    return out
