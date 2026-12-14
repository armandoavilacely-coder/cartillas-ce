"""Pone las pestañas «Tomar pedido» / «Cuenta de la mesa» dentro de la barra oscura de la mesa (al lado del nombre), en computador.
Uso: python3 insertar_cabecera.py entrada.html salida.html"""
import sys
src, dst = sys.argv[1:3]
t = open(src, encoding="utf8").read()

CSS = '''
/* ===== Pestañas de la mesa dentro de la barra oscura (computador) ===== */
@media (min-width: 1001px) {
  .modal-mesa .modal-cabecera:has(#vistasMesa) { grid-template-columns: auto auto minmax(0, 1fr) auto; }
  .modal-cabecera .vistas-mesa { grid-template-columns: repeat(2, minmax(0, 300px)); justify-content: center; background: transparent; border: 0; padding: 0; gap: 8px; }
  .modal-cabecera .vm-tab { min-height: 46px; padding: 6px 12px; color: #C9D6EA; border: 1px solid rgba(255,255,255,.22); background: rgba(255,255,255,.06); }
  .modal-cabecera .vm-tab:hover { background: rgba(255,255,255,.14); }
  .modal-cabecera .vm-tab small { opacity: .8; }
  .modal-cabecera .vm-tab .vm-total { color: #fff; }
  .modal-cabecera .vm-tab[aria-selected="true"] { background: var(--blanco); color: var(--negro); border-color: var(--blanco); box-shadow: none; }
  .modal-cabecera .vm-tab[aria-selected="true"] .vm-total { color: var(--negro); }
}
@media (min-width: 1001px) and (max-width: 1250px) { .modal-cabecera .vm-tab small { display: none; } }
'''
i = t.find('</style>'); assert i > 0
t = t[:i] + CSS + t[i:]

JS = r'''
/* Pestañas de la mesa al lado del nombre, dentro de la barra oscura */
(() => {
  const vm = $("vistasMesa"), cab = document.querySelector("#modalMesa .modal-cabecera"), cerrar = $("botonCerrarModal");
  if (vm && cab && cerrar && cerrar.parentElement === cab) cab.insertBefore(vm, cerrar);
})();
'''
j = t.rfind('</script>')
t = t[:j] + JS + '\n' + t[j:]
open(dst, 'w', encoding='utf8').write(t)
print('ok', len(t))
