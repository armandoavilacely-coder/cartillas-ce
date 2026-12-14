# Redes 14-dic-2026: 4 piezas 1080x1350 (Procuraduría, Docentes, CAR, ESE 2). Fuentes en /tmp/cce (npm @fontsource).
import re
N='/tmp/cce/node_modules/@fontsource/'
logo=open('/tmp/cce/logo.svg').read()
def lg(w,h): return re.sub(r'width="\d+" height="\d+"','width="%d" height="%d"'%(w,h),logo,1)
FONTS=f'''@font-face{{font-family:I;src:url(file://{N}inter/files/inter-latin-500-normal.woff2)}}@font-face{{font-family:I;font-weight:700;src:url(file://{N}inter/files/inter-latin-700-normal.woff2)}}
@font-face{{font-family:PS;font-weight:700;src:url(file://{N}plus-jakarta-sans/files/plus-jakarta-sans-latin-700-normal.woff2)}}@font-face{{font-family:PS;font-weight:800;src:url(file://{N}plus-jakarta-sans/files/plus-jakarta-sans-latin-800-normal.woff2)}}
@font-face{{font-family:S;font-weight:700;src:url(file://{N}source-serif-4/files/source-serif-4-latin-700-normal.woff2)}}@font-face{{font-family:M;font-weight:600;src:url(file://{N}jetbrains-mono/files/jetbrains-mono-latin-600-normal.woff2)}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:I}}'''
WA='<i><svg width="30" height="30" viewBox="0 0 24 24" fill="#fff"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.3.5-.4.4c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.2.1.8-.1 1.4z"/></svg></i>'
def head(dark): return f'''<div class="top"><div class="ic">{lg(64,60)}</div><div class="nm" style="color:{'#fff' if dark else '#1E5AA8'}"><b>CONCURSOS</b><em>DEL ESTADO</em></div></div>'''
def foot(bg,fg,acc): return f'''<div class="ft" style="background:{bg};color:{fg}"><div class="u">www.concursosdelestado<span style="color:{acc}">.com</span></div><div class="d">{WA}316 698 2472</div></div>'''
COMMON='''.top{position:absolute;left:60px;top:46px;display:flex;align-items:center;gap:16px;z-index:3}.top .ic{width:92px;height:86px;background:#fff;border-radius:22px;display:grid;place-items:center;box-shadow:0 10px 0 rgba(0,0,0,.12),0 18px 34px rgba(0,0,0,.25)}
.nm b{font:700 38px/1 S;letter-spacing:.03em;display:block}.nm em{font:600 16px M;letter-spacing:.42em;color:#2DD4BF;font-style:normal;display:block;margin-top:9px}
.ft{position:absolute;left:0;right:0;bottom:0;height:118px;padding:0 56px;display:flex;justify-content:space-between;align-items:center;z-index:3;box-shadow:0 -10px 30px rgba(0,0,0,.18)}
.ft .u{font:700 38px S}.ft .d{display:flex;align-items:center;gap:12px;font:800 30px PS}.ft .d i{width:50px;height:50px;border-radius:50%;background:#12A05A;display:grid;place-items:center;font-style:normal;box-shadow:0 4px 0 #0B6B3B}
.word{position:absolute;z-index:2;font:800 150px/.9 PS;letter-spacing:-.02em}
.op{display:flex;align-items:center;gap:22px;border-radius:24px;padding:22px 26px;margin-bottom:20px;font:700 33px/1.18 PS}
.op b{flex:none;width:62px;height:62px;border-radius:50%;display:grid;place-items:center;font:800 32px PS}
.cmt{position:absolute;left:0;right:0;text-align:center;font:800 32px PS;z-index:2}
'''
def page(css,body): return f'<!doctype html><meta charset="utf-8"><style>{FONTS}{COMMON}{css}</style>{body}'

# 1) PROCURADURÍA · caso tipo examen (azul petróleo y amarillo)
pgn=page('''body{color:#fff;background:radial-gradient(700px 560px at 960px 160px,rgba(246,196,69,.30),transparent 70%),radial-gradient(800px 700px at 0 1300px,rgba(45,212,191,.22),transparent 70%),linear-gradient(165deg,#06283D 0%,#0B4A6F 55%,#06283D 100%)}
body:before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.08) 1.6px,transparent 1.7px);background-size:34px 34px;mask-image:linear-gradient(180deg,#000,transparent 70%)}
.word{left:56px;top:176px;color:#F6C445;font-size:118px;text-shadow:0 7px 0 #B8891A,0 22px 40px rgba(0,0,0,.45)}
.sub{position:absolute;left:60px;top:318px;font:800 34px PS;letter-spacing:.06em;color:#9EE7DD}
.q{position:absolute;left:60px;right:330px;top:388px;background:rgba(255,255,255,.09);border-left:9px solid #F6C445;border-radius:0 22px 22px 0;padding:24px 26px;font:500 31px/1.34 I}.q b{font-weight:700;color:#F6C445}
.ask{position:absolute;left:60px;top:712px;font:800 44px PS}
.ops{position:absolute;left:60px;right:60px;top:790px}.op{background:#fff;color:#06283D;box-shadow:0 10px 0 #C9D6E2,0 26px 40px rgba(0,0,0,.35)}.op b{background:#06283D;color:#F6C445}
.sc{position:absolute;right:46px;top:360px;width:290px;filter:drop-shadow(0 26px 30px rgba(0,0,0,.5))}
.cmt{top:1168px;color:#F6C445}''',
head(True)+'''<div class="word">PROCURADURÍA</div><div class="sub">CASO TIPO EXAMEN · RÉGIMEN DISCIPLINARIO</div>
<svg class="sc" viewBox="0 0 300 330"><defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#FFE08A"/><stop offset=".5" stop-color="#F6C445"/><stop offset="1" stop-color="#B8891A"/></linearGradient></defs>
<rect x="138" y="40" width="24" height="230" rx="10" fill="url(#g)"/><rect x="70" y="272" width="160" height="34" rx="14" fill="#B8891A"/><rect x="80" y="262" width="140" height="28" rx="12" fill="url(#g)"/>
<rect x="30" y="70" width="240" height="18" rx="9" fill="url(#g)"/><circle cx="150" cy="44" r="22" fill="url(#g)"/>
<path d="M60 88 25 190h70z" fill="none" stroke="#FFE08A" stroke-width="4"/><path d="M240 88 205 170h70z" fill="none" stroke="#FFE08A" stroke-width="4"/>
<path d="M18 190q42 46 84 0z" fill="url(#g)"/><path d="M198 170q42 46 84 0z" fill="url(#g)"/></svg>
<p class="q">Un servidor público firmó un contrato <b>a sabiendas</b> de que no cumplía los requisitos legales. El investigador concluye que es una <b>falta gravísima dolosa</b>.</p>
<p class="ask">¿Qué sanción corresponde?</p>
<div class="ops"><div class="op"><b>A</b>Suspensión e inhabilidad especial de 3 a 18 meses</div><div class="op"><b>B</b>Destitución e inhabilidad general de 10 a 20 años</div><div class="op"><b>C</b>Destitución e inhabilidad general de 5 a 10 años</div></div>
<p class="cmt">👇 Escribe A, B o C en los comentarios</p>'''+foot('#F6C445','#06283D','#0B6B8A'))

# 2) DOCENTES · noticia (estilo CNSC: claro, azul y amarillo, letra gruesa)
doc=page('''body{color:#0D2B6B;background:radial-gradient(700px 600px at 1000px 120px,rgba(255,206,0,.35),transparent 70%),radial-gradient(800px 700px at 0 1250px,rgba(30,90,168,.16),transparent 70%),linear-gradient(180deg,#FFFFFF 0%,#EEF4FF 100%)}
body:before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(13,43,107,.07) 1.6px,transparent 1.7px);background-size:34px 34px}
.word{left:56px;top:172px;color:#0D2B6B;text-shadow:0 7px 0 #FFCE00,0 20px 30px rgba(13,43,107,.25)}
.k{position:absolute;left:60px;top:338px;background:#FFCE00;color:#0D2B6B;font:800 30px PS;padding:12px 20px;border-radius:12px;box-shadow:0 7px 0 #C69E00}
h1{position:absolute;left:60px;right:60px;top:418px;font:800 70px/1.02 PS}h1 span{color:#1E5AA8}
.p{position:absolute;left:60px;right:420px;top:600px;font:500 32px/1.35 I;color:#24365E}.p b{font-weight:700}
.cal{position:absolute;right:62px;top:575px;width:330px;background:#fff;border-radius:30px;overflow:hidden;transform:rotate(5deg);box-shadow:0 14px 0 #C9D7F2,0 34px 50px rgba(13,43,107,.3)}
.cal .h{background:#E8443A;color:#fff;text-align:center;font:800 30px PS;padding:16px}.cal .n{text-align:center;font:800 150px/1 PS;padding:14px 0 0}.cal .m{text-align:center;font:800 32px PS;padding:0 0 22px;color:#1E5AA8}
.g{position:absolute;left:60px;right:60px;top:965px;display:flex;gap:20px}
.g div{flex:1;background:#0D2B6B;color:#fff;border-radius:24px;padding:22px 24px;box-shadow:0 9px 0 #08194A,0 24px 34px rgba(13,43,107,.3);font:500 25px/1.3 I}.g b{display:block;font:800 30px/1.15 PS;color:#FFCE00;margin-bottom:6px}
.cmt{top:1172px;color:#1E5AA8;font-size:30px}''',
head(False)+'''<div class="word">DOCENTES</div><div class="k">CONCURSO DOCENTE · CNSC</div>
<h1>Inscripción <span>GRATIS</span><br>ya está abierta</h1>
<p class="p">Para las vacantes <b>reservadas a personas con discapacidad</b>. Se hace solo en <b>SIMO</b> y solo puedes escoger <b>un empleo</b>.</p>
<div class="cal"><div class="h">CIERRA</div><div class="n">15</div><div class="m">ENERO 2027</div></div>
<div class="g"><div><b>¿Y los demás?</b>Inscripción general entre enero y febrero de 2027</div><div><b>¿La prueba?</b>Prevista para el segundo semestre de 2027</div></div>
<p class="cmt">Fechas generales por confirmar: revisa siempre los avisos de la CNSC</p>'''+foot('#0D2B6B','#fff','#FFCE00'))

# 3) CAR · caso (fondo blanco difuminado con gris, textos verdes, CAR centrada)
car=page('''body{color:#0E5A36;background:radial-gradient(760px 620px at 540px 520px,#FFFFFF 0%,#F2F4F3 60%,#DADFDC 100%)}
.word{left:0;right:0;top:170px;text-align:center;font-size:190px;color:#128A4F;text-shadow:0 8px 0 #0B5E35,0 26px 40px rgba(14,90,54,.3)}
.sub{position:absolute;left:0;right:0;top:350px;text-align:center;font:800 30px PS;letter-spacing:.08em;color:#3E6B55}
.ill{position:absolute;left:50%;top:405px;transform:translateX(-50%);width:600px;filter:drop-shadow(0 20px 26px rgba(14,90,54,.28))}
.q{position:absolute;left:70px;right:70px;top:640px;text-align:center;font:500 31px/1.35 I;color:#1E3B2E}.q b{font-weight:700;color:#0E5A36}
.ops{position:absolute;left:70px;right:70px;top:790px}.op{background:#fff;color:#0E5A36;border:3px solid #CFE6D8;box-shadow:0 9px 0 #CFE6D8,0 22px 30px rgba(14,90,54,.18);padding:18px 24px;font-size:31px}.op b{background:#128A4F;color:#fff}
.cmt{top:1172px;color:#128A4F}''',
head(False)+'''<div class="word">CAR</div><div class="sub">CORPORACIONES AUTÓNOMAS REGIONALES</div>
<svg class="ill" viewBox="0 0 600 230"><defs><linearGradient id="w" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#6FD3F7"/><stop offset="1" stop-color="#1E88C8"/></linearGradient></defs>
<path d="M0 200 Q120 150 230 175 T600 160 V230 H0z" fill="#7BC47F"/><path d="M0 214 Q150 190 300 205 T600 196 V230 H0z" fill="#4FA35A"/>
<path d="M210 230 Q260 180 320 176 Q380 172 420 130 Q440 110 470 108 L492 116 Q452 128 440 150 Q404 196 340 202 Q286 208 262 230z" fill="url(#w)"/>
<polygon points="60,180 110,90 160,180" fill="#2F7D3A"/><polygon points="90,185 130,110 170,185" fill="#3C9446"/><rect x="106" y="178" width="10" height="20" fill="#6B4A2B"/>
<rect x="380" y="120" width="120" height="70" rx="8" fill="#F2E7D0"/><polygon points="372,124 440,78 508,124" fill="#C0392B"/><rect x="424" y="148" width="28" height="42" fill="#8A5A2B"/>
<path d="M300 150 q0 -40 24 -66 q24 26 24 66 a24 24 0 0 1 -48 0z" fill="#38B6E8" stroke="#fff" stroke-width="5"/></svg>
<p class="q">Un campesino quiere tomar agua de una <b>quebrada</b> para regar sus cultivos. ¿Qué necesita y <b>quién se lo otorga</b>?</p>
<div class="ops"><div class="op"><b>A</b>Licencia ambiental, otorgada por la ANLA</div><div class="op"><b>B</b>Concesión de aguas, otorgada por la CAR</div><div class="op"><b>C</b>Permiso de vertimientos, otorgado por la alcaldía</div></div>
<p class="cmt">👇 Escribe A, B o C en los comentarios</p>'''+foot('#128A4F','#fff','#BDF5CF'))

# 4) ESE 2 · caso (salud: azul y turquesa)
ese=page('''body{color:#fff;background:radial-gradient(700px 600px at 980px 160px,rgba(45,212,191,.38),transparent 70%),radial-gradient(800px 700px at 0 1300px,rgba(255,255,255,.12),transparent 70%),linear-gradient(160deg,#0A3D7A 0%,#0F6CB6 60%,#0A3D7A 100%)}
body:before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.09) 1.6px,transparent 1.7px);background-size:34px 34px;mask-image:linear-gradient(180deg,#000,transparent 70%)}
.word{left:56px;top:176px;font-size:170px;color:#fff;text-shadow:0 8px 0 #2DD4BF,0 24px 40px rgba(0,0,0,.35)}
.sub{position:absolute;left:60px;top:345px;font:800 30px PS;letter-spacing:.06em;color:#BFF4EC}
.cross{position:absolute;right:70px;top:150px;width:260px;height:260px;filter:drop-shadow(0 26px 30px rgba(0,0,0,.4))}
.q{position:absolute;left:60px;right:60px;top:430px;background:rgba(255,255,255,.1);border-left:9px solid #2DD4BF;border-radius:0 22px 22px 0;padding:24px 26px;font:500 31px/1.34 I}.q b{font-weight:700;color:#9FF2E5}
.ask{position:absolute;left:60px;top:672px;font:800 44px PS}
.ops{position:absolute;left:60px;right:60px;top:752px}.op{background:#fff;color:#0A3D7A;box-shadow:0 10px 0 #BFD6EE,0 26px 40px rgba(0,0,0,.3);font-size:31px}.op b{background:#0A3D7A;color:#2DD4BF}
.cmt{top:1168px;color:#BFF4EC}''',
head(True)+'''<div class="word">ESE 2</div><div class="sub">EMPRESAS SOCIALES DEL ESTADO · CASO</div>
<svg class="cross" viewBox="0 0 260 260"><defs><linearGradient id="c" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#FF8A80"/><stop offset="1" stop-color="#D32F2F"/></linearGradient></defs>
<rect x="18" y="18" width="224" height="224" rx="56" fill="#fff"/><rect x="18" y="232" width="224" height="16" rx="8" fill="#BFD6EE"/>
<path d="M100 52h60v48h48v60h-48v48h-60v-48H52v-60h48z" fill="#9E1F1F" transform="translate(0 8)"/><path d="M100 52h60v48h48v60h-48v48h-60v-48H52v-60h48z" fill="url(#c)"/></svg>
<p class="q">A urgencias de un hospital público llega una persona con <b>dolor torácico intenso</b>. En admisiones dicen que <b>su EPS aún no autoriza</b> la atención.</p>
<p class="ask">¿Qué debe hacer el hospital?</p>
<div class="ops"><div class="op"><b>A</b>Esperar la autorización de la EPS antes de atenderla</div><div class="op"><b>B</b>Remitirla al hospital donde está afiliada</div><div class="op"><b>C</b>Atenderla de inmediato, sin exigir autorización previa</div></div>
<p class="cmt">👇 Escribe A, B o C en los comentarios</p>'''+foot('#2DD4BF','#0A3D7A','#fff'))

for n,h in [('procuraduria',pgn),('docentes',doc),('car',car),('ese2',ese)]: open(n+'.html','w').write(h)
