import sys
p="pub/gastrobarpossystem/index.html"
s=open(p,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a))
    s=s.replace(a,b)

# 1. menú
rep('''            <li><button>Ventas</button></li>
            <li><button>Pedidos</button></li>
          </ul>''','''            <li data-permiso="verDashboard"><button data-vista="estadisticas" data-pestana="ventas">Ventas</button></li>
            <li data-permiso="verDashboard"><button data-vista="estadisticas" data-pestana="pedidos">Pedidos</button></li>
          </ul>''')

# 2. vista HTML
rep('''    <!-- ===================== VISTA: PRODUCTOS ===================== -->''','''    <!-- ===================== VISTA: ESTADÍSTICAS ===================== -->
    <section class="vista" id="vista-estadisticas" hidden>
      <div class="barra-herramientas">
        <div>
          <h1 id="estTitulo">Estadísticas de ventas</h1>
          <p class="ayuda" id="estSub"></p>
        </div>
        <div class="acciones">
          <div class="segmentos" id="estPestanas" role="group" aria-label="Tipo de estadística">
            <button type="button" data-t="ventas" class="on">Ventas</button>
            <button type="button" data-t="pedidos">Pedidos</button>
          </div>
          <div class="segmentos" id="estPeriodos" role="group" aria-label="Período">
            <button type="button" data-p="hoy">Hoy</button>
            <button type="button" data-p="ayer">Ayer</button>
            <button type="button" data-p="7" class="on">7 días</button>
            <button type="button" data-p="30">30 días</button>
            <button type="button" data-p="mes">Este mes</button>
          </div>
          <button class="boton boton-secundario" id="estDescargar" type="button">Descargar (CSV)</button>
        </div>
      </div>
      <div id="estContenido"></div>
    </section>

    <!-- ===================== VISTA: PRODUCTOS ===================== -->''')

# 3. registros de vista
rep('''  dashboard: "Dashboard abierto",''','''  dashboard: "Dashboard abierto",
  estadisticas: "Estadísticas abiertas",''')
rep('''  dashboard: "verDashboard",
  productos:''','''  dashboard: "verDashboard",
  estadisticas: "verDashboard",
  productos:''')
rep('''  dashboard: () => { dibujarMesas(); pintarDashboard(); },''','''  dashboard: () => { dibujarMesas(); pintarDashboard(); },
  estadisticas: () => pintarEstadisticas(),''')
rep('''        mostrarVista(vista, { ancla });
      }''','''        if (boton.dataset.pestana) estPestana = boton.dataset.pestana;
        mostrarVista(vista, { ancla });
      }''')

# 4. lógica
js = r'''
/* ---------- ESTADÍSTICAS (Ventas y Pedidos) ---------- */
let estPestana = "ventas", estPeriodo = "7";
function datosEstadisticas() {
  const rg = rangoDashboard(estPeriodo), dur = +rg.hasta - +rg.desde;
  const antDesde = rg.antDesde || new Date(+rg.desde - dur), antHasta = rg.desde;
  const a = resumenPeriodo(rg.desde, rg.hasta), b = resumenPeriodo(antDesde, antHasta);
  const canc = cancelados.filter((c) => new Date(c.canceladoEn) >= rg.desde && new Date(c.canceladoEn) < rg.hasta);
  return { rg, a, b, canc };
}
function barrasSimples(cols, formato) {
  const max = Math.max(...cols.map((c) => c.v)) || 1;
  return `<div class="barras" role="img">${cols.map((c) => `<div class="col ${c.v ? "" : "cero"}" title="${seguro(c.t)}">${c.v ? `<b>${formato(c.v)}</b>` : ""}<i style="height:${Math.max(c.v ? 4 : 2, (c.v / max) * 100)}%"></i></div>`).join("")}</div><div class="barras-ejes">${cols.map((c) => `<span>${seguro(c.et)}</span>`).join("")}</div>`;
}
const compacto = (v) => (v >= 1e6 ? (v / 1e6).toFixed(1).replace(".0", "") + " M" : v >= 1e3 ? Math.round(v / 1e3) + " k" : String(Math.round(v)));
function pintarEstadisticas() {
  const cont = $("estContenido"); if (!cont) return;
  const { rg, a, b, canc } = datosEstadisticas();
  const esVentas = estPestana === "ventas";
  document.querySelectorAll("#estPestanas button").forEach((x) => x.classList.toggle("on", x.dataset.t === estPestana));
  document.querySelectorAll("#estPeriodos button").forEach((x) => x.classList.toggle("on", x.dataset.p === estPeriodo));
  $("estTitulo").textContent = esVentas ? "Estadísticas de ventas" : "Estadísticas de pedidos";
  $("estSub").textContent = `Resultados de ${rg.nombre}, comparados con ${rg.ant}.`;
  const kpi = (et, v, d, c) => `<div class="dash-kpi"><span class="et">${et}</span><span class="v">${v}</span>${d ? `<span class="d ${c || ""}">${d}</span>` : ""}</div>`;
  if (!a.docs.length && !canc.length) { cont.innerHTML = '<div class="dash-tarjeta"><p class="dash-vacio">Aún no hay ventas en este período. Cuando se cobren cuentas, aquí verás las estadísticas.</p></div>'; return; }
  const porSemana = Array(7).fill(0), cuentasSemana = Array(7).fill(0), porHora = a.porHora;
  a.docs.forEach((f) => { const d = new Date(f.fecha).getDay(); porSemana[d] += f.total; cuentasSemana[d]++; });
  const orden = [1, 2, 3, 4, 5, 6, 0];
  const colsSemana = orden.map((d) => ({ et: DIAS_SEMANA[d].slice(0, 3), v: porSemana[d], t: `${DIAS_SEMANA[d]}: ${pesos(porSemana[d])} en ${cuentasSemana[d]} cuentas` }));
  const mejorDia = orden.slice().sort((x, y) => porSemana[y] - porSemana[x])[0];
  const horas = porHora.map((v, i) => ({ i, v })).filter((x) => x.v > 0);
  const i0 = horas.length ? Math.max(0, horas[0].i - 1) : 0, i1 = horas.length ? Math.min(23, horas[horas.length - 1].i + 1) : 0;
  const colsHora = []; for (let i = i0; i <= i1 && horas.length; i++) colsHora.push({ et: String(i).padStart(2, "0"), v: porHora[i], t: `${hora12(String(i).padStart(2, "0") + ":00")}: ${pesos(porHora[i])}` });
  const horaPico = horas.slice().sort((x, y) => y.v - x.v)[0];
  const ticket = a.docs.length ? a.ventas / a.docs.length : 0, ticketAnt = b.docs.length ? b.ventas / b.docs.length : 0;
  const vv = variacion(a.ventas, b.ventas), vt = variacion(ticket, ticketAnt), vd = variacion(a.docs.length, b.docs.length);
  if (esVentas) {
    const prods = [...a.productos.values()];
    const top = prods.sort((x, y) => y.val - x.val).slice(0, 10);
    const menos = [...a.productos.values()].sort((x, y) => x.val - y.val).slice(0, 5);
    const pagos = [...a.pagos.entries()].map(([n, val]) => ({ n, val })).sort((x, y) => y.val - x.val);
    const cats = [...a.cats.entries()].map(([n, val]) => ({ n, val })).sort((x, y) => y.val - x.val);
    const porMesa = new Map(); a.docs.forEach((f) => porMesa.set(f.mesa, (porMesa.get(f.mesa) || 0) + f.total));
    const mesasTop = [...porMesa.entries()].map(([n, val]) => ({ n, val })).sort((x, y) => y.val - x.val).slice(0, 6);
    const porUsuario = new Map(); a.docs.forEach((f) => porUsuario.set(f.usuario || "Sin dato", (porUsuario.get(f.usuario || "Sin dato") || 0) + f.total));
    const usuariosTop = [...porUsuario.entries()].map(([n, val]) => ({ n, val })).sort((x, y) => y.val - x.val);
    const prop = a.docs.reduce((s, f) => s + (Number(f.propina) || 0), 0), desc = a.docs.reduce((s, f) => s + (Number(f.descuento) || 0) + (Number(f.descuentoPuntos) || 0), 0);
    const pct = (x) => `${a.ventas ? ((x.val / a.ventas) * 100).toFixed(0) : 0} % de las ventas`;
    cont.innerHTML = `
      <div class="dash-kpis">
        ${kpi("Ventas", pesos(a.ventas), vv.t, vv.c)}
        ${kpi("Cuentas cobradas", a.docs.length, vd.t, vd.c)}
        ${kpi("Ticket promedio", pesos(ticket), vt.t, vt.c)}
        ${kpi("Mejor día de la semana", DIAS_SEMANA[mejorDia], porSemana[mejorDia] ? pesos(porSemana[mejorDia]) : "", "")}
        ${kpi("Hora de más ventas", horaPico ? hora12(String(horaPico.i).padStart(2, "0") + ":00") : "—", horaPico ? pesos(horaPico.v) : "", "")}
        ${kpi("Propinas", pesos(prop), desc ? `Descuentos dados: ${pesos(desc)}` : "", "")}
      </div>
      <div class="dash-rejilla">
        <div class="dash-tarjeta"><h2>Ventas por día de la semana</h2><p class="sub">Qué días vende más el negocio.</p>${barrasSimples(colsSemana, compacto)}</div>
        <div class="dash-tarjeta"><h2>Ventas por hora</h2><p class="sub">En qué horas entra el dinero.</p>${colsHora.length ? barrasSimples(colsHora, compacto) : '<p class="dash-vacio">Sin datos.</p>'}</div>
        <div class="dash-tarjeta"><h2>Productos más vendidos</h2><p class="sub">Por valor vendido.</p>${listaRank(top, (x) => pesos(x.val), (x) => `${x.cant} ${x.cant === 1 ? "unidad" : "unidades"}`)}</div>
        <div class="dash-tarjeta"><h2>Productos que menos se venden</h2><p class="sub">Los de menor valor vendido en el período.</p>${listaRank(menos, (x) => pesos(x.val), (x) => `${x.cant} ${x.cant === 1 ? "unidad" : "unidades"}`)}</div>
        <div class="dash-tarjeta"><h2>Ventas por categoría</h2><p class="sub">Qué línea mueve el negocio.</p>${listaRank(cats, (x) => pesos(x.val), pct)}</div>
        <div class="dash-tarjeta"><h2>Formas de pago</h2><p class="sub">Cómo pagaron los clientes.</p>${listaRank(pagos, (x) => pesos(x.val), pct)}</div>
        <div class="dash-tarjeta"><h2>Ventas por mesa</h2><p class="sub">Las mesas que más facturaron.</p>${listaRank(mesasTop, (x) => pesos(x.val), pct)}</div>
        <div class="dash-tarjeta"><h2>Ventas por persona</h2><p class="sub">Quién cobró las cuentas.</p>${listaRank(usuariosTop, (x) => pesos(x.val), pct)}</div>
      </div>`;
  } else {
    const unidades = a.docs.reduce((s, f) => s + (f.pedidos || []).reduce((t, l) => t + l.cantidad, 0), 0);
    const unidadesAnt = b.docs.reduce((s, f) => s + (f.pedidos || []).reduce((t, l) => t + l.cantidad, 0), 0);
    const lineas = a.docs.reduce((s, f) => s + (f.pedidos || []).length, 0);
    const vu = variacion(unidades, unidadesAnt);
    const valCanc = canc.reduce((s, c) => s + totalLinea(c), 0);
    const motivos = new Map(); canc.forEach((c) => { const m = (c.motivo || "Sin motivo").trim() || "Sin motivo"; motivos.set(m, (motivos.get(m) || 0) + 1); });
    const motivosLista = [...motivos.entries()].map(([n, c]) => ({ n, val: c })).sort((x, y) => y.val - x.val).slice(0, 6);
    const cancProd = new Map(); canc.forEach((c) => cancProd.set(c.producto, (cancProd.get(c.producto) || 0) + c.cantidad));
    const cancProdLista = [...cancProd.entries()].map(([n, val]) => ({ n, val })).sort((x, y) => y.val - x.val).slice(0, 6);
    const porCuentasHora = Array(24).fill(0); a.docs.forEach((f) => porCuentasHora[new Date(f.fecha).getHours()]++);
    const colsCuentas = []; for (let i = i0; i <= i1 && horas.length; i++) colsCuentas.push({ et: String(i).padStart(2, "0"), v: porCuentasHora[i], t: `${hora12(String(i).padStart(2, "0") + ":00")}: ${porCuentasHora[i]} cuentas` });
    const topUnid = [...a.productos.values()].sort((x, y) => y.cant - x.cant).slice(0, 10).map((x) => ({ n: x.n, val: x.cant, cant: x.cant }));
    const porMesa = new Map(); a.docs.forEach((f) => porMesa.set(f.mesa, (porMesa.get(f.mesa) || 0) + 1));
    const mesasLista = [...porMesa.entries()].map(([n, val]) => ({ n, val })).sort((x, y) => y.val - x.val).slice(0, 6);
    const tasaCanc = lineas + canc.length ? (canc.length / (lineas + canc.length)) * 100 : 0;
    cont.innerHTML = `
      <div class="dash-kpis">
        ${kpi("Cuentas cobradas", a.docs.length, vd.t, vd.c)}
        ${kpi("Productos servidos", unidades, vu.t, vu.c)}
        ${kpi("Productos por cuenta", a.docs.length ? (unidades / a.docs.length).toFixed(1).replace(".", ",") : "—", "", "")}
        ${kpi("Personas atendidas", a.comensales || "—", a.comensales ? `Consumo por persona: ${pesos(a.ventas / a.comensales)}` : "Registra los comensales al abrir la mesa", "")}
        ${kpi("Pedidos cancelados", canc.length, canc.length ? `${pesos(valCanc)} · ${tasaCanc.toFixed(1).replace(".", ",")} % de lo pedido` : "Ninguno en el período", "")}
      </div>
      <div class="dash-rejilla">
        <div class="dash-tarjeta"><h2>Cuentas por hora</h2><p class="sub">Cuántas cuentas se cobran en cada hora.</p>${colsCuentas.length ? barrasSimples(colsCuentas, String) : '<p class="dash-vacio">Sin datos.</p>'}</div>
        <div class="dash-tarjeta"><h2>Cuentas por día de la semana</h2><p class="sub">Qué días hay más movimiento.</p>${barrasSimples(orden.map((d) => ({ et: DIAS_SEMANA[d].slice(0, 3), v: cuentasSemana[d], t: `${DIAS_SEMANA[d]}: ${cuentasSemana[d]} cuentas` })), String)}</div>
        <div class="dash-tarjeta"><h2>Productos más pedidos</h2><p class="sub">Por unidades.</p>${listaRank(topUnid, (x) => `${x.cant} u.`, () => "")}</div>
        <div class="dash-tarjeta"><h2>Mesas más usadas</h2><p class="sub">Por número de cuentas cobradas.</p>${listaRank(mesasLista, (x) => `${x.val} cuentas`, () => "")}</div>
        <div class="dash-tarjeta"><h2>Motivos de cancelación</h2><p class="sub">Por qué se cancelan pedidos.</p>${listaRank(motivosLista, (x) => `${x.val}`, () => "")}</div>
        <div class="dash-tarjeta"><h2>Productos más cancelados</h2><p class="sub">Unidades canceladas.</p>${listaRank(cancProdLista, (x) => `${x.val} u.`, () => "")}</div>
      </div>`;
  }
}
$("estPestanas").addEventListener("click", (e) => { const b = e.target.closest("button[data-t]"); if (!b) return; estPestana = b.dataset.t; pintarEstadisticas(); });
$("estPeriodos").addEventListener("click", (e) => { const b = e.target.closest("button[data-p]"); if (!b) return; estPeriodo = b.dataset.p; pintarEstadisticas(); });
$("estDescargar").addEventListener("click", () => {
  const { rg, a } = datosEstadisticas();
  const filas = [["Fecha", "Documento", "Mesa", "Comensales", "Medio de pago", "Cobrado por", "Total"]];
  a.docs.forEach((f) => filas.push([new Date(f.fecha).toLocaleString("es-CO"), numeroDocumento(f), f.mesa, f.comensales || "", f.medioPago || f.formaPago || "", f.usuario || "", Math.round(f.total)]));
  const csv = "﻿" + filas.map((r) => r.map((c) => `"${String(c).replace(/"/g, '""')}"`).join(";")).join("\r\n");
  const url = URL.createObjectURL(new Blob([csv], { type: "text/csv;charset=utf-8" })), x = document.createElement("a");
  x.href = url; x.download = `estadisticas-${estPestana}-${new Date().toISOString().slice(0, 10)}.csv`; document.body.appendChild(x); x.click(); x.remove(); URL.revokeObjectURL(url);
  mostrarAviso(`Se descargó el detalle de ${rg.nombre}`);
});
'''
rep('''/* ---------- 5. PANEL DE ÚLTIMOS MOVIMIENTOS ---------- */''', js+'''
/* ---------- 5. PANEL DE ÚLTIMOS MOVIMIENTOS ---------- */''')
open(p,"w",encoding="utf-8").write(s)
print("ok")
