/* =========================================================
   GASTROBAR POS SYSTEM - Registro de negocios nuevos y cuenta (prueba / plan)
   «Crea tu negocio»: nombre del negocio, plan, administrador con correo y contraseña,
   aceptación obligatoria de términos y política (queda guardada en el servidor).
   Después: aviso de días de prueba, bloqueo al vencer y límite de usuarios del plan.
   ========================================================= */
(() => {
  const form = $("formRegistro");
  if (!form) return;
  const VERSION_TERMINOS = "2026-12-13", VERSION_PRIVACIDAD = "2026-12-14";
  const WA = "573166982472";
  const CLAVE_CUENTA = "gbpos-cuenta";                 // fuera de las claves que se sincronizan
  const PLANES = { esencial: { nombre: "Esencial", usuarios: 5 }, pro: { nombre: "Pro", usuarios: 0 } };
  const sinTildes = (s) => String(s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
  const leerCuenta = () => { try { return JSON.parse(localStorage.getItem(CLAVE_CUENTA) || "null"); } catch { return null; } };
  const guardarCuenta = (c) => { try { if (c) localStorage.setItem(CLAVE_CUENTA, JSON.stringify(c)); else localStorage.removeItem(CLAVE_CUENTA); } catch {} };
  const pasosAcceso = () => [...pantallaAcceso.querySelectorAll(".acceso-form")];

  /* ---------- Mostrar el registro ---------- */
  function mostrarRegistro() {
    pasosAcceso().forEach((f) => (f.hidden = f !== form));
    const ya = hayAdministrador();
    $("regYaHay").hidden = !ya;
    $("regCampos").hidden = ya;
    const plan = new URLSearchParams(location.search).get("plan");
    if (plan && PLANES[plan]) form.querySelector(`input[name="regPlan"][value="${plan}"]`).checked = true;
    if (!ya) $("regNegocio").focus();
  }
  const volverAlIngreso = () => { form.hidden = true; mostrarAcceso(); };
  $("regVolver").addEventListener("click", (e) => { e.preventDefault(); volverAlIngreso(); });
  $("regYaHayIngresar").addEventListener("click", (e) => { e.preventDefault(); volverAlIngreso(); });

  /* Enlaces para llegar al registro: desde el ingreso y «Crear un negocio nuevo» */
  $("irRegistro").addEventListener("click", (e) => { e.preventDefault(); mostrarRegistro(); });
  $("verPrimerUso")?.addEventListener("click", (e) => { e.preventDefault(); e.stopImmediatePropagation(); mostrarRegistro(); }, true);

  /* Al cargar con #registro (botón «Prueba gratis» de la página de venta) */
  const pideRegistro = () => /registro/.test(location.hash) || new URLSearchParams(location.search).has("registro");
  if (pideRegistro()) {
    const esperar = setInterval(() => {
      if (!document.body.classList.contains("sin-sesion")) return clearInterval(esperar);   // ya hay sesión abierta
      if (pasosAcceso().some((f) => !f.hidden && f !== form)) { clearInterval(esperar); mostrarRegistro(); }
    }, 200);
    setTimeout(() => clearInterval(esperar), 8000);
  }

  /* Reglas de contraseña en vivo (las mismas del sistema) */
  const pintar = () => { try { pintarReglas("reglasRegistro", $("regClave").value, $("regUsuario").value, $("regNombre").value); } catch {} };
  ["regClave", "regUsuario", "regNombre"].forEach((id) => $(id).addEventListener("input", pintar));

  function slugDe(nombre) {
    const base = sinTildes(nombre).replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 24).replace(/-+$/, "") || "negocio";
    return `${base.length < 3 ? base + "-gb" : base}-${aleatorioHex(2)}`;
  }

  /* ---------- Crear el negocio ---------- */
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const err = (t) => { $("errorRegistro").textContent = t; mostrarAviso("Revisa el registro"); return false; };
    $("errorRegistro").textContent = "";
    if (hayAdministrador()) return err("Este navegador ya tiene un negocio. Abre el registro en otro navegador o en una ventana privada.");
    const negocio = $("regNegocio").value.trim().replace(/\s+/g, " ");
    const plan = form.querySelector('input[name="regPlan"]:checked')?.value;
    const nombre = $("regNombre").value.trim();
    const correo = $("regCorreo").value.trim().toLowerCase();
    let telefono = $("regTelefono").value.replace(/\D/g, ""); if (telefono.length === 12 && telefono.startsWith("57")) telefono = telefono.slice(2);
    const usuario = $("regUsuario").value.trim().toLowerCase();
    const clave = $("regClave").value;
    if (negocio.length < 3 || negocio.length > 60) return err("Escribe el nombre de tu negocio (3 a 60 caracteres).");
    if (!PLANES[plan]) return err("Elige un plan.");
    if (!nombre) return err("Falta tu nombre.");
    if (!correoUsuarioValido(correo)) return err("Revisa tu correo: lo usarás para entrar desde cualquier dispositivo.");
    if (!/^3\d{9}$/.test(telefono)) return err("Escribe tu celular de 10 dígitos (empieza por 3).");
    if (!usuarioValido(usuario)) return err("Usuario: de 4 a 20 minúsculas, números, punto o guion bajo.");
    if (!claveValida(clave, usuario, nombre)) return err("La contraseña no cumple las reglas.");
    if (clave !== $("regClave2").value) return err("Las contraseñas no coinciden.");
    if (!$("regTerminos").checked || !$("regPrivacidad").checked) return err("Para crear la cuenta debes aceptar los términos de uso y autorizar el tratamiento de datos.");
    if (!navigator.onLine) return err("Necesitas internet para crear el negocio.");

    const antes = new Set(Object.keys(localStorage));
    const deshacer = () => { Object.keys(localStorage).forEach((k) => { if (!antes.has(k) && k.startsWith("gastrobar-pos-")) localStorage.removeItem(k); }); };
    const boton = $("botonRegistrar");
    try {
      await conEspera(boton, async () => {
        await crearUsuario({ nombre, usuario, clave, correo, esPrincipal: true, debeCambiar: false });
        try { config.emisor.nombreComercial = negocio; guardar(CLAVE_CONFIG, config); } catch {}
        registrarEvento("Negocio registrado", negocio);
        const registro = { nombre: negocio, plan, correo, telefono, acepta_terminos: true, acepta_privacidad: true, version_terminos: VERSION_TERMINOS, version_privacidad: VERSION_PRIVACIDAD };
        let r = null, slug = "";
        for (let intento = 0; intento < 3; intento++) {
          slug = slugDe(negocio);
          const cred = { id: aleatorioHex(16), clave: aleatorioHex(32) }, datos = datosSync();
          r = await llamarSync({ a: "crear", negocio: slug, datos, registro }, cred);
          if (r.ok) {
            sync = { ...cred, negocio: slug, version: r.version, huella: await huellaSync(datos), claves: mapaClaves(datos), ultimoOk: Date.now() };
            guardarSync(); sucioSync = false; guardarCuenta(r.cuenta || null);
            break;
          }
          if (r.error !== "nombre_usado" && r.error !== "existe") break;
        }
        if (!r || !r.ok) {
          const m = { correo_usado: "Ese correo ya está registrado en otro negocio. Usa otro o entra con él.", aceptacion: "Debes aceptar los términos y la política.", tope: "Por ahora no hay cupos para negocios nuevos. Escríbenos por WhatsApp.", registro: "Revisa los datos del registro.", telefono: "Escribe tu celular de 10 dígitos (empieza por 3)." };
          throw new Error(m[r && r.error] || (r ? mensajeSync(r) : "No se pudo crear el negocio."));
        }
      });
    } catch (ex) {
      deshacer();
      try { usuarios = []; } catch {}
      return err(ex.message || "No se pudo crear el negocio. Intenta de nuevo.");
    }
    // Entrar de una vez con el usuario recién creado
    form.reset(); pintar(); form.hidden = true;
    if (/registro/.test(location.hash)) history.replaceState(null, "", location.pathname);
    mostrarPaso("formIngreso");
    $("ingresoUsuario").value = usuario;
    $("ingresoClave").value = clave;
    $("formIngreso").requestSubmit();
    mostrarAviso("Negocio creado, bienvenido");
    setTimeout(() => pintarCuenta(leerCuenta()), 300);
  });

  /* ---------- Cuenta: aviso de prueba, bloqueo al vencer ---------- */
  const barra = $("avisoCuenta"), velo = $("bloqueoCuenta");
  const waTexto = (c) => encodeURIComponent(`Hola, quiero activar el plan ${PLANES[c?.plan]?.nombre || ""} de Gastrobar POS System para mi negocio ${c?.nombre || ""}.`);
  function pintarCuenta(c) {
    if (!c) { barra.hidden = true; velo.hidden = true; return; }
    const plan = PLANES[c.plan]?.nombre || c.plan;
    if (c.estado === "vencido") {
      barra.hidden = true; velo.hidden = false;
      $("bloqueoNegocio").textContent = c.nombre || "tu negocio";
      $("bloqueoWa").href = `https://wa.me/${WA}?text=${waTexto(c)}`;
      return;
    }
    velo.hidden = true;
    if (c.estado === "prueba") {
      barra.hidden = false;
      $("avisoCuentaTexto").textContent = `Prueba gratis del plan ${plan}: ${c.dias <= 1 ? "termina hoy" : `te quedan ${c.dias} días`}.`;
      $("avisoCuentaWa").href = `https://wa.me/${WA}?text=${waTexto(c)}`;
    } else if (c.estado === "activo" && c.dias != null && c.dias <= 5) {
      barra.hidden = false;
      $("avisoCuentaTexto").textContent = `Tu plan ${plan} vence en ${c.dias} ${c.dias === 1 ? "día" : "días"}.`;
      $("avisoCuentaWa").href = `https://wa.me/${WA}?text=${waTexto(c)}`;
    } else barra.hidden = true;
  }
  async function revisarCuenta() {
    if (!sync || !navigator.onLine) return pintarCuenta(leerCuenta());
    try {
      const r = await llamarSync({ a: "cuenta" });
      if (r.ok) { guardarCuenta(r.cuenta || null); pintarCuenta(r.cuenta || null); }
    } catch { pintarCuenta(leerCuenta()); }
  }
  /* Cualquier respuesta «vencido» del servidor muestra el bloqueo */
  const llamarPrevio = llamarSync;
  llamarSync = async function (cuerpo, cred) {
    const j = await llamarPrevio.call(this, cuerpo, cred);
    if (j && j.error === "vencido") { const c = { ...(leerCuenta() || {}), ...(j.cuenta || {}), estado: "vencido" }; guardarCuenta(c); pintarCuenta(c); }
    else if (j && j.ok && j.cuenta !== undefined && cuerpo && (cuerpo.a === "entrar" || cuerpo.a === "entrar_google")) { guardarCuenta(j.cuenta); pintarCuenta(j.cuenta); }
    return j;
  };
  $("bloqueoCopia").addEventListener("click", () => { try { descargarCopia("copia-de-mis-datos"); mostrarAviso("Copia descargada"); } catch { mostrarAviso("No se pudo descargar"); } });
  $("bloqueoRevisar").addEventListener("click", () => revisarCuenta());
  $("bloqueoSalir").addEventListener("click", () => { velo.hidden = true; try { salir(); } catch { location.reload(); } });
  $("avisoCuentaCerrar").addEventListener("click", () => (barra.hidden = true));
  pintarCuenta(leerCuenta());
  setTimeout(revisarCuenta, 2500);
  setInterval(revisarCuenta, 30 * 60 * 1000);
  document.addEventListener("visibilitychange", () => { if (!document.hidden) revisarCuenta(); });

  /* ---------- Límite de usuarios del plan Esencial ---------- */
  const crearPrevio = crearUsuario;
  crearUsuario = async function (datos) {
    const c = leerCuenta(), max = c ? (PLANES[c.plan]?.usuarios || 0) : 0;
    if (!datos.esPrincipal && max > 0 && usuarios.filter((u) => u.activo).length >= max) {
      mostrarAviso("Límite de usuarios del plan");
      alertaLimite(max);
      throw new Error("limite");
    }
    return crearPrevio.apply(this, arguments);
  };
  function alertaLimite(max) {
    const p = document.querySelector("#vista-usuarios .error") || $("errorUsuario");
    if (p) p.textContent = `Tu plan Esencial permite hasta ${max} usuarios activos. Desactiva uno o pásate al plan Pro.`;
  }
})();
