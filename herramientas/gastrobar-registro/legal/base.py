# Genera las dos páginas legales con la misma plantilla de la página de venta
import sys
CAB = '''<!DOCTYPE html>
<html lang="es-CO">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo} · Gastrobar POS System</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://www.concursosdelestado.com/guias/{slug}">
<link rel="icon" type="image/png" href="/og-gastrobar-logo.png">
<link rel="stylesheet" href="/gastrobarpossystem/fuentes/fuentes.css">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Inter,system-ui,sans-serif;color:#0F1B2D;background:#fff;line-height:1.7;font-size:16.5px}}
.enc{{border-bottom:1px solid #DDE3EC;background:#fff}}.enc .env{{display:flex;align-items:center;gap:16px;height:64px}}
.env{{max-width:860px;margin:0 auto;padding:0 22px}}
.marca{{display:flex;align-items:center;gap:10px;text-decoration:none;color:inherit}}.marca img{{width:36px;height:36px;border-radius:9px}}
.marca b{{font-family:Archivo,sans-serif;font-weight:800;font-size:19px}}.marca b span{{color:#1F6FEB}}.marca small{{display:block;font-size:9.5px;letter-spacing:.3em;color:#566175;font-weight:600}}
.enc nav{{margin-left:auto}}.enc nav a{{color:#566175;text-decoration:none;font-weight:500;font-size:15px}}
main{{padding:40px 0 60px}}
h1{{font-family:Archivo,sans-serif;font-size:clamp(28px,4vw,38px);line-height:1.15;margin-bottom:8px}}
.vig{{color:#566175;margin-bottom:26px}}
h2{{font-family:Archivo,sans-serif;font-size:21px;margin:30px 0 10px}}
p,li{{margin-bottom:10px}}ul,ol{{padding-left:22px;margin-bottom:10px}}
.ficha{{background:#F4F6F9;border:1px solid #DDE3EC;border-radius:12px;padding:16px 18px;margin:16px 0}}
.ficha p{{margin:4px 0}}
a{{color:#1859C4}}
.pie{{border-top:1px solid #DDE3EC;padding:26px 0;color:#566175;font-size:14px}}.pie .env{{display:flex;gap:18px;flex-wrap:wrap;justify-content:space-between}}.pie a{{color:inherit;text-decoration:none}}
</style>
</head>
<body>
<header class="enc"><div class="env">
<a class="marca" href="/guias/gastrobar-pos-system"><img src="/og-gastrobar-logo.png" alt="" width="36" height="36"><span><b>Gastro<span>bar</span></b><small>POS SYSTEM</small></span></a>
<nav><a href="/guias/gastrobar-pos-system">Volver a Gastrobar POS System</a></nav>
</div></header>
<main><div class="env">
'''
PIE = '''
</div></main>
<footer class="pie"><div class="env"><span>© 2026 AVILA SYSTEM S.A.S. · Gastrobar POS System</span><span><a href="/guias/gastrobar-terminos">Términos de uso</a> · <a href="/guias/gastrobar-privacidad">Política de tratamiento de datos</a></span></div></footer>
</body></html>
'''
