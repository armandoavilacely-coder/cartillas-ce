
/* =====================================================================
   PANEL DE ADMINISTRACIÓN DE GASTROBAR POS SYSTEM (acciones «panel_*»)
   Clave propia (bcrypt en gastrobar_datos/panel.json, se crea desde /admin/?gastrobar=1),
   sesiones de 12 horas y bloqueo por intentos. Solo responde JSON; la interfaz es /gastrobarpossystem/panel
   ===================================================================== */
if (is_string($a) && strpos($a, 'panel_') === 0) {
    $dir = carpeta();
    $pf = $dir . '/panel.json';
    $P = is_file($pf) ? (json_decode((string)@file_get_contents($pf), true) ?: []) : [];
    $guardarP = function () use (&$P, $pf) { file_put_contents($pf, json_encode($P), LOCK_EX); };
    $ip = (string)($_SERVER['REMOTE_ADDR'] ?? '');
    if (empty($P['hash'])) salir(['ok' => false, 'error' => 'panel_sin_clave'], 403);

    if ($a === 'panel_entrar') {
        $ahora = time(); $P['intentos'][$ip] = array_values(array_filter($P['intentos'][$ip] ?? [], fn($t) => $t > $ahora - 900));
        if (count($P['intentos'][$ip]) >= 8) { $guardarP(); salir(['ok' => false, 'error' => 'bloqueado'], 429); }
        if (!password_verify((string)($in['clave'] ?? ''), $P['hash'])) { $P['intentos'][$ip][] = $ahora; $guardarP(); usleep(700000); salir(['ok' => false, 'error' => 'clave'], 403); }
        unset($P['intentos'][$ip]);
        $tok = bin2hex(random_bytes(32));
        $P['sesiones'] = array_values(array_filter($P['sesiones'] ?? [], fn($s) => ($s['exp'] ?? 0) > $ahora));
        $P['sesiones'][] = ['h' => hash('sha256', $tok), 'exp' => $ahora + 12 * 3600, 'ip' => $ip, 'desde' => gmdate('c')];
        $P['sesiones'] = array_slice($P['sesiones'], -20);
        $guardarP();
        salir(['ok' => true, 'token' => $tok, 'exp' => $ahora + 12 * 3600]);
    }
    $tok = (string)($in['token'] ?? '');
    $sesOk = false;
    if (preg_match('/^[a-f0-9]{64}$/', $tok)) foreach ($P['sesiones'] ?? [] as $s) if (($s['exp'] ?? 0) > time() && hash_equals((string)$s['h'], hash('sha256', $tok))) { $sesOk = true; break; }
    if (!$sesOk) { usleep(300000); salir(['ok' => false, 'error' => 'sesion'], 401); }
    if ($a === 'panel_salir') { $P['sesiones'] = array_values(array_filter($P['sesiones'] ?? [], fn($s) => !hash_equals((string)$s['h'], hash('sha256', $tok)))); $guardarP(); salir(['ok' => true]); }

    $PRECIOS = ['esencial' => 59900, 'pro' => 109900];
    $leerTodos = function () use ($dir) {
        $r = [];
        foreach (negocios($dir) as $f) { $j = leer($f); if ($j) $r[basename($f, '.json')] = $j; }
        return $r;
    };
    $usuariosDe = function ($reg) { $u = json_decode($reg['datos']['gastrobar-pos-usuarios'] ?? '[]', true); return is_array($u) ? $u : []; };
    $ventas = function ($reg, $dias) {
        $fs = json_decode($reg['datos']['gastrobar-pos-facturas'] ?? '[]', true); $desde = time() - $dias * 86400; $n = 0; $t = 0; $porDia = [];
        if (is_array($fs)) foreach ($fs as $f) {
            if (!is_array($f) || empty($f['fecha'])) continue; $ts = strtotime($f['fecha']); if ($ts === false || $ts < $desde) continue;
            if (!empty($f['anulada']) || !empty($f['anulado'])) continue;
            $v = (float)($f['total'] ?? 0); $n++; $t += $v; $d = date('Y-m-d', $ts); $porDia[$d] = ($porDia[$d] ?? 0) + $v;
        }
        ksort($porDia); return ['n' => $n, 'total' => round($t), 'por_dia' => $porDia];
    };
    $ficha = function ($nid, $reg) use ($usuariosDe, $ventas) {
        $c = $reg['cuenta'] ?? null; $rc = resumen_cuenta($reg); $us = $usuariosDe($reg);
        $cfg = json_decode($reg['datos']['gastrobar-pos-config'] ?? '{}', true);
        $nombre = is_array($c) && !empty($c['nombre']) ? $c['nombre'] : (is_array($cfg) ? (string)($cfg['emisor']['nombreComercial'] ?? '') : '');
        $v30 = $ventas($reg, 30); $prin = null; foreach ($us as $u) if (!empty($u['esPrincipal'])) { $prin = $u; break; }
        return ['id' => $nid, 'negocio' => $reg['negocio'] ?? '', 'nombre' => $nombre, 'contacto' => (string)($prin['nombre'] ?? ''), 'correo' => is_array($c) && !empty($c['correo']) ? $c['correo'] : (string)($prin['correo'] ?? ''),
                'telefono' => is_array($c) ? ($c['telefono'] ?? '') : '', 'plan' => $rc['plan'] ?? null,
                'estado' => $rc ? $rc['estado'] : 'anterior', 'vence' => $rc['vence'] ?? null, 'dias' => $rc['dias'] ?? null,
                'creado' => is_array($c) && !empty($c['creado']) ? gmdate('c', (int)$c['creado']) : null, 'ultima_sync' => $reg['fecha'] ?? null,
                'usuarios' => count(array_filter($us, fn($u) => !empty($u['activo']))), 'dispositivos' => count($reg['tokens'] ?? []),
                'ventas_30' => $v30['total'], 'ventas_30_n' => $v30['n'], 'pagado_total' => array_sum(array_map(fn($p) => (int)($p['monto'] ?? 0), is_array($c) ? ($c['pagos'] ?? []) : []))];
    };

    if ($a === 'panel_resumen' || $a === 'panel_negocios' || $a === 'panel_seguimiento' || $a === 'panel_pagos') {
        $todos = $leerTodos(); $fichas = [];
        foreach ($todos as $nid => $reg) $fichas[$nid] = $ficha($nid, $reg);
        uasort($fichas, fn($x, $y) => strcmp((string)$y['creado'], (string)$x['creado']));
        if ($a === 'panel_negocios') salir(['ok' => true, 'negocios' => array_values($fichas)]);

        $pagos = [];
        foreach ($todos as $nid => $reg) foreach (($reg['cuenta']['pagos'] ?? []) as $p) $pagos[] = $p + ['id' => $nid, 'negocio' => $reg['negocio'] ?? '', 'nombre' => $fichas[$nid]['nombre'], 'plan' => $fichas[$nid]['plan']];
        usort($pagos, fn($x, $y) => strcmp((string)$y['fecha'], (string)$x['fecha']));
        if ($a === 'panel_pagos') {
            $porMes = []; foreach ($pagos as $p) { $m = substr((string)$p['fecha'], 0, 7); $porMes[$m] = ($porMes[$m] ?? 0) + (int)($p['monto'] ?? 0); }
            krsort($porMes); salir(['ok' => true, 'pagos' => $pagos, 'por_mes' => $porMes]);
        }
        if ($a === 'panel_seguimiento') {
            $g = ['prueba_vence' => [], 'vencidos' => [], 'por_vencer' => [], 'nuevos' => []]; $ahora = time();
            foreach ($fichas as $f) {
                if ($f['estado'] === 'prueba' && $f['dias'] !== null && $f['dias'] <= 2) $g['prueba_vence'][] = $f;
                if ($f['estado'] === 'vencido' && $f['vence'] && strtotime($f['vence']) > $ahora - 60 * 86400) $g['vencidos'][] = $f;
                if ($f['estado'] === 'activo' && $f['dias'] !== null && $f['dias'] <= 5) $g['por_vencer'][] = $f;
                if ($f['creado'] && strtotime($f['creado']) > $ahora - 3 * 86400) $g['nuevos'][] = $f;
            }
            salir(['ok' => true] + $g);
        }
        // panel_resumen
        $cuenta = ['total' => 0, 'prueba' => 0, 'activo' => 0, 'vencido' => 0, 'anterior' => 0]; $porPlan = ['esencial' => 0, 'pro' => 0]; $mrr = 0; $reg30 = []; $vencen7 = [];
        for ($i = 29; $i >= 0; $i--) $reg30[date('Y-m-d', time() - $i * 86400)] = 0;
        foreach ($fichas as $f) {
            $cuenta['total']++; $cuenta[$f['estado']] = ($cuenta[$f['estado']] ?? 0) + 1;
            if ($f['plan'] && $f['estado'] === 'activo') $porPlan[$f['plan']] = ($porPlan[$f['plan']] ?? 0) + 1;
            if ($f['estado'] === 'activo') $mrr += $PRECIOS[$f['plan']] ?? 0;
            if ($f['creado']) { $d = date('Y-m-d', strtotime($f['creado'])); if (isset($reg30[$d])) $reg30[$d]++; }
            if (in_array($f['estado'], ['prueba', 'activo'], true) && $f['dias'] !== null && $f['dias'] <= 7) $vencen7[] = $f;
        }
        usort($vencen7, fn($x, $y) => strcmp((string)$x['vence'], (string)$y['vence']));
        $mes = date('Y-m'); $mesAnt = date('Y-m', strtotime('first day of last month'));
        $ing = fn($m) => array_sum(array_map(fn($p) => (int)($p['monto'] ?? 0), array_filter($pagos, fn($p) => substr((string)$p['fecha'], 0, 7) === $m)));
        $conCuenta = $cuenta['prueba'] + $cuenta['activo'] + $cuenta['vencido'];
        salir(['ok' => true, 'cuentas' => $cuenta, 'por_plan' => $porPlan, 'mrr' => $mrr, 'ingresos_mes' => $ing($mes), 'ingresos_mes_anterior' => $ing($mesAnt),
               'registros_30' => $reg30, 'vencen_7' => array_slice($vencen7, 0, 20), 'conversion' => $conCuenta ? round(100 * $cuenta['activo'] / $conCuenta) : 0,
               'ultimos_pagos' => array_slice($pagos, 0, 8), 'precios' => $PRECIOS]);
    }

    /* ---------- Un negocio: ficha completa y acciones ---------- */
    $nid = (string)($in['nid'] ?? '');
    if (!preg_match('/^[a-f0-9]{32}$/', $nid) || !is_file($dir . '/' . $nid . '.json')) salir(['ok' => false, 'error' => 'negocio'], 404);
    $f = $dir . '/' . $nid . '.json';
    $fp = @fopen($dir . '/' . $nid . '.lock', 'c'); if ($fp) flock($fp, LOCK_EX);
    $reg = leer($f); if (!$reg) salir(['ok' => false, 'error' => 'negocio'], 404);

    if ($a === 'panel_negocio') {
        $us = array_map(fn($u) => ['id' => (int)($u['id'] ?? 0), 'nombre' => $u['nombre'] ?? '', 'usuario' => $u['usuario'] ?? '', 'correo' => $u['correo'] ?? '',
              'activo' => !empty($u['activo']), 'principal' => !empty($u['esPrincipal']), 'debe_cambiar' => !empty($u['debeCambiar']),
              'bloqueado' => !empty($u['bloqueadoHasta']) && ($u['bloqueadoHasta'] / 1000) > time(), 'permisos' => is_array($u['permisos'] ?? null) ? count($u['permisos']) : 0], $usuariosDe($reg));
        $n = fn($k) => count((array)json_decode($reg['datos'][$k] ?? '[]', true));
        salir(['ok' => true, 'ficha' => $ficha($nid, $reg), 'cuenta' => $reg['cuenta'] ?? null, 'aceptacion' => $reg['aceptacion'] ?? null,
               'usuarios' => $us, 'ventas' => $ventas($reg, 30), 'ventas_total' => $ventas($reg, 3650)['total'],
               'conteos' => ['productos' => $n('gastrobar-pos-productos'), 'mesas' => $n('gastrobar-pos-mesas'), 'clientes' => $n('gastrobar-pos-clientes'), 'documentos' => $n('gastrobar-pos-facturas')],
               'notas' => array_reverse($reg['notas_admin'] ?? []), 'bitacora' => array_reverse(array_slice($reg['bitacora_admin'] ?? [], -30)), 'version' => $reg['version'] ?? 0]);
    }
    if ($a === 'panel_copia') salir(['ok' => true, 'copia' => ['negocio' => $reg['negocio'] ?? '', 'fecha' => $reg['fecha'] ?? '', 'version' => $reg['version'] ?? 0, 'datos' => $reg['datos'] ?? []]]);

    if ($a === 'panel_accion') {
        $op = (string)($in['op'] ?? ''); $ahora = time(); $msg = ''; $extra = []; $sube = false;
        $c = is_array($reg['cuenta'] ?? null) ? $reg['cuenta'] : null;
        if (in_array($op, ['pagar', 'prueba', 'plan', 'suspender'], true) && !$c) salir(['ok' => false, 'error' => 'anterior', 'msg' => 'Este negocio es anterior al registro: no tiene plan ni vencimiento.'], 400);
        if ($op === 'pagar') {
            $dias = max(1, min(400, (int)($in['dias'] ?? 30))); $monto = max(0, min(100000000, (int)($in['monto'] ?? 0)));
            $base = max($ahora, (int)($c['pagado_hasta'] ?? 0), (int)($c['prueba_hasta'] ?? 0)); $c['pagado_hasta'] = $base + $dias * 86400;
            $c['pagos'][] = ['fecha' => gmdate('c'), 'dias' => $dias, 'monto' => $monto, 'medio' => mb_substr(trim((string)($in['medio'] ?? '')), 0, 40), 'nota' => mb_substr(trim((string)($in['nota'] ?? '')), 0, 160), 'hasta' => gmdate('c', $c['pagado_hasta'])];
            $msg = 'Pago registrado: acceso hasta el ' . date('d/m/Y', $c['pagado_hasta']) . '.';
        } elseif ($op === 'prueba') {
            $c['prueba_hasta'] = max($ahora, (int)($c['prueba_hasta'] ?? 0)) + 5 * 86400; $msg = 'Prueba extendida hasta el ' . date('d/m/Y', $c['prueba_hasta']) . '.';
        } elseif ($op === 'plan') {
            $pl = (string)($in['plan'] ?? ''); if (!isset(PLANES[$pl])) salir(['ok' => false, 'error' => 'plan'], 400);
            $c['plan'] = $pl; $msg = 'Plan cambiado a ' . ($pl === 'pro' ? 'Pro' : 'Esencial') . '.';
        } elseif ($op === 'suspender') {
            $c['pagado_hasta'] = 0; $c['prueba_hasta'] = $ahora - 1; $msg = 'Acceso suspendido. Los datos se conservan.';
        } elseif ($op === 'sesiones') {
            $reg['tokens'] = []; $msg = 'Se cerraron las sesiones de todos los dispositivos.';
        } elseif ($op === 'nota') {
            $tx = mb_substr(trim((string)($in['texto'] ?? '')), 0, 600); if ($tx === '') salir(['ok' => false, 'error' => 'nota'], 400);
            $reg['notas_admin'][] = ['fecha' => gmdate('c'), 'texto' => $tx]; $reg['notas_admin'] = array_slice($reg['notas_admin'], -200); $msg = 'Nota guardada.';
        } elseif ($op === 'clave' || $op === 'desbloquear') {
            $uid = (int)($in['usuario'] ?? 0); $us = json_decode($reg['datos']['gastrobar-pos-usuarios'] ?? '[]', true); $pos = null;
            if (is_array($us)) foreach ($us as $k => $x) if ((int)($x['id'] ?? -1) === $uid) { $pos = $k; break; }
            if ($pos === null) salir(['ok' => false, 'error' => 'usuario'], 404);
            $us[$pos]['bloqueadoHasta'] = 0; $us[$pos]['intentosFallidos'] = 0; $reg['bloqueo'] = [];
            if ($op === 'clave') {
                $gr = ['ABCDEFGHJKLMNPQRSTUVWXYZ', 'abcdefghijkmnpqrstuvwxyz', '23456789', '#$%&*+?!@']; $all = implode('', $gr);
                do { $s = ''; foreach ($gr as $x) $s .= $x[random_int(0, strlen($x) - 1)]; for ($i = 0; $i < 10; $i++) $s .= $all[random_int(0, strlen($all) - 1)]; $s = str_shuffle($s); } while (preg_match('/(.)\1\1/', $s));
                $sal = bin2hex(random_bytes(16)); $it = max(1000, min(2000000, (int)($us[$pos]['iteraciones'] ?? 600000)));
                $norm = class_exists('Normalizer') ? (Normalizer::normalize($s, Normalizer::FORM_KC) ?: $s) : $s;
                $us[$pos]['sal'] = $sal; $us[$pos]['iteraciones'] = $it; $us[$pos]['hash'] = hash_pbkdf2('sha256', $norm, hex2bin($sal), $it, 64, false); $us[$pos]['debeCambiar'] = true;
                $extra['temporal'] = $s; $msg = 'Contraseña temporal creada para «' . ($us[$pos]['usuario'] ?? '') . '». Al entrar, el sistema le pide cambiarla.';
            } else $msg = 'Usuario «' . ($us[$pos]['usuario'] ?? '') . '» desbloqueado.';
            $reg['datos']['gastrobar-pos-usuarios'] = json_encode($us, JSON_UNESCAPED_UNICODE); $sube = true;
        } elseif ($op === 'eliminar') {
            if (trim((string)($in['confirmar'] ?? '')) !== (string)($reg['negocio'] ?? '')) salir(['ok' => false, 'error' => 'confirmar', 'msg' => 'Escribe exactamente el nombre del negocio: ' . ($reg['negocio'] ?? '')], 400);
            $pap = $dir . '/papelera'; if (!is_dir($pap)) @mkdir($pap, 0750, true);
            @file_put_contents($pap . '/.htaccess', "Require all denied\nDeny from all\n");
            $idx = indice($dir); foreach ($idx as $k => $v) if ($v === $nid) unset($idx[$k]); file_put_contents($dir . '/indice.json', json_encode($idx), LOCK_EX);
            $cm = json_decode((string)@file_get_contents($dir . '/correos.json'), true); if (is_array($cm)) { foreach ($cm as $k => $v) if ($v === $nid) unset($cm[$k]); file_put_contents($dir . '/correos.json', json_encode($cm), LOCK_EX); }
            @rename($f, $pap . '/' . $nid . '-' . date('Ymd-His') . '.json'); @unlink($dir . '/' . $nid . '.ver'); @file_put_contents($dir . '/' . $nid . '.borrado', gmdate('c'));
            @file_put_contents($pap . '/eliminados.log', json_encode(['fecha' => gmdate('c'), 'id' => $nid, 'negocio' => $reg['negocio'] ?? '', 'ip' => $ip, 'desde' => 'panel']) . "\n", FILE_APPEND | LOCK_EX);
            salir(['ok' => true, 'msg' => 'Negocio eliminado. Quedó una copia en la papelera del servidor.', 'eliminado' => true]);
        } else salir(['ok' => false, 'error' => 'accion'], 400);
        if ($c) $reg['cuenta'] = $c;
        if ($sube) { $reg['version'] = (int)($reg['version'] ?? 0) + 1; $reg['fecha'] = gmdate('c'); }
        $reg['bitacora_admin'][] = ['fecha' => gmdate('c'), 'op' => $op, 'ip' => $ip, 'desde' => 'panel']; $reg['bitacora_admin'] = array_slice($reg['bitacora_admin'], -100);
        guardar($f, $reg);
        salir(['ok' => true, 'msg' => $msg] + $extra);
    }
    salir(['ok' => false, 'error' => 'accion'], 400);
}
