/* =====================================================================
   CUENTA DEL CLIENTE EN LA MESA (pública, por código de 6 letras) y PAGO CON EL WOMPI DEL RESTAURANTE
   - El POS asigna a cada mesa con pedido un código (codigoCliente) que el mesero le da al cliente.
   - El cliente abre /guias/gastrobar-mesa, escribe el código y ve la carta y su cuenta (leídas de la última copia sincronizada).
   - Puede llamar al mesero y pagar con Wompi: el dinero va a la cuenta Wompi del restaurante (llaves en gastrobar_datos/mesas/wompi-<id>.json).
   - Wompi avisa por webhook (evento transaction.updated, firma con el secreto de eventos) o se verifica con su API al volver.
   ===================================================================== */
function mc_dir() { $d = carpeta() . '/mesas'; if (!is_dir($d)) @mkdir($d, 0750, true); return $d; }
function mc_json($f, $def = []) { $j = is_file($f) ? json_decode((string)@file_get_contents($f), true) : null; return is_array($j) ? $j : $def; }
function mc_guardar($f, $v) { file_put_contents($f, json_encode($v, JSON_UNESCAPED_UNICODE), LOCK_EX); }
function mc_codigo_ok($c) { return is_string($c) && preg_match('/^[A-HJ-NP-Z2-9]{6}$/', $c); }
function mc_limite($clave, $max, $seg) {
    $f = mc_dir() . '/limites.json'; $L = mc_json($f); $t = time();
    foreach ($L as $k => $v) { $L[$k] = array_values(array_filter((array)$v, fn($x) => $x > $t - 900)); if (!$L[$k]) unset($L[$k]); }
    $hits = array_values(array_filter($L[$clave] ?? [], fn($x) => $x > $t - $seg));
    if (count($hits) >= $max) { mc_guardar($f, $L); return false; }
    $L[$clave] = array_merge($L[$clave] ?? [], [$t]); mc_guardar($f, $L); return true;
}
function mc_indexar($id, $datos) {
    $f = mc_dir() . '/codigos.json'; $C = mc_json($f);
    foreach ($C as $k => $v) if (($v['n'] ?? '') === $id) unset($C[$k]);
    $ms = json_decode($datos['gastrobar-pos-mesas'] ?? '[]', true);
    if (is_array($ms)) foreach ($ms as $m) { $c = $m['codigoCliente'] ?? ''; if (mc_codigo_ok($c) && !empty($m['pedidos']) && !isset($C[$c])) $C[$c] = ['n' => $id, 'm' => $m['id'] ?? null]; }
    mc_guardar($f, $C);
}
function mc_buscar($codigo) {
    if (!mc_codigo_ok($codigo)) return null;
    $x = mc_json(mc_dir() . '/codigos.json')[$codigo] ?? null; if (!$x) return null;
    $reg = leer(carpeta() . '/' . $x['n'] . '.json'); if (!$reg || vencido($reg)) return null;
    foreach ((array)json_decode($reg['datos']['gastrobar-pos-mesas'] ?? '[]', true) as $m)
        if (($m['id'] ?? null) === $x['m'] && ($m['codigoCliente'] ?? '') === $codigo && !empty($m['pedidos'])) return [$x['n'], $reg, $m];
    return null;
}
function mc_config($reg) { $c = json_decode($reg['datos']['gastrobar-pos-config'] ?? '{}', true); return is_array($c) ? $c : []; }
function mc_cuenta($reg, $m) {
    $tasas = ['INC8' => 8, 'IVA19' => 19, 'IVA5' => 5]; $items = []; $sub = 0; $base = 0;
    foreach ((array)$m['pedidos'] as $l) {
        $t = isset($l['valorCredito']) ? (float)$l['valorCredito'] : (float)($l['cantidad'] ?? 0) * (float)($l['precio'] ?? 0) - (float)($l['promo'] ?? 0);
        $items[] = ['producto' => (string)($l['producto'] ?? ''), 'cantidad' => (float)($l['cantidad'] ?? 0), 'precio' => (float)($l['precio'] ?? 0), 'total' => round($t)];
        $sub += $t; $base += $t / (1 + ($tasas[$l['impuesto'] ?? ''] ?? 0) / 100);
    }
    $desc = min($sub, round($sub * (float)($m['descuentoPct'] ?? 0) / 100) + (float)($m['descuentoValor'] ?? 0));
    $total = max(0, round($sub - $desc)); $base = $sub > 0 ? $base * $total / $sub : 0;
    $pp = mc_config($reg)['propina'] ?? ['activa' => true, 'porcentaje' => 10];
    $pct = !empty($pp['activa']) ? max(0, min(10, (float)($pp['porcentaje'] ?? 10))) : 0;
    return ['items' => $items, 'subtotal' => round($sub), 'descuento' => round($desc), 'total' => $total, 'propinaPct' => $pct, 'propinaSugerida' => (int)round($base * $pct / 100), 'propinaMax' => (int)round($base * 0.10)];
}
function mc_carta($reg) {
    $cs = (array)json_decode($reg['datos']['gastrobar-pos-categorias'] ?? '[]', true); $ps = (array)json_decode($reg['datos']['gastrobar-pos-productos'] ?? '[]', true); $out = [];
    foreach ($cs as $c) { $l = [];
        foreach ($ps as $p) if (($p['categoriaId'] ?? null) === ($c['id'] ?? 0) && (float)($p['precio'] ?? 0) > 0)
            $l[] = ['nombre' => (string)($p['nombre'] ?? ''), 'precio' => (float)$p['precio'], 'agotado' => !empty($p['controlaStock']) && (float)($p['stock'] ?? 0) <= 0];
        usort($l, fn($a, $b) => strcmp($a['nombre'], $b['nombre']));
        if ($l) $out[] = ['categoria' => (string)($c['nombre'] ?? ''), 'productos' => $l];
    }
    return $out;
}
function mc_wompi($id) { return mc_json(mc_dir() . '/wompi-' . $id . '.json'); }
function mc_aviso($id, $av) { $f = mc_dir() . '/avisos-' . $id . '.json'; $A = mc_json($f); $av['t'] = microtime(true); $A[] = $av; mc_guardar($f, array_slice($A, -80)); }
function mc_aprobar($ref, $txid) {                       // marca un pago aprobado (una sola vez) y avisa al POS
    $f = mc_dir() . '/pagos.json'; $fp = fopen($f . '.lock', 'c'); flock($fp, LOCK_EX); $P = mc_json($f);
    if (!isset($P[$ref]) || ($P[$ref]['estado'] ?? '') === 'APROBADO') { flock($fp, LOCK_UN); return; }
    $P[$ref]['estado'] = 'APROBADO'; $P[$ref]['tx'] = (string)$txid; $P[$ref]['aprobado'] = gmdate('c'); mc_guardar($f, $P); flock($fp, LOCK_UN);
    $p = $P[$ref]; mc_aviso($p['n'], ['tipo' => 'pago', 'mesaId' => $p['m'], 'mesa' => $p['mesa'] ?? '', 'monto' => $p['monto'], 'propina' => $p['propina'], 'ref' => $ref, 'codigo' => $p['codigo']]);
}
function mc_verificar_tx($txid) {                         // consulta la transacción en el API público de Wompi
    if (!preg_match('/^[0-9A-Za-z_-]{6,80}$/', (string)$txid)) return;
    foreach (['https://production.wompi.co', 'https://sandbox.wompi.co'] as $host) {
        $ctx = stream_context_create(['http' => ['timeout' => 8, 'ignore_errors' => true]]);
        $r = json_decode((string)@file_get_contents($host . '/v1/transactions/' . rawurlencode($txid), false, $ctx), true);
        $t = $r['data'] ?? null; if (!is_array($t)) continue;
        $P = mc_json(mc_dir() . '/pagos.json'); $p = $P[$t['reference'] ?? ''] ?? null; if (!$p) return;
        $pub = mc_wompi($p['n'])['pub'] ?? ''; if ((strpos($pub, 'pub_test_') === 0) !== ($host === 'https://sandbox.wompi.co')) continue;
        if (($t['status'] ?? '') === 'APPROVED' && (int)($t['amount_in_cents'] ?? 0) === (int)$p['monto'] * 100 && ($t['currency'] ?? '') === 'COP') mc_aprobar($t['reference'], $t['id'] ?? $txid);
        return;
    }
}
function mc_pagos_codigo($codigo) { $s = 0; foreach (mc_json(mc_dir() . '/pagos.json') as $p) if (($p['codigo'] ?? '') === $codigo && ($p['estado'] ?? '') === 'APROBADO') $s += (int)$p['monto']; return $s; }

/* Webhook de Wompi (lo configura cada restaurante en su panel de Wompi con esta misma dirección) */
if ($a === '' && ($in['event'] ?? '') !== '' && isset($in['signature']['checksum'])) {
    $t = $in['data']['transaction'] ?? []; $P = mc_json(mc_dir() . '/pagos.json'); $p = $P[$t['reference'] ?? ''] ?? null;
    if (!$p) salir(['ok' => true]);
    $sec = mc_wompi($p['n'])['eventos'] ?? ''; if ($sec === '') salir(['ok' => true]);
    $cad = ''; foreach ((array)($in['signature']['properties'] ?? []) as $prop) { $v = $in['data']; foreach (explode('.', (string)$prop) as $k) $v = is_array($v) ? ($v[$k] ?? '') : ''; $cad .= is_scalar($v) ? (string)$v : ''; }
    $ok = hash_equals(strtolower((string)$in['signature']['checksum']), hash('sha256', $cad . ($in['timestamp'] ?? '') . $sec));
    if ($ok && ($t['status'] ?? '') === 'APPROVED' && (int)($t['amount_in_cents'] ?? 0) === (int)$p['monto'] * 100) mc_aprobar($t['reference'], $t['id'] ?? '');
    salir(['ok' => true]);
}

if (in_array($a, ['mesa_cliente', 'mesa_llamar', 'mesa_pagar'], true)) {
    $ip = (string)($_SERVER['REMOTE_ADDR'] ?? '');
    if (!mc_limite('ip:' . $ip, 90, 600)) salir(['ok' => false, 'error' => 'espera'], 429);
    $codigo = strtoupper(preg_replace('/[^A-Za-z0-9]/', '', (string)($in['codigo'] ?? '')));
    $hit = mc_buscar($codigo);
    if (!$hit) { if (!mc_limite('mal:' . $ip, 15, 600)) salir(['ok' => false, 'error' => 'espera'], 429); usleep(300000); salir(['ok' => false, 'error' => 'codigo'], 404); }
    [$nid, $reg, $m] = $hit; $W = mc_wompi($nid); $pagoOk = !empty($W['activo']) && !empty($W['pub']) && !empty($W['integ']);
    if ($a === 'mesa_cliente') {
        if (!empty($in['tx'])) mc_verificar_tx($in['tx']);
        $em = mc_config($reg)['emisor'] ?? [];
        salir(['ok' => true, 'negocio' => (string)($em['nombreComercial'] ?? '') ?: (string)($em['razonSocial'] ?? '') ?: 'Tu restaurante', 'mesa' => (string)($m['nombre'] ?? 'Mesa'),
               'cuenta' => mc_cuenta($reg, $m), 'carta' => mc_carta($reg), 'pagado' => mc_pagos_codigo($codigo), 'pagoEnLinea' => $pagoOk, 'actualizado' => $reg['fecha'] ?? '']);
    }
    if ($a === 'mesa_llamar') {
        if (!mc_limite('llamar:' . $codigo, 1, 45)) salir(['ok' => false, 'error' => 'ya_llamaste'], 429);
        mc_aviso($nid, ['tipo' => 'llamar', 'mesaId' => $m['id'], 'mesa' => (string)($m['nombre'] ?? ''), 'codigo' => $codigo]);
        salir(['ok' => true]);
    }
    // mesa_pagar: el valor lo calcula el servidor; el cliente solo elige la propina (de 0 al 10 % del servicio, Ley 1935 de 2018)
    if (!$pagoOk) salir(['ok' => false, 'error' => 'sin_pago'], 409);
    if (!mc_limite('pagar:' . $codigo, 6, 600)) salir(['ok' => false, 'error' => 'espera'], 429);
    $cu = mc_cuenta($reg, $m); $pend = max(0, $cu['total'] - mc_pagos_codigo($codigo));
    if ($pend < 1500) salir(['ok' => false, 'error' => 'nada_por_pagar'], 409);
    $prop = max(0, min($cu['propinaMax'], (int)($in['propina'] ?? 0)));
    $monto = (int)($pend + $prop); $ref = 'GB' . strtoupper(bin2hex(random_bytes(6)));
    $f = mc_dir() . '/pagos.json'; $fp = fopen($f . '.lock', 'c'); flock($fp, LOCK_EX); $P = mc_json($f);
    foreach ($P as $k => $v) if (($v['estado'] ?? '') !== 'APROBADO' && strtotime($v['creado'] ?? 'now') < time() - 86400 * 3) unset($P[$k]);
    $P[$ref] = ['n' => $nid, 'm' => $m['id'], 'mesa' => (string)($m['nombre'] ?? ''), 'codigo' => $codigo, 'monto' => $monto, 'propina' => $prop, 'cuenta' => $pend, 'estado' => 'PENDIENTE', 'creado' => gmdate('c')];
    mc_guardar($f, $P); flock($fp, LOCK_UN);
    $cent = $monto * 100; $firma = hash('sha256', $ref . $cent . 'COP' . $W['integ']);
    $vuelta = 'https://' . ($_SERVER['HTTP_HOST'] ?? 'www.concursosdelestado.com') . '/guias/gastrobar-mesa?c=' . $codigo;
    salir(['ok' => true, 'url' => 'https://checkout.wompi.co/p/?' . http_build_query(['public-key' => $W['pub'], 'currency' => 'COP', 'amount-in-cents' => $cent, 'reference' => $ref, 'signature:integrity' => $firma, 'redirect-url' => $vuelta])]);
}
