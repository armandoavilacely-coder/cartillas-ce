"""Buscador de productos en Compras > «Agregar producto a la compra».
Uso: python3 insertar_busca.py entrada.html salida.html (reemplazos exactos sobre la versión publicada)"""
import sys

src, dst = sys.argv[1:3]
t = open(src, encoding="utf8").read()

def una(viejo, nuevo):
    global t
    assert t.count(viejo) == 1, (viejo[:70], t.count(viejo))
    t = t.replace(viejo, nuevo)

una('''            <label class="campo">Producto
              <select id="compraProducto"></select>
            </label>''',
    '''            <label class="campo">Buscar producto
              <input type="search" id="compraBuscar" class="buscador" placeholder="Escribe parte del nombre: cordilleras, negra…" autocomplete="off" aria-describedby="compraBuscarInfo">
            </label>
            <p class="compra-buscar-info" id="compraBuscarInfo" aria-live="polite"></p>
            <label class="campo">Producto
              <select id="compraProducto"></select>
            </label>''')

CSS = '''
/* ===== Buscador de productos en Compras ===== */
.compra-buscar-info { margin: -4px 0 2px; font-size: 0.82rem; color: var(--gris-texto); min-height: 1em; }
.compra-buscar-info.sin { color: var(--rojo); }
'''
i = t.find('</style>')
t = t[:i] + CSS + t[i:]

JS = r'''
/* =========================================================
   Compras: buscador de productos. Filtra la lista «Producto» mientras se escribe
   (sin tildes ni mayúsculas, por varias palabras) y elige la primera coincidencia,
   lo que llena el costo sugerido igual que al elegirlo a mano.
   ========================================================= */
(() => {
  const caja = $("compraBuscar"), sel = $("compraProducto"), info = $("compraBuscarInfo");
  if (!caja || !sel) return;
  const sinTildes = (s) => String(s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
  let todas = [];                                   // copia completa de las opciones tras cada repintado

  function guardarOpciones() { todas = [...sel.options].map((o) => ({ value: o.value, text: o.textContent })); }
  function filtrar(elegir) {
    const q = sinTildes(caja.value).trim();
    const palabras = q.split(/\s+/).filter(Boolean);
    const antes = sel.value;
    const lista = palabras.length ? todas.filter((o) => o.value && palabras.every((w) => sinTildes(o.text).includes(w))) : todas;
    sel.innerHTML = lista.length
      ? lista.map((o) => `<option value="${seguro(o.value)}">${seguro(o.text)}</option>`).join("")
      : `<option value="">Ningún producto coincide</option>`;
    info.classList.toggle("sin", palabras.length > 0 && !lista.length);
    info.textContent = !palabras.length ? "" : lista.length ? `${lista.length} ${lista.length === 1 ? "producto coincide" : "productos coinciden"}` : "Ningún producto coincide con la búsqueda.";
    if (lista.some((o) => o.value === antes)) sel.value = antes;
    if (elegir && lista.length && sel.value && (sel.value !== antes || !$("compraCosto").value)) sel.dispatchEvent(new Event("change"));
  }

  const pintarPrevio = pintarCompras;
  pintarCompras = function () {
    pintarPrevio.apply(this, arguments);
    guardarOpciones();
    if (caja.value.trim()) filtrar(false);
  };
  guardarOpciones();
  caja.addEventListener("input", () => filtrar(true));
  caja.addEventListener("keydown", (e) => {
    if (e.key === "Enter") { e.preventDefault(); if (sel.value) $("compraCantidad").focus(); }
  });
  /* Al agregar la línea se limpia la búsqueda para el siguiente producto */
  $("botonAgregarLineaCompra").addEventListener("click", () => {
    setTimeout(() => { if (!$("errorCompra").textContent) { caja.value = ""; filtrar(false); } }, 0);
  });
  /* «Comprar» desde Inventario elige el producto: se limpia la búsqueda para que aparezca */
  $("tablaExistencias").addEventListener("click", (e) => {
    if (e.target.dataset.comprar && caja.value) { const id = e.target.dataset.comprar; caja.value = ""; filtrar(false); sel.value = id; }
  }, true);
})();
'''
j = t.rfind('</script>')
t = t[:j] + JS + '\n' + t[j:]
open(dst, 'w', encoding='utf8').write(t)
print('ok', len(t))
