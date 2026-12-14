/* =========================================================
   GASTROBAR POS SYSTEM - Pedido por voz (dictado del mesero)
   El mesero dicta "mesa 5, dos águilas, una póker, una hamburguesa Monroe sin cebolla".
   El sistema interpreta la mesa, las cantidades y los productos de la carta, y muestra
   una revisión editable. Nada se anota sin que el mesero lo revise y confirme: al final
   se abre la confirmación normal del pedido (la misma de siempre), que es la que anota,
   envía a comandas y descuenta del inventario.
   ========================================================= */
(() => {
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  const dlg = $("dlgVoz");
  if (!dlg) return;

  /* ---------- Texto: normalizar, números y comparación ---------- */
  const norm = (s) => String(s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "")
    .replace(/[¿?¡!"“”'()]/g, " ").replace(/\s+/g, " ").trim();
  const NUM = { un: 1, una: 1, uno: 1, unos: 1, unas: 1, dos: 2, tres: 3, cuatro: 4, cinco: 5, seis: 6, siete: 7, ocho: 8, nueve: 9, diez: 10,
    once: 11, doce: 12, trece: 13, catorce: 14, quince: 15, dieciseis: 16, diecisiete: 17, dieciocho: 18, diecinueve: 19, veinte: 20,
    veintiuno: 21, veintiuna: 21, veintidos: 22, veintitres: 23, veinticuatro: 24, veinticinco: 25, treinta: 30, media: 0.5 };
  const numDe = (t) => (/^\d{1,3}$/.test(t) ? Number(t) : NUM[t] ?? null);
  const VACIAS = new Set(["de", "del", "la", "el", "los", "las", "por", "favor", "porfa", "porfavor", "a", "al", "para", "en", "otra", "otro", "mas"]);
  const NOTA = new Set(["sin", "con", "extra", "bien", "poco", "poca", "termino", "aparte", "caliente", "fria", "frio", "helada", "helado", "doble", "sencilla", "sencillo"]);
  const variantes = (a) => { const v = new Set([a]); if (a.length > 3 && a.endsWith("s")) v.add(a.slice(0, -1)); if (a.length > 4 && a.endsWith("es")) v.add(a.slice(0, -2)); return v; };
  function lev(a, b) {
    if (Math.abs(a.length - b.length) > 2) return 9;
    const d = Array.from({ length: a.length + 1 }, (_, i) => [i]);
    for (let j = 1; j <= b.length; j++) d[0][j] = j;
    for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++)
      d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    return d[a.length][b.length];
  }
  function igual(a, b) {
    const va = variantes(a), vb = variantes(b);
    for (const x of va) for (const y of vb) {
      if (x === y) return true;
      if (x.length >= 5 && y.length >= 5 && lev(x, y) <= (Math.min(x.length, y.length) >= 8 ? 2 : 1)) return true;
    }
    return false;
  }
  const palabras = (s) => norm(s).split(" ").filter((w) => w && !VACIAS.has(w));

  /* ---------- Buscar un producto de la carta a partir de lo dicho ---------- */
  function puntaje(dichas, producto) {
    const ptoks = palabras(producto.nombre);
    if (!dichas.length || !ptoks.length) return 0;
    const usadas = dichas.filter((d) => ptoks.some((p) => igual(d, p))).length;
    const cubiertas = ptoks.filter((p) => dichas.some((d) => igual(d, p))).length;
    if (!usadas) return 0;
    const cobertura = usadas / dichas.length;
    if (cobertura < 0.5) return 0;
    return 0.65 * cobertura + 0.35 * (cubiertas / ptoks.length);
  }
  function buscarProducto(texto) {
    const toks = norm(texto).split(" ").filter(Boolean);
    // Probar la frase completa y cada corte antes de una palabra de nota ("sin", "con"...): lo que sobra es nota para cocina
    const cortes = [toks.length];
    toks.forEach((t, i) => { if (i > 0 && NOTA.has(t)) cortes.push(i); });
    let mejor = { producto: null, puntaje: 0, segundo: 0, nota: "" };
    for (const c of cortes) {
      const dichas = toks.slice(0, c).filter((w) => !VACIAS.has(w));
      const res = productos.map((p) => ({ p, s: puntaje(dichas, p) })).filter((r) => r.s > 0).sort((a, b) => b.s - a.s);
      if (res.length && (res[0].s > mejor.puntaje + 0.001)) {
        mejor = { producto: res[0].p, puntaje: res[0].s, segundo: res[1] ? res[1].s : 0, nota: toks.slice(c).join(" ") };
      }
    }
    mejor.dudoso = !mejor.producto || mejor.puntaje < 0.75 || mejor.segundo >= mejor.puntaje - 0.08;
    return mejor;
  }

  /* ---------- Buscar la mesa: "mesa 5", "mesa cinco", "barra 2" ---------- */
  function buscarMesa(texto) {
    const t = norm(texto);
    const m = t.match(/\b(mesa|barra|terraza|mesita)\s+(?:numero\s+)?(\d{1,3}|[a-z]+)\b/);
    if (!m) return { mesa: null, resto: t };
    const n = numDe(m[2]);
    if (n == null) return { mesa: null, resto: t };
    const nombre = `${m[1] === "mesita" ? "mesa" : m[1]} ${n}`;
    const mesa = mesas.find((x) => !x.mesaCredito && norm(x.nombre) === nombre)
      || mesas.find((x) => !x.mesaCredito && new RegExp(`\\b${n}$`).test(norm(x.nombre)));
    return { mesa: mesa || null, numero: n, resto: (t.slice(0, m.index) + " , " + t.slice(m.index + m[0].length)).trim() };
  }

  /* ---------- Partir el dictado en productos con su cantidad ---------- */
  const hayYEnCarta = () => productos.some((p) => / (y|e) /.test(` ${norm(p.nombre)} `));
  function interpretar(texto, conMesa) {
    let resto = norm(String(texto).replace(/[,.;:]/g, " , "));
    let mesa = null, numeroMesa = null;
    if (conMesa) { const r = buscarMesa(resto); mesa = r.mesa; numeroMesa = r.numero ?? null; resto = r.resto; }
    const toks = resto.split(" ").filter(Boolean);
    const grupos = [];
    let actual = null;
    const cerrar = () => { if (actual && actual.palabras.length) grupos.push(actual); actual = null; };
    for (let i = 0; i < toks.length; i++) {
      const t = toks[i], n = numDe(t);
      const sig = toks[i + 1];
      if (t === ",") { cerrar(); continue; }
      if ((t === "y" || t === "e" || t === "mas") && (sig === undefined || numDe(sig) != null || sig === ","
          || (actual && actual.palabras.length && !hayYEnCarta() && buscarProducto(actual.palabras.join(" ")).puntaje >= 0.75))) { cerrar(); continue; }
      if (n != null && n >= 1 && Number.isInteger(n) && (!actual || actual.palabras.length)) { cerrar(); actual = { cantidad: n, palabras: [] }; continue; }
      if (!actual) actual = { cantidad: 1, palabras: [] };
      actual.palabras.push(t);
    }
    cerrar();
    const items = grupos.map((g) => {
      const dicho = g.palabras.join(" ");
      const r = buscarProducto(dicho);
      return { dicho, cantidad: Math.min(Math.max(1, g.cantidad), 99), productoId: r.producto ? r.producto.id : null, nota: r.nota, dudoso: r.dudoso };
    });
    return { mesa, numeroMesa, items };
  }

  /* ---------- Ventana de revisión ---------- */
  let modo = "salon";             // "salon": se elige la mesa; "mesa": ya hay una mesa abierta
  let filas = [];
  let rec = null, escuchando = false, textoFinal = "";

  const opcionesProductos = (sel) => {
    const porCat = new Map();
    productos.forEach((p) => { const c = nombreCategoria(p) || "Sin categoría"; if (!porCat.has(c)) porCat.set(c, []); porCat.get(c).push(p); });
    let html = `<option value="">Elige el producto…</option>`;
    porCat.forEach((lista, c) => {
      html += `<optgroup label="${seguro(c)}">` + lista.map((p) =>
        `<option value="${p.id}"${p.id === sel ? " selected" : ""}${disponibleDe(p) <= 0 ? " disabled" : ""}>${seguro(p.nombre)} · ${pesos(p.precio)}${disponibleDe(p) <= 0 ? " (agotado)" : ""}</option>`).join("") + `</optgroup>`;
    });
    return html;
  };
  const opcionesMesas = (sel) => `<option value="">Elige la mesa…</option>` + mesas.filter((m) => !m.mesaCredito)
    .map((m) => `<option value="${m.id}"${sel && m.id === sel.id ? " selected" : ""}>${seguro(m.nombre)} · ${seguro(nombreZona(m))}${estaOcupada(m) ? " (ocupada)" : ""}</option>`).join("");

  function pintar() {
    $("vozFilas").innerHTML = filas.length ? filas.map((f, i) => {
      const p = productoPorId(f.productoId);
      const quedan = p && controlaStock(p) ? disponibleDe(p) : null;
      const alerta = !p ? "Elige el producto" : f.dudoso ? "Revisa este producto" : quedan != null && f.cantidad > quedan ? `Solo quedan ${quedan}` : "";
      return `<div class="voz-fila${alerta ? " voz-alerta" : ""}" data-i="${i}">
        <div class="voz-cant">
          <button type="button" class="voz-menos" aria-label="Quitar una unidad">−</button>
          <input type="number" class="voz-n" min="1" max="99" value="${f.cantidad}" aria-label="Cantidad">
          <button type="button" class="voz-mas" aria-label="Agregar una unidad">+</button>
        </div>
        <div class="voz-prod">
          <select class="voz-sel" aria-label="Producto">${opcionesProductos(f.productoId)}</select>
          <small>${f.dicho ? `Escuché: «${seguro(f.dicho)}»` : "Agregado a mano"}${f.nota ? ` · Nota: ${seguro(f.nota)}` : ""}${alerta ? ` · <b>${seguro(alerta)}</b>` : ""}</small>
        </div>
        <button type="button" class="voz-quitar" aria-label="Quitar producto">×</button>
      </div>`;
    }).join("") : `<p class="ayuda">No entendí productos de la carta. Dicta de nuevo o agrégalos a mano.</p>`;
    const total = filas.reduce((s, f) => s + (productoPorId(f.productoId)?.precio || 0) * f.cantidad, 0);
    $("vozTotal").textContent = pesos(total);
  }

  $("vozFilas").addEventListener("click", (e) => {
    const fila = e.target.closest(".voz-fila"); if (!fila) return;
    const f = filas[Number(fila.dataset.i)];
    if (e.target.closest(".voz-menos")) f.cantidad = Math.max(1, f.cantidad - 1);
    else if (e.target.closest(".voz-mas")) f.cantidad = Math.min(99, f.cantidad + 1);
    else if (e.target.closest(".voz-quitar")) filas.splice(Number(fila.dataset.i), 1);
    else return;
    pintar();
  });
  $("vozFilas").addEventListener("change", (e) => {
    const fila = e.target.closest(".voz-fila"); if (!fila) return;
    const f = filas[Number(fila.dataset.i)];
    if (e.target.matches(".voz-sel")) { f.productoId = e.target.value ? Number(e.target.value) : null; f.dudoso = false; }
    if (e.target.matches(".voz-n")) f.cantidad = Math.min(99, Math.max(1, Math.round(Number(e.target.value) || 1)));
    pintar();
  });
  $("vozAgregar").addEventListener("click", () => { filas.push({ dicho: "", cantidad: 1, productoId: null, nota: "", dudoso: false }); pintar(); });

  function aplicarTexto(texto) {
    const r = interpretar(texto, modo === "salon");
    $("vozEscuchado").textContent = texto ? `«${texto}»` : "";
    if (modo === "salon" && r.mesa) $("vozMesa").innerHTML = opcionesMesas(r.mesa);
    $("vozMesaAviso").textContent = modo === "salon" && !r.mesa && r.numeroMesa != null ? `No encontré la mesa ${r.numeroMesa}; elígela en la lista.` : "";
    filas = filas.concat(r.items);
    const notas = r.items.filter((i) => i.nota && i.productoId).map((i) => `${productoPorId(i.productoId).nombre}: ${i.nota}`);
    if (notas.length) $("vozNota").value = [$("vozNota").value.trim(), ...notas].filter(Boolean).join("; ").slice(0, 120);
    pintar();
  }

  /* ---------- Micrófono ---------- */
  function estadoMic(on, texto) {
    escuchando = on;
    $("vozMic").classList.toggle("escuchando", on);
    $("vozMic").setAttribute("aria-pressed", on ? "true" : "false");
    $("vozMicTexto").textContent = on ? "Escuchando… toca para terminar" : "Toca y dicta el pedido";
    if (texto != null) $("vozEnVivo").textContent = texto;
  }
  function empezar() {
    if (!SR) return;
    textoFinal = "";
    rec = new SR();
    rec.lang = "es-CO";
    rec.interimResults = true;
    rec.continuous = true;
    rec.maxAlternatives = 1;
    rec.onresult = (e) => {
      let fin = "", vivo = "";
      for (let i = 0; i < e.results.length; i++) {
        if (e.results[i].isFinal) fin += e.results[i][0].transcript + " ";
        else vivo += e.results[i][0].transcript;
      }
      textoFinal = fin.trim();
      $("vozEnVivo").textContent = (textoFinal + " " + vivo).trim();
    };
    rec.onerror = (e) => {
      const msg = e.error === "not-allowed" || e.error === "service-not-allowed" ? "Permite el micrófono en el navegador para dictar."
        : e.error === "no-speech" ? "No escuché nada. Intenta de nuevo." : e.error === "network" ? "Sin internet: el dictado necesita conexión." : "";
      if (msg) $("vozError").textContent = msg;
    };
    rec.onend = () => {
      const t = textoFinal || $("vozEnVivo").textContent.trim();
      estadoMic(false, "");
      rec = null;
      if (t) aplicarTexto(t);
    };
    $("vozError").textContent = "";
    try { rec.start(); estadoMic(true, ""); } catch { estadoMic(false); }
  }
  const terminar = () => { if (rec) rec.stop(); };
  $("vozMic").addEventListener("click", () => (escuchando ? terminar() : empezar()));

  /* Escribir en vez de dictar (sirve sin micrófono o con mucho ruido) */
  $("vozEscribir").addEventListener("submit", (e) => {
    e.preventDefault();
    const t = $("vozTexto").value.trim();
    if (t) { aplicarTexto(t); $("vozTexto").value = ""; }
  });

  /* ---------- Abrir y cerrar ---------- */
  function abrir(enMesa) {
    if (!exigir("tomarPedidos")) return;
    if (!productos.length) return mostrarAviso("Primero crea productos");
    modo = enMesa ? "mesa" : "salon";
    filas = [];
    $("vozTitulo").textContent = enMesa ? `Dictar pedido · ${mesaActual.nombre}` : "Dictar pedido";
    $("vozMesaBloque").hidden = !!enMesa;
    $("vozMesa").innerHTML = opcionesMesas(null);
    $("vozMesaAviso").textContent = "";
    $("vozNota").value = "";
    $("vozEscuchado").textContent = "";
    $("vozEnVivo").textContent = "";
    $("vozError").textContent = SR ? "" : "Este navegador no permite dictar. Escribe el pedido abajo o usa Chrome.";
    $("vozMic").hidden = !SR;
    $("vozMicTexto").hidden = !SR;
    $("vozAyudaEjemplo").textContent = enMesa ? "Ejemplo: «dos águilas, una hamburguesa sin cebolla»" : "Ejemplo: «mesa 5, dos águilas, una póker, una hamburguesa sin cebolla»";
    pintar();
    dlg.showModal();
    if (SR) empezar();
  }
  dlg.addEventListener("close", () => { if (rec) { rec.onend = null; rec.abort(); rec = null; } estadoMic(false, ""); });
  $("vozCancelar").addEventListener("click", () => { dlg.close(); mostrarAviso("Dictado cancelado"); });
  $("vozCerrar").addEventListener("click", () => { dlg.close(); mostrarAviso("Dictado cancelado"); });

  /* ---------- Pasar a la confirmación normal del pedido ---------- */
  $("vozContinuar").addEventListener("click", () => {
    if (!exigir("tomarPedidos")) return;
    if (!filas.length) return mostrarAviso("Agrega productos primero");
    if (filas.some((f) => !productoPorId(f.productoId))) { $("vozError").textContent = "Hay productos sin elegir: elígelos o quítalos."; return; }
    let mesa = mesaActual;
    if (modo === "salon") {
      mesa = mesas.find((m) => m.id === Number($("vozMesa").value));
      if (!mesa) { $("vozError").textContent = "Elige la mesa del pedido."; $("vozMesa").focus(); return; }
    }
    // Unir repetidos y respetar el inventario
    const unidos = new Map();
    filas.forEach((f) => unidos.set(f.productoId, (unidos.get(f.productoId) || 0) + f.cantidad));
    const nota = $("vozNota").value.trim();
    dlg.close();
    if (modo === "salon") abrirMesa(mesa);
    if (!modal.open || mesaActual !== mesa) return;
    unidos.forEach((cant, id) => {
      const p = productoPorId(id); if (!p || disponibleDe(p) <= 0) return;
      const item = carrito.find((i) => i.productoId === id);
      if (item) item.cantidad += cant;
      else carrito.push({ productoId: p.id, nombre: p.nombre, precio: p.precio, cantidad: cant });
    });
    if (nota) $("notaComanda").value = [$("notaComanda").value.trim(), nota].filter(Boolean).join("; ").slice(0, 120);
    pintarCarrito();
    $("botonHacerPedido").click();          // abre la confirmación de siempre: ahí se anota, va a comandas y sale del inventario
  });

  $("botonDictar")?.addEventListener("click", () => abrir(false));
  $("botonDictarMesa")?.addEventListener("click", () => abrir(true));

  window.__vozInterpretar = interpretar;   // para pruebas
})();
