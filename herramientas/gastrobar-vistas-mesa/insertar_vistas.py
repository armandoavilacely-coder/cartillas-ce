"""Separa en computador la ventana de la mesa en dos pestañas: «Tomar pedido» y «Cuenta de la mesa».
Uso: python3 insertar_vistas.py entrada.html salida.html  (reemplazos exactos sobre la versión publicada)"""
import sys

src, dst = sys.argv[1:3]
t = open(src, encoding="utf8").read()

def una(viejo, nuevo):
    global t
    assert t.count(viejo) == 1, (viejo[:70], t.count(viejo))
    t = t.replace(viejo, nuevo)

# 1) Barra de pestañas para computador (en celular sigue la barra Menú / Pedido / Cuenta de siempre)
BARRA = '''    <div class="vistas-mesa" id="vistasMesa" role="tablist" aria-label="Qué quieres hacer en esta mesa">
      <button type="button" role="tab" class="vm-tab" data-vm="pedido" id="vmPedido" aria-selected="true">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h10"/><circle cx="19" cy="17" r="2.2"/></svg>
        <span class="vm-txt"><b>Tomar pedido</b><small id="vmPedidoSub">Elige productos y envíalos a cocina</small></span>
        <span class="vm-badge" id="vmPedidoN" hidden></span>
      </button>
      <button type="button" role="tab" class="vm-tab" data-vm="cuenta" id="vmCuenta" aria-selected="false">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/></svg>
        <span class="vm-txt"><b>Cuenta de la mesa</b><small id="vmCuentaSub">Lo consumido, descuentos y cobro</small></span>
        <span class="vm-total" id="vmCuentaTotal"></span>
      </button>
    </div>
    <div class="modulos">'''
una('''    <div class="modulos">
      <!-- ========== MÓDULO 1: TOMAR PEDIDO ========== -->''', BARRA + '''
      <!-- ========== MÓDULO 1: TOMAR PEDIDO ========== -->''')

# 2) Atajo dentro de la cuenta para volver a pedir
una('''        <div class="cuenta-acciones">
          <button class="boton boton-secundario" id="botonResumen">Revisar consumo</button>''',
    '''        <div class="cuenta-acciones">
          <button class="boton boton-secundario vm-solo-esc" id="vmIrPedido" type="button" data-permiso="tomarPedidos">+ Agregar productos</button>
          <button class="boton boton-secundario" id="botonResumen">Revisar consumo</button>''')

CSS = '''
/* ===== Ventana de la mesa en computador: «Tomar pedido» y «Cuenta de la mesa» por separado ===== */
.vistas-mesa, .vm-solo-esc { display: none; }
@media (min-width: 1001px) {
  .vm-solo-esc { display: inline-flex; }
  .modal-mesa[open] { display: flex; flex-direction: column; }
  .modal-mesa[open] .modulos { flex: 1 1 auto; min-height: 0; }
  .vistas-mesa { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; padding: 10px 16px; background: var(--gris-suave); border-bottom: 1px solid var(--gris-linea); }
  .vm-tab { display: flex; align-items: center; gap: 12px; text-align: left; padding: 10px 14px; border-radius: 12px; border: 2px solid transparent; background: transparent; color: var(--gris-texto); cursor: pointer; min-height: 56px; font: inherit; }
  .vm-tab:hover { background: var(--blanco); }
  .vm-tab svg { width: 26px; height: 26px; flex: none; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
  .vm-tab .vm-txt { display: flex; flex-direction: column; line-height: 1.2; flex: 1; min-width: 0; }
  .vm-tab b { font-size: 1.02rem; color: inherit; }
  .vm-tab small { font-size: 0.8rem; opacity: .85; }
  .vm-tab[aria-selected="true"] { background: var(--blanco); color: var(--negro); border-color: var(--acc); box-shadow: 0 2px 8px rgba(15,27,45,.12); }
  .vm-tab[aria-selected="true"] svg { color: var(--acc); }
  .vm-badge { background: var(--acc); color: #fff; font-weight: 700; font-size: .8rem; border-radius: 999px; padding: 2px 9px; }
  .vm-badge.pendiente { background: var(--ambar); }
  .vm-total { font-weight: 800; font-size: 1.05rem; font-variant-numeric: tabular-nums; color: var(--negro); white-space: nowrap; }
  /* Tomar pedido: menú y pedido nuevo; la cuenta no se muestra */
  .modal-mesa[data-vm="pedido"] .modulos > .modulo + .modulo { display: none !important; }
  /* Cuenta: solo la cuenta, centrada y más legible */
  .modal-mesa[data-vm="cuenta"] .modulos > .modulo:first-child { display: none !important; }
  .modal-mesa[data-vm="cuenta"] .modulos { display: block !important; overflow-y: auto; }
  .modal-mesa[data-vm="cuenta"] .modulos > .modulo + .modulo { max-width: 980px; margin: 0 auto; border-left: 0 !important; overflow: visible; }
}
@container (min-width: 1040px) {
  .modal-mesa[data-vm="pedido"][open] .modulos { grid-template-columns: minmax(0, 1fr) minmax(320px, 0.55fr); }
  .modal-mesa[data-vm="pedido"] .carrito { margin-inline: 4px 16px; }
}
'''
i = t.find('</style>')
t = t[:i] + CSS + t[i:]

JS = r'''
/* =========================================================
   Ventana de la mesa en computador: dos pestañas claras
   «Tomar pedido» (menú + pedido nuevo) y «Cuenta de la mesa» (consumo y cobro).
   En celular se mantiene la barra Menú / Pedido / Cuenta.
   ========================================================= */
(() => {
  const ventana = $("modalMesa");
  if (!ventana || !$("vistasMesa")) return;
  const esEscritorio = () => matchMedia("(min-width: 1001px)").matches;

  function ponerVista(v) {
    ventana.dataset.vm = v;
    document.querySelectorAll("#vistasMesa .vm-tab").forEach((b) => b.setAttribute("aria-selected", b.dataset.vm === v ? "true" : "false"));
    ventana.querySelectorAll(".modulos, .modulos > .modulo").forEach((m) => (m.scrollTop = 0));
    if (v === "pedido" && esEscritorio() && puede("tomarPedidos")) $("buscarProducto").focus({ preventScroll: true });
  }
  document.querySelectorAll("#vistasMesa .vm-tab").forEach((b) => b.addEventListener("click", () => {
    if (b.dataset.vm === "pedido" && !puede("tomarPedidos")) return mostrarAviso("No tienes permiso");
    ponerVista(b.dataset.vm);
  }));
  $("vmIrPedido").addEventListener("click", () => ponerVista("pedido"));

  /* Indicadores: unidades del pedido sin confirmar y total de la cuenta */
  function indicadores() {
    if (!mesaActual) return;
    const n = carrito.reduce((s, l) => s + (Number(l.cantidad) || 0), 0);
    const badge = $("vmPedidoN");
    badge.hidden = !n;
    badge.textContent = n ? `${n} sin confirmar` : "";
    badge.classList.toggle("pendiente", n > 0);
    const lineas = mesaActual.pedidos.length;
    $("vmCuentaTotal").textContent = lineas ? $("cuentaAPagar").textContent : "";
    $("vmCuentaSub").textContent = lineas ? `${lineas} ${lineas === 1 ? "línea" : "líneas"} en la cuenta` : "La mesa aún no tiene consumo";
  }
  new MutationObserver(indicadores).observe($("carritoLista"), { childList: true, subtree: true, characterData: true });
  new MutationObserver(indicadores).observe($("cuentaAPagar"), { childList: true, subtree: true, characterData: true });

  /* Al abrir: mesa libre → Tomar pedido; con consumo → Cuenta (según los permisos de quien entra) */
  const abrirPrevio = abrirMesa;
  abrirMesa = function (mesa) {
    abrirPrevio.call(this, mesa);
    if (!modal.open || mesaActual !== mesa) return;
    const pide = puede("tomarPedidos");
    const cobra = puede("facturar|enviarCredito|cobrarCreditos|aplicarDescuentos|moverPedidos|cancelarPedidos");
    ponerVista(!pide ? "cuenta" : !cobra ? "pedido" : (estaOcupada(mesa) || mesa.mesaCredito) ? "cuenta" : "pedido");
    indicadores();
  };

  /* Al confirmar un pedido se pasa a la cuenta para ver lo anotado */
  $("botonConfirmarPedido").addEventListener("click", () => {
    setTimeout(() => { if (modal.open && esEscritorio() && !carrito.length) { ponerVista("cuenta"); indicadores(); } }, 0);
  });

  /* Si se cierra con productos sin confirmar, avisar (se pierden, igual que antes) */
  window.__vistaMesa = ponerVista;
})();
'''
j = t.rfind('</script>')
t = t[:j] + JS + '\n' + t[j:]

open(dst, 'w', encoding='utf8').write(t)
print('ok', len(t))
