"""Inserta el pedido por voz en gastrobarpossystem/index.html (reemplazos exactos sobre la versión publicada).
Uso: python3 insertar.py entrada.html voz.js salida.html"""
import sys

src, js_path, dst = sys.argv[1:4]
t = open(src, encoding="utf8").read()
js = open(js_path, encoding="utf8").read()

def una(viejo, nuevo):
    global t
    assert t.count(viejo) == 1, (viejo[:60], t.count(viejo))
    t = t.replace(viejo, nuevo)

MIC = '<svg viewBox="0 0 24 24" aria-hidden="true" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>'

# 1) Botón en el plano del salón (visible para quien toma pedidos)
una('''        <div class="acciones" data-permiso="gestionarMesas">
          <button class="boton" id="botonAgregarMesa">''',
    f'''        <div class="acciones-voz" data-permiso="tomarPedidos">
          <button class="boton boton-voz" id="botonDictar" type="button">{MIC}<span>Dictar pedido</span></button>
        </div>
        <div class="acciones" data-permiso="gestionarMesas">
          <button class="boton" id="botonAgregarMesa">''')

# 2) Botón dentro de la mesa, junto a "Hacer pedido"
una('<button class="boton boton-ancho" id="botonHacerPedido">Hacer pedido</button>',
    f'<button type="button" class="boton boton-secundario boton-ancho boton-voz-mesa" id="botonDictarMesa">{MIC}<span>Dictar pedido</span></button>\n'
    '            <button class="boton boton-ancho" id="botonHacerPedido">Hacer pedido</button>')

# 3) Ventana de revisión del dictado
DLG = f'''
  <dialog class="dialogo dialogo-voz" id="dlgVoz" aria-labelledby="vozTitulo">
    <div class="dialogo-cabecera">
      <h2 id="vozTitulo">Dictar pedido</h2>
      <button type="button" class="boton-cerrar" id="vozCerrar" aria-label="Cerrar">×</button>
    </div>
    <p class="ayuda" id="vozAyudaEjemplo"></p>
    <button type="button" class="voz-mic" id="vozMic" aria-pressed="false">{MIC}</button>
    <p class="voz-mic-texto" id="vozMicTexto">Toca y dicta el pedido</p>
    <p class="voz-envivo" id="vozEnVivo" aria-live="polite"></p>
    <p class="error" id="vozError" role="alert"></p>
    <form class="voz-escribir" id="vozEscribir">
      <input type="text" id="vozTexto" maxlength="300" placeholder="O escribe: mesa 5, 2 águilas, 1 póker" aria-label="Escribir el pedido">
      <button type="submit" class="boton boton-secundario">Interpretar</button>
    </form>
    <div id="vozMesaBloque">
      <label class="campo">Mesa
        <select id="vozMesa"></select>
      </label>
      <p class="voz-aviso" id="vozMesaAviso"></p>
    </div>
    <p class="voz-escuchado" id="vozEscuchado"></p>
    <h3 class="voz-sub">Revisa y corrige el pedido</h3>
    <div class="voz-filas" id="vozFilas"></div>
    <button type="button" class="boton boton-secundario" id="vozAgregar">+ Agregar producto</button>
    <label class="campo">Nota para cocina (opcional)
      <input type="text" id="vozNota" maxlength="120" placeholder="Ej: sin cebolla, término medio">
    </label>
    <p class="voz-total">Total estimado: <strong id="vozTotal">$ 0</strong></p>
    <div class="acciones">
      <button type="button" class="boton boton-secundario" id="vozCancelar">Cancelar</button>
      <button type="button" class="boton" id="vozContinuar">Revisar y confirmar</button>
    </div>
  </dialog>
'''
una('  <dialog class="modal-mesa" id="modalMesa" aria-labelledby="mTitulo">', DLG + '\n  <dialog class="modal-mesa" id="modalMesa" aria-labelledby="mTitulo">')

# 4) Estilos
CSS = '''
/* ===== Pedido por voz ===== */
.boton-voz, .boton-voz-mesa { display: inline-flex; align-items: center; justify-content: center; gap: 8px; }
.boton-voz-mesa { margin-bottom: 8px; }
.acciones-voz { display: flex; margin-left: auto; }
.dialogo-voz { width: min(640px, 96vw); max-height: 94vh; overflow-y: auto; }
.voz-mic { display: block; margin: 10px auto 4px; width: 76px; height: 76px; border-radius: 50%; border: 0; background: var(--acc); color: #fff; cursor: pointer; box-shadow: 0 10px 24px -8px rgba(31,111,235,.7); }
.voz-mic svg { width: 34px; height: 34px; }
.voz-mic.escuchando { background: var(--rojo); animation: vozPulso 1.2s infinite; }
@keyframes vozPulso { 0% { box-shadow: 0 0 0 0 rgba(209,52,74,.55); } 100% { box-shadow: 0 0 0 18px rgba(209,52,74,0); } }
@media (prefers-reduced-motion: reduce) { .voz-mic.escuchando { animation: none; } }
.voz-mic-texto { text-align: center; font-weight: 600; margin: 0 0 6px; }
.voz-envivo { min-height: 1.4em; text-align: center; color: var(--gris-texto); font-style: italic; margin: 0 0 6px; }
.voz-escribir { display: flex; gap: 8px; margin: 6px 0 12px; }
.voz-escribir input { flex: 1; min-width: 0; min-height: 44px; padding: 0 12px; border: 1px solid var(--borde); border-radius: 8px; font: inherit; }
.voz-aviso { color: var(--ambar); font-size: .9em; margin: 4px 0 0; }
.voz-escuchado { color: var(--gris-texto); font-size: .9em; margin: 8px 0; }
.voz-sub { font-size: 1rem; margin: 12px 0 8px; }
.voz-filas { display: flex; flex-direction: column; gap: 8px; margin-bottom: 10px; }
.voz-fila { display: grid; grid-template-columns: auto 1fr auto; gap: 10px; align-items: center; padding: 10px; border: 1px solid var(--gris-linea); border-radius: 10px; background: var(--blanco); }
.voz-fila.voz-alerta { border-color: var(--ambar); background: #FFF8E6; }
.voz-fila small { display: block; color: var(--gris-texto); margin-top: 4px; overflow-wrap: anywhere; }
.voz-fila small b { color: var(--ambar); }
.voz-cant { display: flex; align-items: center; gap: 4px; }
.voz-cant button, .voz-quitar { width: 40px; height: 40px; border-radius: 8px; border: 1px solid var(--borde); background: var(--blanco); font-size: 1.2rem; cursor: pointer; }
.voz-n { width: 48px; height: 40px; text-align: center; border: 1px solid var(--borde); border-radius: 8px; font: inherit; }
.voz-sel { width: 100%; min-height: 40px; border: 1px solid var(--borde); border-radius: 8px; font: inherit; padding: 0 8px; background: var(--blanco); }
.voz-total { text-align: right; margin: 10px 0; }
#vozAgregar { margin-bottom: 14px; }
@media (max-width: 640px) {
  #botonDictar { position: fixed; right: 16px; bottom: calc(84px + env(safe-area-inset-bottom)); z-index: 30; border-radius: 999px; min-height: 56px; padding: 0 20px; box-shadow: 0 10px 24px -8px rgba(15,27,45,.55); }
  .voz-fila { grid-template-columns: 1fr auto; }
  .voz-prod { grid-column: 1 / -1; grid-row: 1; }
}
'''
i = t.find('</style>')
assert i > 0
t = t[:i] + CSS + t[i:]

# 5) Código: al final del último script
j = t.rfind('</script>')
t = t[:j] + '\n' + js + '\n' + t[j:]

open(dst, 'w', encoding='utf8').write(t)
print('ok', len(t))
