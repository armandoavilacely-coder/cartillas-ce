import os
"""Correo obligatorio para todos los usuarios y entrada con correo y contraseña.
Uso: python3 insertar_correo.py entrada.html salida.html"""
import sys
src, dst = sys.argv[1:3]
t = open(src, encoding="utf8").read()

def una(viejo, nuevo):
    global t
    assert t.count(viejo) == 1, (viejo[:80], t.count(viejo))
    t = t.replace(viejo, nuevo)

una('''          <label class="campo">Correo (opcional)
            <input type="email" id="usrCorreo" maxlength="80" autocomplete="off" autocapitalize="none" spellcheck="false" placeholder="Para que entre también con su correo o con Google">''',
    '''          <label class="campo">Correo (obligatorio: con él entra al sistema)
            <input type="email" id="usrCorreo" maxlength="80" autocomplete="off" autocapitalize="none" spellcheck="false" placeholder="El correo de esta persona" required>''')
una('''<label class="campo">Usuario o correo
          <input type="text" id="ingresoUsuario" maxlength="80" autocomplete="username" autocapitalize="none" spellcheck="false">''',
    '''<label class="campo">Correo
          <input type="text" id="ingresoUsuario" maxlength="80" autocomplete="username" autocapitalize="none" spellcheck="false" inputmode="email" placeholder="tu correo">''')
una('''          <h1>Usuarios y permisos</h1>''',
    '''          <h1>Usuarios y permisos</h1>
          <p class="aviso-permiso" id="avisoSinCorreoUsuarios" hidden></p>''')

# Los negocios solo se crean con el registro (5 días gratis) o la compra: un dispositivo nuevo siempre pide entrar
una("""  if (h && h.existe) { $("notaNegocioExistente").hidden = false; mostrarPaso("formIngreso"); }
  else { $("notaNegocioExistente").hidden = true; mostrarPaso("formPrimerUso"); }
}
$("verPrimerUso").addEventListener("click", (e) => { e.preventDefault(); mostrarPaso("formPrimerUso"); });""",
"""  $("notaNegocioExistente").hidden = false; mostrarPaso("formIngreso");   // nunca se crea un administrador suelto: el negocio nace en «Crea tu cuenta con 5 días gratis» o al comprar
}
$("verPrimerUso").addEventListener("click", (e) => { e.preventDefault(); location.hash = "registro"; });""")
una("""  const h = await Promise.race([hayNegocioServidor(), new Promise((r) => setTimeout(() => r(null), 2500))]);
  $("notaNegocioExistente").hidden = false;""", """  $("notaNegocioExistente").hidden = false;""")
una("""<p class="ayuda" id="notaNegocioExistente" hidden>Tu negocio ya está en línea. Ingresa con tu usuario y contraseña y se trae todo a este dispositivo. <a href="#" id="verPrimerUso">Crear un negocio nuevo</a></p>""",
    """<p class="ayuda" id="notaNegocioExistente" hidden>Entra con tu correo y tu contraseña y se trae todo tu negocio a este dispositivo. ¿Aún no tienes cuenta? <a href="#registro" id="verPrimerUso">Crea tu negocio con 5 días gratis</a></p>""")
una("""    if ((r.productos > 0 || r.ventas > 0 || hayAdministrador()) && puede("gestionarUsuarios") && (r.productos > 0 || r.ventas > 0)) { if (await crearNegocioAuto()) mostrarAviso("Sincronización en línea activada"); }
    return;""", """    return;   // ya no se crean negocios automáticamente desde un dispositivo""")

# Entrar a /gastrobarpossystem/ sin negocio en este dispositivo lleva a la página de venta; «Ingresar» y «Crear negocio» de esa página sí abren el sistema
una("""  <script>if(!/\\/$|\\.html$/.test(location.pathname))location.replace(location.pathname+"/"+location.search+location.hash);</script>""",
    """  <script>if(!/\\/$|\\.html$/.test(location.pathname))location.replace(location.pathname+"/"+location.search+location.hash);</script>
  <script>(function(){try{var q=location.search,h=location.hash,ls=localStorage,u=[];try{u=JSON.parse(ls.getItem("gastrobar-pos-usuarios")||"[]")}catch(e){}
    var conNegocio=(Array.isArray(u)&&u.length)||ls.getItem("gastrobar-pos-sync");
    if(!conNegocio&&!/[?&](entrar|registro|plan)=/.test(q)&&!/registro/.test(h))location.replace("/guias/gastrobar-pos-system");}catch(e){}})();</script>""")

# Celular: el plano del salón gana espacio (encabezado, resumen y leyenda compactos; el botón Dictar no tapa la última fila)
una("""</head>""", """<style>
@media (max-width: 640px) {
  .aviso-cuenta { flex-wrap: nowrap; gap: 8px; padding: 6px 8px 6px 12px; margin: 0 0 8px; font-size: .78rem; line-height: 1.25; border-radius: 10px; }
  .aviso-cuenta span { min-width: 0; }
  .aviso-cuenta .boton { flex: none; min-height: 30px; padding: 0 10px; font-size: .78rem; border-radius: 8px; }
  .aviso-cuenta .enlace { flex: none; font-size: 1.05rem; padding: 0 2px; }
  #vista-vender .barra-herramientas { margin-bottom: 2px; }
  #vista-vender .barra-herramientas h1 { font-size: 1.3rem; }
  #vista-vender .barra-herramientas .ayuda { display: none; }
  #vista-vender #resumenMesas { font-size: .86rem; line-height: 1.35; margin: 0 0 6px; color: var(--gris-texto); }
  #vista-vender .leyenda { font-size: .74rem; margin: 0 0 10px; flex-wrap: nowrap; white-space: nowrap; overflow-x: auto; scrollbar-width: none; gap: 4px 10px; }
  #vista-vender .leyenda::-webkit-scrollbar { display: none; }
  #vista-vender .leyenda .punto { width: 10px; height: 10px; flex: none; }
  #vista-vender .zona-cabecera { padding: 8px 12px; }
  #vista-vender .plano-rejilla { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 22px 6px; padding: 18px 6px 104px; }
  #vista-vender .plano-rejilla .mesa-circulo { width: 97px; height: 97px; }
  #vista-vender .plano-rejilla .mesa-nombre { font-size: .92rem; }
  #vista-vender .plano-rejilla .mesa-estado { font-size: .77rem; }
}
</style>
</head>""")

# Sin descargas automáticas de copias .json en los dispositivos de los clientes (16-dic-2026)
una("""  try { descargarCopia("negocio-borrado"); } catch {}
""", """""")
una("""    try { descargarCopia("antes-de-crear-otro-negocio"); }
    catch { $("regYaHayError").textContent = "No se pudo descargar la copia. No se cambió nada."; return; }""",
    """    if (!enServidor) {                                                 // solo si hay datos que el servidor aún no tiene
      try { descargarCopia("antes-de-crear-otro-negocio"); }
      catch { $("regYaHayError").textContent = "No se pudo descargar la copia. No se cambió nada."; return; }
    }""")
una("""      ? `Se descargará una copia de «${nombreNegocioLocal()}» y este navegador quedará libre para crear el negocio nuevo.\\n\\nEl negocio actual sigue completo en el servidor: para volver a él, entra con su correo y contraseña.\\n\\n¿Continuar?`""",
    """      ? `Este navegador quedará libre para crear el negocio nuevo.\\n\\n«${nombreNegocioLocal()}» sigue completo en el servidor: para volver a él, entra con su correo y contraseña.\\n\\n¿Continuar?`""")

# Guía «Primeros pasos» para el administrador de un negocio nuevo (16-dic-2026)
una("""</body>""", open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "guia.part"), encoding="utf-8").read() + "</body>")

# Cuenta del cliente en la mesa: código, avisos y llaves Wompi (16-dic-2026)
una("""</body>""", open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mesa_pos.part"), encoding="utf-8").read() + "</body>")

# Computador: menú arriba y la mesa fija a la derecha (16-dic-2026)
una("""</body>""", open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "escritorio.part"), encoding="utf-8").read() + "</body>")

JS = r'''
/* =========================================================
   Correo obligatorio: cada usuario entra con su correo y su contraseña (sin usuarios duplicados).
   - Crear o editar un usuario exige correo válido, que no esté en otro usuario de este negocio
     ni en otro negocio del servidor (el servidor también lo rechaza al sincronizar).
   - Aviso en Usuarios si quedan usuarios antiguos sin correo.
   ========================================================= */
(() => {
  const errorU = (t) => { $("errorUsuario").textContent = t; mostrarAviso("Usuario no guardado, revisa"); };
  async function correoLibreEnServidor(c) {
    if (!sync || !navigator.onLine) return true;              // sin conexión: lo revisa el servidor al sincronizar
    try { const r = await llamarSync({ a: "correo_libre", correo: c }); return !r.ok || r.libre !== false; } catch { return true; }
  }
  /* Antes de guardar: correo obligatorio y válido (crear y editar) */
  $("formUsuario").addEventListener("submit", (e) => {
    const c = $("usrCorreo").value.trim().toLowerCase();
    if (!c) { e.preventDefault(); e.stopImmediatePropagation(); return errorU("El correo es obligatorio: cada usuario entra con su correo y su contraseña."); }
    if (!correoUsuarioValido(c)) { e.preventDefault(); e.stopImmediatePropagation(); return errorU("El correo no parece válido."); }
  }, true);
  /* Crear o editar: el correo no puede pertenecer a otro negocio (se revisa antes de guardar) */
  $("formUsuario").addEventListener("submit", async (e) => {
    if (e.__revisado) return;
    const c = $("usrCorreo").value.trim().toLowerCase();
    if (!c || !correoUsuarioValido(c)) return;
    if (usuarioEditando !== null) { const u = usuarioPorId(usuarioEditando); if (u && u.correo === c) return; }
    e.preventDefault(); e.stopImmediatePropagation();
    if (!(await correoLibreEnServidor(c))) return errorU("Ese correo ya está registrado en otro negocio. Usa otro correo.");
    const ev = new Event("submit", { cancelable: true }); ev.__revisado = true; $("formUsuario").dispatchEvent(ev);
  }, true);
  /* Si el correo y la contraseña abren más de un negocio, se elige cuál */
  function elegirNegocio(op) {
    return new Promise((res) => {
      const d = document.createElement("dialog"); d.className = "dlg-elegir-negocio";
      d.style.cssText = "position:fixed;inset:0;margin:auto;height:fit-content;border:0;border-radius:16px;padding:22px;width:min(92vw,380px);box-shadow:0 20px 60px rgba(0,0,0,.35);font:inherit;color:#1c2230";
      d.innerHTML = '<h3 style="margin:0 0 6px;font-size:1.15rem">¿A qué negocio quieres entrar?</h3><p style="margin:0 0 16px;color:#5b6475;font-size:.95rem">Ese correo y esa contraseña sirven en más de un negocio.</p><div class="eln-lista" style="display:grid;gap:10px"></div><button type="button" class="eln-cancelar" style="margin-top:14px;width:100%;padding:11px;border:1px solid #cfd5df;border-radius:10px;background:#fff;font:inherit;cursor:pointer">Cancelar</button>';
      for (const o of op) { const b = document.createElement("button"); b.type = "button"; b.className = "btn-primario"; b.style.cssText = "width:100%;padding:13px;border:0;border-radius:10px;background:#2563eb;color:#fff;font:inherit;font-weight:600;cursor:pointer"; b.textContent = o.nombre || o.negocio; b.onclick = () => { d.close(); res(o.negocio); }; d.querySelector(".eln-lista").appendChild(b); }
      d.querySelector(".eln-cancelar").onclick = () => { d.close(); res(null); };
      d.addEventListener("close", () => { setTimeout(() => d.remove(), 0); res(null); });
      document.body.appendChild(d); d.showModal();
    });
  }
  const llamarAntes = llamarSync;
  llamarSync = async function (cuerpo, cred) {
    const r = await llamarAntes.apply(this, arguments);
    if (cuerpo && cuerpo.a === "entrar" && !cuerpo.negocio && r && r.error === "negocio_requerido" && Array.isArray(r.opciones) && r.opciones.length) {
      const n = await elegirNegocio(r.opciones); if (!n) return r;
      const args = Array.from(arguments); args[0] = { ...cuerpo, negocio: n };
      return llamarAntes.apply(this, args);
    }
    return r;
  };
  /* Aviso de usuarios sin correo */
  function avisoSinCorreo() {
    const sin = usuarios.filter((u) => u.activo && !u.correo);
    const p = $("avisoSinCorreoUsuarios"); if (!p) return;
    p.hidden = !sin.length;
    p.textContent = sin.length ? `${sin.length === 1 ? "Este usuario no tiene" : "Estos usuarios no tienen"} correo: ${sin.map((u) => u.nombre || u.usuario).join(", ")}. Edítalos y agrega su correo para que puedan entrar desde cualquier dispositivo.` : "";
  }
  const pintarAnterior = pintarVistaUsuarios;
  pintarVistaUsuarios = function () { const r = pintarAnterior.apply(this, arguments); try { avisoSinCorreo(); } catch {} return r; };
})();
'''
j = t.rfind('</script>')
t = t[:j] + JS + '\n' + t[j:]
open(dst, 'w', encoding='utf8').write(t)
print('ok', len(t))
