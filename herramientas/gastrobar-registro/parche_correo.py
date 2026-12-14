import sys
src,dst=sys.argv[1:3]; t=open(src,encoding='utf8').read()
a="    $fromName = 'Concursos del Estado';"
assert t.count(a)==1
t=t.replace(a,"    $fromName = (string)($extra['X-Nombre-Remitente'] ?? 'Concursos del Estado'); unset($extra['X-Nombre-Remitente']);   // Gastrobar POS System usa su propio nombre de remitente")
open(dst,'w',encoding='utf8').write(t); print('ok')
