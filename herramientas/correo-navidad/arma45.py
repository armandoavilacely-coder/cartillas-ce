import re,json
B='cartilla_t44.html'; S='cartilla_t45.html'; t=open(B,encoding='utf8').read()
TX="Hola {nombre}, te escribo de Concursos del Estado para desearte una feliz Navidad y un próspero año 2027.\n\nGracias por confiar en nosotros para preparar tu concurso. Sabemos que estudiar después del trabajo cuesta, así que hoy cierra los apuntes, descansa y disfruta con los tuyos.\n\nQue el nuevo año te traiga salud, tranquilidad y buenas noticias. Aquí seguiremos para acompañarte en tu preparación.\n\nUn abrazo.\n\nSi prefieres no recibir más correos nuestros, responde a este mensaje y te retiramos de la lista."
T='{id:"navidad26",img:"og-navidad-2026.png",btn:"",burl:"",n:"🎄 Navidad 2026 (saludo, sin ofertas)",com:false,asu:"{nombre}, feliz Navidad y próspero 2027 🎄",txt:'+json.dumps(TX,ensure_ascii=False)+'},\n'
a='{id:"libre",img:"",btn:"",burl:"",n:"✍️ Mensaje libre"'; assert t.count(a)==1; t=t.replace(a,T+a)
a='const MSG_IMG=[["","Sin imagen"],'; assert t.count(a)==1; t=t.replace(a,a+'["og-navidad-2026.png","Navidad 2026"],')
tg='<script type="application/json" id="pub-data">'; t=re.sub(r'\n?<!--CE-PUB@\d+-->\s*$','',t); t+='\n<!--CE-PUB@%d-->'%len(t[:t.rfind(tg)].encode()); open(S,'w',encoding='utf8').write(t); open('/tmp/nav.txt','w').write(TX); print(len(t))
