/* =========================================================
   GASTROBAR POS SYSTEM - Registro de negocios nuevos y cuenta (prueba / plan)
   «Crea tu negocio»: nombre del negocio, plan, administrador con correo y contraseña,
   aceptación obligatoria de términos y política (queda guardada en el servidor).
   Después: aviso de días de prueba, bloqueo al vencer y límite de usuarios del plan.
   ========================================================= */
(() => {
  const form = $("formRegistro");
  if (!form) return;
  const VERSION_TERMINOS = "2026-12-14", VERSION_PRIVACIDAD = "2026-12-14.2";
  const WA = "573166982472";
  const CLAVE_CUENTA = "gbpos-cuenta";                 // fuera de las claves que se sincronizan
  const PLANES = { esencial: { nombre: "Esencial", usuarios: 5 }, pro: { nombre: "Pro", usuarios: 0 } };
  const sinTildes = (s) => String(s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
  const leerCuenta = () => { try { return JSON.parse(localStorage.getItem(CLAVE_CUENTA) || "null"); } catch { return null; } };
  const guardarCuenta = (c) => { try { if (c) localStorage.setItem(CLAVE_CUENTA, JSON.stringify(c)); else localStorage.removeItem(CLAVE_CUENTA); } catch {} };
  const pasosAcceso = () => [...pantallaAcceso.querySelectorAll(".acceso-form")];

  /* ---------- Mostrar el registro ---------- */
  let paso = 1, ficha = "", correoVerificado = "", esperaReenvio = null;
  function irPaso(n) {
    paso = n;
    [1, 2, 3].forEach((k) => {
      $("regPaso" + k).hidden = k !== n;
      $("regP" + k).classList.toggle("on", k === n);
      $("regP" + k).classList.toggle("hecho", k < n);
    });
    const foco = { 1: "regNegocio", 2: "regCodigo", 3: "regNombre" }[n];
    setTimeout(() => $(foco)?.focus(), 50);
  }
  function nombreNegocioLocal() { try { return config.emisor.nombreComercial || "sin nombre"; } catch { return "sin nombre"; } }
  function mostrarRegistro() {
    pasosAcceso().forEach((f) => (f.hidden = f !== form));
    const ya = hayAdministrador();
    $("regYaHay").hidden = !ya;
    $("regCampos").hidden = ya;
    if (ya) { $("regYaHayNombre").textContent = nombreNegocioLocal(); liberarSiSeguro(); return; }
    const plan = new URLSearchParams(location.search).get("plan");
    if (plan && PLANES[plan]) form.querySelector(`input[name="regPlan"][value="${plan}"]`).checked = true;
    irPaso(ficha ? 3 : 1);
  }
  /* Si el negocio guardado en este navegador ya está completo en el hosting y su usuario principal tiene correo,
     se suelta solo (sin copias ni preguntas) y se abre el registro limpio. Si falta subir algo, se avisa. */
  const limpiarNavegador = () => {
    Object.keys(localStorage).forEach((k) => { if (k.startsWith("gastrobar-pos-") || k === CLAVE_CUENTA) localStorage.removeItem(k); });
    try { localStorage.removeItem(CLAVE_SYNC); } catch {}
    sessionStorage.clear();
    history.replaceState(null, "", location.pathname + "?registro=1" + (new URLSearchParams(location.search).get("plan") ? "&plan=" + new URLSearchParams(location.search).get("plan") : "") + "#registro");
    location.reload();
  };
  async function liberarSiSeguro() {
    const conCorreo = usuarios.some((u) => u.esPrincipal && u.activo && u.correo);
    $("regYaHayError").textContent = "";
    if (!sync) { $("regYaHayError").textContent = "Los datos de este negocio no están en el hosting. Si continúas, se descarga una copia antes."; return; }
    if (!conCorreo) { $("regYaHayError").textContent = "El usuario principal de este negocio no tiene correo: sin él no podrías volver a entrar desde otro navegador. Agrégale un correo en Configuración → Usuarios, o abre el registro en una ventana de incógnito."; $("regOtro").hidden = true; return; }
    $("regOtro").hidden = false;
    if (navigator.onLine) { try { await Promise.race([ciclosSync(false), new Promise((r) => setTimeout(r, 5000))]); } catch {} }
    if (!sucioSync && !falloSync) { $("regYaHayError").textContent = ""; mostrarAviso("Abriendo el registro"); limpiarNavegador(); }
    else $("regYaHayError").textContent = "Hay cambios de este negocio que aún no se subieron al hosting. Revisa la conexión o usa el botón: se descarga una copia antes.";
  }
  const volverAlIngreso = () => { form.hidden = true; mostrarAcceso(); };
  $("regVolver").addEventListener("click", (e) => { e.preventDefault(); volverAlIngreso(); });
  $("regYaHayIngresar").addEventListener("click", (e) => { e.preventDefault(); volverAlIngreso(); });

  /* Crear otro negocio en un navegador que ya tiene uno: copia, desconecta y vuelve al registro */
  $("regOtro").addEventListener("click", () => {
    $("regYaHayError").textContent = "";
    const enServidor = !!sync && !sucioSync;
    const aviso = enServidor
      ? `Se descargará una copia de «${nombreNegocioLocal()}» y este navegador quedará libre para crear el negocio nuevo.\n\nEl negocio actual sigue completo en el servidor: para volver a él, entra con su correo y contraseña.\n\n¿Continuar?`
      : `ATENCIÓN: los datos de «${nombreNegocioLocal()}» en este navegador NO están confirmados en el servidor.\n\nSe descargará una copia completa; guárdala, porque sin ella esos datos se perderían.\n\n¿Continuar de todas formas?`;
    if (!confirm(aviso)) return;
    try { descargarCopia("antes-de-crear-otro-negocio"); }
    catch { $("regYaHayError").textContent = "No se pudo descargar la copia. No se cambió nada."; return; }
    setTimeout(() => { try { limpiarNavegador(); } catch { location.reload(); } }, 1200);
  });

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
  const datosPaso1 = () => {
    let telefono = $("regTelefono").value.replace(/\D/g, ""); if (telefono.length === 12 && telefono.startsWith("57")) telefono = telefono.slice(2);
    return {
      negocio: $("regNegocio").value.trim().replace(/\s+/g, " "),
      tipo: $("regTipoDoc").value,
      documento: $("regDocumento").value.replace(/[^0-9-]/g, ""),
      correo: $("regCorreo").value.trim().toLowerCase(),
      telefono,
      plan: form.querySelector('input[name="regPlan"]:checked')?.value
    };
  };
  const MENSAJES = { correo_usado: "Ese correo ya tiene un negocio. Entra con él o usa otro correo.", muchos: "Hiciste muchas solicitudes. Intenta de nuevo en una hora.",
    espera: "Espera un minuto antes de pedir otro código.", envio: "No pudimos enviar el correo. Revisa la dirección o escríbenos por WhatsApp.",
    correo: "Revisa tu correo.", codigo: "El código no coincide.", codigo_vencido: "El código venció o no existe. Pide uno nuevo.",
    codigo_intentos: "Demasiados intentos con ese código. Pide uno nuevo.", sin_verificar: "Tu verificación venció. Vuelve a verificar el correo.",
    documento: "Revisa el número de documento.", telefono: "Escribe tu WhatsApp de 10 dígitos (empieza por 3).", aceptacion: "Debes aceptar los términos y la política.",
    tope: "Por ahora no hay cupos para negocios nuevos. Escríbenos por WhatsApp.", registro: "Revisa los datos del registro." };

  /* Paso 1 → enviar código */
  function reloj(seg) {
    clearInterval(esperaReenvio); const b = $("regReenviar"); b.disabled = true;
    let s = seg; b.textContent = `Reenviar código (${s} s)`;
    esperaReenvio = setInterval(() => { s--; if (s <= 0) { clearInterval(esperaReenvio); b.disabled = false; b.textContent = "Reenviar código"; } else b.textContent = `Reenviar código (${s} s)`; }, 1000);
  }
  async function enviarCodigo(errId) {
    const d = datosPaso1(), err = (t) => { $(errId).textContent = t; return false; };
    $(errId).textContent = "";
    if (d.negocio.length < 3 || d.negocio.length > 60) return err("Escribe el nombre de tu negocio (3 a 60 caracteres).");
    if (!/^\d{5,12}(-\d)?$/.test(d.documento)) return err(d.tipo === "NIT" ? "Escribe el NIT (sin puntos; el dígito de verificación va con guion)." : "Escribe el número de cédula sin puntos.");
    if (!correoUsuarioValido(d.correo)) return err("Revisa tu correo electrónico.");
    if (!/^3\d{9}$/.test(d.telefono)) return err(MENSAJES.telefono);
    if (!PLANES[d.plan]) return err("Elige un plan.");
    if (!navigator.onLine) return err("Necesitas internet para registrarte.");
    try {
      const r = await llamarSync({ a: "reg_codigo", correo: d.correo, nombre: d.negocio }, CRED0);
      if (!r.ok) return err(r.error === "espera" ? `Espera ${r.segundos || 60} segundos antes de pedir otro código.` : (MENSAJES[r.error] || "No se pudo enviar el código."));
      $("regCorreoVer").textContent = d.correo; ficha = ""; correoVerificado = "";
      reloj(60); irPaso(2); mostrarAviso("Código enviado a tu correo");
      return true;
    } catch (ex) { return err("No se pudo conectar con el servidor."); }
  }
  $("regEnviarCodigo").addEventListener("click", () => conEspera($("regEnviarCodigo"), () => enviarCodigo("errorRegistro1")));
  $("regReenviar").addEventListener("click", () => enviarCodigo("errorRegistro2"));
  $("regCambiarCorreo").addEventListener("click", () => { ficha = ""; irPaso(1); $("regCorreo").focus(); });
  $("regCodigo").addEventListener("input", (e) => { e.target.value = e.target.value.replace(/\D/g, "").slice(0, 6); if (e.target.value.length === 6) $("regVerificar").click(); });

  /* Paso 2 → verificar código */
  $("regVerificar").addEventListener("click", () => conEspera($("regVerificar"), async () => {
    const correo = datosPaso1().correo, codigo = $("regCodigo").value.trim();
    $("errorRegistro2").textContent = "";
    if (!/^\d{6}$/.test(codigo)) { $("errorRegistro2").textContent = "Escribe los 6 dígitos del código."; return; }
    try {
      const r = await llamarSync({ a: "reg_validar", correo, codigo }, CRED0);
      if (!r.ok) { $("errorRegistro2").textContent = (MENSAJES[r.error] || "No se pudo verificar.") + (r.quedan > 0 ? ` Te quedan ${r.quedan} intentos.` : ""); return; }
      ficha = r.ficha; correoVerificado = correo;
      $("regCorreoOk").textContent = correo; $("regCodigo").value = "";
      irPaso(3); mostrarAviso("Correo verificado");
    } catch { $("errorRegistro2").textContent = "No se pudo conectar con el servidor."; }
  }));

  /* Paso 3 → crear el negocio */
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    if (paso !== 3) return;
    const err = (t) => { $("errorRegistro").textContent = t; mostrarAviso("Revisa el registro"); return false; };
    $("errorRegistro").textContent = "";
    if (hayAdministrador()) return err("Este navegador ya tiene un negocio guardado.");
    const d = datosPaso1();
    if (!ficha || d.correo !== correoVerificado) { irPaso(1); return err("Verifica tu correo para continuar."); }
    const nombre = $("regNombre").value.trim();
    const usuario = $("regUsuario").value.trim().toLowerCase();
    const clave = $("regClave").value;
    if (!nombre) return err("Falta tu nombre.");
    if (!usuarioValido(usuario)) return err("Usuario: de 4 a 20 minúsculas, números, punto o guion bajo.");
    if (!claveValida(clave, usuario, nombre)) return err("La contraseña no cumple las reglas.");
    if (clave !== $("regClave2").value) return err("Las contraseñas no coinciden.");
    if (!$("regTerminos").checked || !$("regPrivacidad").checked) return err("Para crear la cuenta debes aceptar los términos de uso y autorizar el tratamiento de datos.");
    if (!navigator.onLine) return err("Necesitas internet para crear el negocio.");

    const antes = new Set(Object.keys(localStorage));
    const deshacer = () => { Object.keys(localStorage).forEach((k) => { if (!antes.has(k) && k.startsWith("gastrobar-pos-")) localStorage.removeItem(k); }); };
    try {
      await conEspera($("botonRegistrar"), async () => {
        await crearUsuario({ nombre, usuario, clave, correo: d.correo, esPrincipal: true, debeCambiar: false });
        try { config.emisor.nombreComercial = d.negocio; if (d.tipo === "NIT") { const [n, dv] = d.documento.split("-"); config.emisor.nit = n; if (dv) config.emisor.dv = dv; } guardar(CLAVE_CONFIG, config); } catch {}
        registrarEvento("Negocio registrado", d.negocio);
        const registro = { nombre: d.negocio, plan: d.plan, correo: d.correo, telefono: d.telefono, tipo_documento: d.tipo, documento: d.documento, ficha,
          acepta_terminos: true, acepta_privacidad: true, version_terminos: VERSION_TERMINOS, version_privacidad: VERSION_PRIVACIDAD };
        let r = null;
        for (let intento = 0; intento < 3; intento++) {
          const slug = slugDe(d.negocio);
          const cred = { id: aleatorioHex(16), clave: aleatorioHex(32) }, datos = datosSync();
          r = await llamarSync({ a: "crear", negocio: slug, datos, registro }, cred);
          if (r.ok) {
            sync = { ...cred, negocio: slug, version: r.version, huella: await huellaSync(datos), claves: mapaClaves(datos), ultimoOk: Date.now() };
            guardarSync(); sucioSync = false; guardarCuenta(r.cuenta || null);
            break;
          }
          if (r.error !== "nombre_usado" && r.error !== "existe") break;
        }
        if (!r || !r.ok) throw new Error(MENSAJES[r && r.error] || (r ? mensajeSync(r) : "No se pudo crear el negocio."));
      });
    } catch (ex) {
      deshacer();
      try { usuarios = []; } catch {}
      if (/verifica/i.test(ex.message)) { ficha = ""; irPaso(1); }
      return err(ex.message || "No se pudo crear el negocio. Intenta de nuevo.");
    }
    // Entrar de una vez con el usuario recién creado
    form.reset(); pintar(); form.hidden = true; ficha = "";
    if (/registro/.test(location.hash) || location.search) history.replaceState(null, "", location.pathname);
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
