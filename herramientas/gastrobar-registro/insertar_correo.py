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
