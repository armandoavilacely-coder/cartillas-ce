"""Inserta en gastrobarpossystem/index.html el registro de negocios, el aviso de prueba y el bloqueo al vencer.
Uso: python3 insertar_registro.py entrada.html registro.js salida.html"""
import sys

src, js_path, dst = sys.argv[1:4]
t = open(src, encoding="utf8").read()
js = open(js_path, encoding="utf8").read()

def una(viejo, nuevo):
    global t
    assert t.count(viejo) == 1, (viejo[:80], t.count(viejo))
    t = t.replace(viejo, nuevo)

TERM = "https://www.concursosdelestado.com/guias/gastrobar-terminos"
PRIV = "https://www.concursosdelestado.com/guias/gastrobar-privacidad"

FORM = f'''<!-- Registro: negocio nuevo con prueba gratis -->
      <form id="formRegistro" class="acceso-form" novalidate hidden>
        <h1>Crea tu negocio</h1>
        <p class="ayuda">Prueba gratis por 5 días, sin tarjeta. Al terminar eliges tu plan para seguir usándolo.</p>
        <div id="regYaHay" hidden>
          <p class="aviso-permiso">Este navegador ya tiene un negocio guardado. Para crear otro, abre esta página en otro navegador o en una ventana privada.</p>
          <p><a href="#" id="regYaHayIngresar">Ir al ingreso</a></p>
        </div>
        <div id="regCampos">
          <label class="campo">Nombre del negocio
            <input type="text" id="regNegocio" maxlength="60" autocomplete="organization" placeholder="Ej: La Esquina Gastrobar">
          </label>
          <fieldset class="reg-planes">
            <legend>Plan</legend>
            <label class="reg-plan"><input type="radio" name="regPlan" value="esencial" checked><span><b>Esencial</b> · $59.900 al mes<small>Hasta 5 usuarios y 3 dispositivos a la vez</small></span></label>
            <label class="reg-plan"><input type="radio" name="regPlan" value="pro"><span><b>Pro</b> · $109.900 al mes<small>Usuarios y dispositivos sin límite, cabina de música, soporte prioritario</small></span></label>
          </fieldset>
          <label class="campo">Tu nombre
            <input type="text" id="regNombre" maxlength="40" autocomplete="name">
          </label>
          <label class="campo">Correo
            <input type="email" id="regCorreo" maxlength="80" autocomplete="email" autocapitalize="none" spellcheck="false" placeholder="Con él entras desde cualquier dispositivo">
          </label>
          <label class="campo">Celular (WhatsApp)
            <input type="tel" id="regTelefono" maxlength="16" autocomplete="tel" inputmode="numeric" placeholder="Ej: 3001234567">
          </label>
          <label class="campo">Usuario
            <input type="text" id="regUsuario" maxlength="20" autocomplete="username" autocapitalize="none" spellcheck="false" placeholder="4 a 20: minúsculas, números, punto o guion bajo">
          </label>
          <label class="campo">Contraseña
            <span class="campo-clave">
              <input type="password" id="regClave" maxlength="20" autocomplete="new-password" spellcheck="false">
              <button type="button" class="enlace" data-mostrar="regClave" aria-pressed="false">Mostrar</button>
            </span>
          </label>
          <label class="campo">Repite la contraseña
            <span class="campo-clave">
              <input type="password" id="regClave2" maxlength="20" autocomplete="new-password" spellcheck="false">
              <button type="button" class="enlace" data-mostrar="regClave2" aria-pressed="false">Mostrar</button>
            </span>
          </label>
          <ul class="reglas" id="reglasRegistro" aria-live="polite"></ul>
          <label class="reg-acepta"><input type="checkbox" id="regTerminos"> <span>He leído y acepto los <a href="{TERM}" target="_blank" rel="noopener">términos de uso</a> de Gastrobar POS System.</span></label>
          <label class="reg-acepta"><input type="checkbox" id="regPrivacidad"> <span>Autorizo a AVILA SYSTEM S.A.S. el tratamiento de mis datos personales según la <a href="{PRIV}" target="_blank" rel="noopener">política de tratamiento de datos</a>.</span></label>
          <p class="error" id="errorRegistro" role="alert"></p>
          <button type="submit" class="boton boton-ancho" id="botonRegistrar">Crear mi negocio y empezar la prueba</button>
        </div>
        <p class="nota" style="text-align:center"><a href="#" id="regVolver">Ya tengo cuenta: ingresar</a></p>
      </form>

      <!-- Primer uso: crear el administrador principal -->'''
una("<!-- Primer uso: crear el administrador principal -->", FORM)

una('''        <p class="nota">Tras 5 intentos fallidos la cuenta se bloquea 15 minutos. La sesión se cierra sola tras 15 minutos sin uso.</p>
      </form>''',
    '''        <p class="nota">Tras 5 intentos fallidos la cuenta se bloquea 15 minutos. La sesión se cierra sola tras 15 minutos sin uso.</p>
        <p class="reg-enlace">¿Negocio nuevo? <a href="#registro" id="irRegistro">Crea tu cuenta con 5 días gratis</a></p>
      </form>''')

AVISOS = f'''<main id="contenido" inert>
    <div class="aviso-cuenta" id="avisoCuenta" role="status" hidden>
      <span id="avisoCuentaTexto"></span>
      <a class="boton" id="avisoCuentaWa" href="#" target="_blank" rel="noopener">Activar mi plan</a>
      <button type="button" class="enlace" id="avisoCuentaCerrar" aria-label="Ocultar aviso">×</button>
    </div>'''
una('<main id="contenido" inert>', AVISOS)

VELO = '''
  <div class="bloqueo-cuenta" id="bloqueoCuenta" role="alertdialog" aria-modal="true" aria-labelledby="bloqueoTitulo" hidden>
    <div class="bloqueo-caja">
      <h2 id="bloqueoTitulo">Tu prueba o tu plan terminó</h2>
      <p>El acceso de <b id="bloqueoNegocio">tu negocio</b> está en pausa. Tus datos se conservan: al activar tu plan sigues exactamente donde ibas.</p>
      <a class="boton boton-ancho" id="bloqueoWa" href="#" target="_blank" rel="noopener">Activar mi plan por WhatsApp</a>
      <button type="button" class="boton boton-secundario boton-ancho" id="bloqueoRevisar">Ya pagué: revisar de nuevo</button>
      <button type="button" class="boton boton-secundario boton-ancho" id="bloqueoCopia">Descargar copia de mis datos</button>
      <button type="button" class="enlace" id="bloqueoSalir">Cerrar sesión</button>
    </div>
  </div>
  <dialog class="modal-mesa" id="modalMesa" aria-labelledby="mTitulo">'''
una('\n  <dialog class="modal-mesa" id="modalMesa" aria-labelledby="mTitulo">', VELO)

# Contraseña temporal (rescate desde el superadministrador): en un dispositivo nuevo no se entra solo; se pide ingresar y cambiarla
una("""  if (u && u.activo) { sesion = { usuarioId: u.id, ultimaActividad: Date.now(), recordada: !!localStorage.getItem("gastrobar-pos-recordar") }; entrarAlSistema(); }""",
    """  if (u && u.activo && !u.debeCambiar) { sesion = { usuarioId: u.id, ultimaActividad: Date.now(), recordada: !!localStorage.getItem("gastrobar-pos-recordar") }; entrarAlSistema(); }
  else if (u && u.activo) { $("ingresoUsuario").value = u.correo || u.usuario; $("errorIngreso").textContent = "Escribe la contraseña temporal que te dieron: después el sistema te pide crear una nueva."; }""")

CSS = '''
/* ===== Registro de negocios y cuenta ===== */
.reg-planes { border: 1px solid var(--gris-linea); border-radius: 10px; padding: 8px 12px 10px; margin: 4px 0 10px; }
.reg-planes legend { font-weight: 600; padding: 0 4px; }
.reg-plan { display: flex; gap: 10px; align-items: flex-start; padding: 8px 4px; cursor: pointer; }
.reg-plan input { margin-top: 4px; width: 18px; height: 18px; flex: none; }
.reg-plan small { display: block; color: var(--gris-texto); }
.reg-acepta { display: flex; gap: 10px; align-items: flex-start; margin: 8px 0; font-size: .92rem; cursor: pointer; }
.reg-acepta input { margin-top: 3px; width: 18px; height: 18px; flex: none; }
.reg-enlace { text-align: center; margin-top: 14px; font-weight: 600; }
.aviso-cuenta { display: flex; align-items: center; gap: 12px; flex-wrap: wrap; background: #FFF4D6; border: 1px solid #F0D58A; color: #5C4200; border-radius: 12px; padding: 10px 14px; margin: 0 0 14px; font-weight: 600; }
.aviso-cuenta span { flex: 1; min-width: 180px; }
.aviso-cuenta .boton { min-height: 38px; padding: 0 14px; text-decoration: none; display: inline-flex; align-items: center; }
.aviso-cuenta .enlace { font-size: 1.3rem; line-height: 1; }
.bloqueo-cuenta { position: fixed; inset: 0; z-index: 1000; background: rgba(11, 37, 69, .82); display: grid; place-items: center; padding: 16px; }
.bloqueo-cuenta[hidden] { display: none; }
.bloqueo-caja { background: var(--blanco); border-radius: 16px; padding: 24px; max-width: 440px; width: 100%; display: flex; flex-direction: column; gap: 10px; box-shadow: 0 30px 60px rgba(0,0,0,.35); }
.bloqueo-caja h2 { margin: 0; }
.bloqueo-caja .boton { text-decoration: none; display: inline-flex; align-items: center; justify-content: center; }
'''
i = t.find('</style>')
t = t[:i] + CSS + t[i:]

j = t.rfind('</script>')
t = t[:j] + '\n' + js + '\n' + t[j:]
open(dst, 'w', encoding='utf8').write(t)
print('ok', len(t))
