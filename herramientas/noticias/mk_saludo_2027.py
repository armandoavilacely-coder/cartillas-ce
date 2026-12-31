# Saludo de año nuevo 2027 en noticias. Uso: python3 mk_saludo_2027.py <sitio extraído>  (reutiliza el molde de mknot_cnsc_2026_12_31.py)
import re, sys, os
aqui = os.path.dirname(os.path.abspath(__file__))
src = open(aqui + '/mknot_cnsc_2026_12_31.py', encoding='utf-8').read()
a = src.index('N = ['); b = src.index('for d in N:')
N = [dict(slug='noticia-feliz-ano-nuevo-2027', chip='Saludo',
  tit='Feliz año nuevo 2027 | Concursos del Estado',
  h1='¡Feliz año nuevo 2027!',
  desc='Mensaje de año nuevo de Concursos del Estado para quienes se preparan para un concurso de méritos en 2027.',
  card='Gracias por estudiar con nosotros en 2026. Te deseamos salud, constancia y muchas metas cumplidas.',
  lead='Gracias por estudiar con nosotros en 2026. Que el 2027 te traiga salud, unión y constancia para ir por tus metas.',
  body='''<p style="text-align:center"><img src="/og-saludo-2027.png" alt="Feliz año nuevo 2027, Concursos del Estado" width="1080" height="1350" style="max-width:100%;width:520px;height:auto;border-radius:14px"></p>
<p>Detrás de cada aspirante hay horas robadas al descanso, una familia que apoya y ganas de servir desde lo público. Gracias por dejarnos acompañarte.</p>
<p>En 2027 seguimos contigo, con las <a href="/guias/noticias-concursos">noticias de los concursos</a> y material para preparar tu examen.</p>
<p><strong>Un abrazo de todo el equipo de Concursos del Estado.</strong></p>''',
  copy='''✨ ¡Feliz año nuevo 2027! ✨

Gracias por estudiar con nosotros en 2026.

Que el nuevo año llegue con salud, unión y constancia para ir por tus metas.''', alt='Feliz año nuevo 2027, Concursos del Estado')]
code = src[:a] + 'N = N_\n' + src[b:]
code = code.replace("F = '2026-12-31T11:30:00-05:00'", "F = '2026-12-31T18:20:00-05:00'")
exec(compile(code, 'molde', 'exec'), {'N_': N, '__name__': '__main__'})
f = sys.argv[1] + '/guias/noticia-feliz-ano-nuevo-2027.html'
h = open(f, encoding='utf-8').read()
i = h.index('<p class="srcbox"><strong>Fuente oficial para confirmar'); j = h.index('<a class="back"', i)
open(f, 'w', encoding='utf-8').write(h[:i] + h[j:])  # no aplica a un saludo
