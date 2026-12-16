<?php
/* Gastrobar POS: sincronizacion entre dispositivos de un mismo negocio.
   Guarda una copia completa de los datos por negocio, fuera de la carpeta publica cuando es posible.
   Seguridad: cada negocio tiene un id y una clave aleatoria (la clave solo se guarda como hash). */
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');
header('X-Robots-Tag: noindex');

const MAX_BYTES = 12000000;      // tamano maximo de una copia (12 MB)
const MAX_NEGOCIOS = 300;        // tope de negocios en este servidor
const DIAS_PRUEBA = 5;           // prueba gratis de los negocios que se registran
const PLANES = ['esencial' => ['usuarios' => 5, 'dispositivos' => 3], 'pro' => ['usuarios' => 0, 'dispositivos' => 0]];   // 0 = sin límite
function salir($d, $c = 200) { http_response_code($c); echo json_encode($d); exit; }
if ($_SERVER['REQUEST_METHOD'] !== 'POST') salir(['ok' => false, 'error' => 'metodo'], 405);

/* Carpeta de datos: junto a la carpeta publica (no accesible por web); si no se puede, una interna protegida */
function carpeta() {
    static $c = null; if ($c) return $c;
    $dr = rtrim($_SERVER['DOCUMENT_ROOT'] ?? '', '/');
    $cand = [];
    if (getenv('GASTROBAR_DATOS')) $cand[] = rtrim(getenv('GASTROBAR_DATOS'), '/');
    if ($dr !== '') $cand[] = dirname($dr) . '/gastrobar_datos';
    $cand[] = __DIR__ . '/datos';
    foreach ($cand as $d) {
        if (!is_dir($d)) @mkdir($d, 0750, true);
        if (is_dir($d) && is_writable($d)) {
            if (strpos(realpath($d), realpath(__DIR__ . '/..')) === 0) {      // dentro del sitio: se protege
                @file_put_contents($d . '/.htaccess', "Require all denied\nDeny from all\n");
                @file_put_contents($d . '/index.html', '');
            }
            return $c = $d;
        }
    }
    salir(['ok' => false, 'error' => 'sin_carpeta'], 500);
}

$len = (int)($_SERVER['CONTENT_LENGTH'] ?? 0);
if ($len > MAX_BYTES + 4096) salir(['ok' => false, 'error' => 'grande'], 413);
$in = json_decode(file_get_contents('php://input', false, null, 0, MAX_BYTES + 4096), true);
if (!is_array($in)) salir(['ok' => false, 'error' => 'json'], 400);
$a = $in['a'] ?? '';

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

    if ($a === 'panel_clave') {                           // cambiar la clave del panel: pide la actual; cierra las demás sesiones
        $act = (string)($in['actual'] ?? ''); $nue = (string)($in['nueva'] ?? '');
        if (!password_verify($act, $P['hash'])) { usleep(600000); salir(['ok' => false, 'error' => 'clave_actual'], 403); }
        if (strlen($nue) < 12 || strlen($nue) > 200) salir(['ok' => false, 'error' => 'clave_corta'], 400);
        $P['hash'] = password_hash($nue, PASSWORD_BCRYPT); $P['cambiada'] = gmdate('c');
        $P['sesiones'] = array_values(array_filter($P['sesiones'] ?? [], fn($s) => hash_equals((string)$s['h'], hash('sha256', $tok))));
        $guardarP(); salir(['ok' => true]);
    }
    $PRECIOS = ['esencial' => 59900, 'pro' => 109900];
    $leerTodos = function () use ($dir) {
        $r = [];
        foreach (negocios($dir) as $f) { $j = leer($f); if ($j) $r[basename($f, '.json')] = $j; }
        return $r;
    };
    $usuariosDe = function ($reg) { $u = json_decode($reg['datos']['gastrobar-pos-usuarios'] ?? '[]', true); return is_array($u) ? $u : []; };
    $ficha = function ($nid, $reg) use ($usuariosDe) {
        $c = $reg['cuenta'] ?? null; $rc = resumen_cuenta($reg); $us = $usuariosDe($reg);
        $cfg = json_decode($reg['datos']['gastrobar-pos-config'] ?? '{}', true);
        $nombre = is_array($c) && !empty($c['nombre']) ? $c['nombre'] : (is_array($cfg) ? (string)($cfg['emisor']['nombreComercial'] ?? '') : '');
        $prin = null; foreach ($us as $u) if (!empty($u['esPrincipal'])) { $prin = $u; break; }
        return ['id' => $nid, 'negocio' => $reg['negocio'] ?? '', 'nombre' => $nombre, 'contacto' => (string)($prin['nombre'] ?? ''), 'correo' => is_array($c) && !empty($c['correo']) ? $c['correo'] : (string)($prin['correo'] ?? ''),
                'telefono' => is_array($c) ? ($c['telefono'] ?? '') : '', 'plan' => $rc['plan'] ?? null,
                'estado' => $rc ? $rc['estado'] : 'anterior', 'vence' => $rc['vence'] ?? null, 'dias' => $rc['dias'] ?? null,
                'creado' => is_array($c) && !empty($c['creado']) ? gmdate('c', (int)$c['creado']) : null, 'ultima_sync' => $reg['fecha'] ?? null,
                'usuarios' => count(array_filter($us, fn($u) => !empty($u['activo']))), 'dispositivos' => count($reg['tokens'] ?? []),
                'tipo_documento' => is_array($c) ? ($c['tipo_documento'] ?? '') : '', 'documento' => is_array($c) ? ($c['documento'] ?? '') : '', 'correo_verificado' => is_array($c) ? ($c['correo_verificado'] ?? '') : '', 'pagado_total' => array_sum(array_map(fn($p) => (int)($p['monto'] ?? 0), is_array($c) ? ($c['pagos'] ?? []) : []))];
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
               'usuarios' => $us,
               'conteos' => ['productos' => $n('gastrobar-pos-productos'), 'mesas' => $n('gastrobar-pos-mesas')],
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

/* =====================================================================
   REGISTRO: verificación del correo con código (acciones reg_codigo y reg_validar)
   El código de 6 dígitos vence en 15 minutos y permite 5 intentos. Al validarlo se entrega
   una «ficha» de un solo uso (30 minutos) que «crear» exige junto con el mismo correo.
   ===================================================================== */
if ($a === 'reg_codigo' || $a === 'reg_validar') {
    $dir = carpeta(); $vf = $dir . '/verificaciones.json';
    $lk = @fopen($dir . '/verificaciones.lock', 'c'); if ($lk) flock($lk, LOCK_EX);
    $V = is_file($vf) ? (json_decode((string)@file_get_contents($vf), true) ?: []) : [];
    $ahora = time(); $ip = (string)($_SERVER['REMOTE_ADDR'] ?? '');
    foreach ($V['c'] ?? [] as $k => $x) if (($x['exp'] ?? 0) < $ahora - 3600) unset($V['c'][$k]);           // limpieza
    foreach ($V['ip'] ?? [] as $k => $l) { $V['ip'][$k] = array_values(array_filter($l, fn($t) => $t > $ahora - 3600)); if (!$V['ip'][$k]) unset($V['ip'][$k]); }
    $guardarV = function () use (&$V, $vf) { file_put_contents($vf, json_encode($V), LOCK_EX); };
    $correo = strtolower(trim((string)($in['correo'] ?? '')));
    if (!filter_var($correo, FILTER_VALIDATE_EMAIL) || strlen($correo) > 80) salir(['ok' => false, 'error' => 'correo'], 400);
    $kc = hash('sha256', $correo);

    if ($a === 'reg_codigo') {
        if (count($V['ip'][$ip] ?? []) >= 6) { $guardarV(); salir(['ok' => false, 'error' => 'muchos'], 429); }
        $prev = $V['c'][$kc] ?? null;
        if ($prev && ($prev['enviado'] ?? 0) > $ahora - 60) salir(['ok' => false, 'error' => 'espera', 'segundos' => 60 - ($ahora - (int)$prev['enviado'])], 429);
        $cm = json_decode((string)@file_get_contents($dir . '/correos.json'), true);
        if (is_array($cm) && isset($cm[$correo])) salir(['ok' => false, 'error' => 'correo_usado'], 409);
        $codigo = str_pad((string)random_int(0, 999999), 6, '0', STR_PAD_LEFT);
        $nombre = mb_substr(trim(preg_replace('/\s+/u', ' ', (string)($in['nombre'] ?? ''))), 0, 60);
        $V['c'][$kc] = ['h' => hash('sha256', $codigo . '|' . $correo), 'exp' => $ahora + 900, 'intentos' => 0, 'enviado' => $ahora];
        $V['ip'][$ip][] = $ahora; $guardarV();
        $html = '<div style="font-family:Arial,sans-serif;max-width:520px;margin:0 auto;color:#0F1B2D">'
              . '<h2 style="color:#0B2545">Verifica tu correo</h2>'
              . '<p>Hola' . ($nombre !== '' ? ', estás creando la cuenta de <b>' . htmlspecialchars($nombre, ENT_QUOTES, 'UTF-8') . '</b> en Gastrobar POS System' : '') . '.</p>'
              . '<p>Tu código de verificación es:</p>'
              . '<p style="font-size:32px;font-weight:bold;letter-spacing:6px;background:#E6EFFD;color:#1859C4;padding:14px 18px;border-radius:10px;text-align:center">' . $codigo . '</p>'
              . '<p>Escríbelo en la pantalla de registro. Vence en 15 minutos.</p>'
              . '<p style="color:#566175;font-size:13px">Si no fuiste tú, ignora este correo: sin el código no se crea ninguna cuenta.</p>'
              . '<p style="color:#566175;font-size:13px">Gastrobar POS System · AVILA SYSTEM S.A.S.</p></div>';
        $txt = "Tu código de verificación de Gastrobar POS System es: $codigo\nVence en 15 minutos. Si no fuiste tú, ignora este correo.";
        $enviado = enviar_correo_gb($correo, 'Tu código de verificación: ' . $codigo, $html, $txt);
        if (!$enviado) { unset($V['c'][$kc]); $guardarV(); salir(['ok' => false, 'error' => 'envio'], 502); }
        salir(['ok' => true, 'vence' => 900]);
    }
    // reg_validar
    $x = $V['c'][$kc] ?? null;
    if (!$x || ($x['exp'] ?? 0) < $ahora) salir(['ok' => false, 'error' => 'codigo_vencido'], 400);
    if (($x['intentos'] ?? 0) >= 5) salir(['ok' => false, 'error' => 'codigo_intentos'], 429);
    $codigo = preg_replace('/\D/', '', (string)($in['codigo'] ?? ''));
    if (!hash_equals((string)$x['h'], hash('sha256', $codigo . '|' . $correo))) { $V['c'][$kc]['intentos'] = ($x['intentos'] ?? 0) + 1; $guardarV(); usleep(400000); salir(['ok' => false, 'error' => 'codigo', 'quedan' => 5 - $V['c'][$kc]['intentos']], 400); }
    $ficha = bin2hex(random_bytes(24));
    $V['c'][$kc] = ['ficha' => hash('sha256', $ficha), 'exp' => $ahora + 1800, 'verificado' => gmdate('c'), 'intentos' => 0];
    $guardarV();
    salir(['ok' => true, 'ficha' => $ficha]);
}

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

$id = $in['id'] ?? ''; $clave = $in['clave'] ?? '';
if (in_array($a, ['entrar', 'entrar_google', 'google_config', 'hay_negocio'], true)) $id = str_repeat('0', 32);                       // el ingreso usa nombre de negocio, no id
if (in_array($a, ['entrar', 'entrar_google', 'google_config', 'hay_negocio'], true)) $clave = str_repeat('0', 64);
if (!is_string($id) || !preg_match('/^[a-f0-9]{32}$/', $id) || !is_string($clave) || !preg_match('/^[a-f0-9]{64}$/', $clave)) salir(['ok' => false, 'error' => 'credenciales'], 400);
$dir = carpeta();
$f = $dir . '/' . $id . '.json';
$hash = hash('sha256', 'gastrobar-sync' . $clave);
if (!in_array($a, ['entrar', 'entrar_google', 'google_config', 'hay_negocio', 'crear'], true) && is_file($dir . '/' . $id . '.borrado')) salir(['ok' => false, 'error' => 'borrado'], 410);   // el administrador borró este negocio

function leer($f) { if (!is_file($f)) return null; $j = json_decode(@file_get_contents($f), true); return is_array($j) ? $j : null; }
function validar($datos) {
    if (!is_array($datos) || !$datos || count($datos) > 200) return false;
    foreach ($datos as $k => $v) if (!is_string($k) || strpos($k, 'gastrobar-pos-') !== 0 || !is_string($v)) return false;
    return isset($datos['gastrobar-pos-usuarios']);
}
function guardar($f, $reg) {
    $t = $f . '.tmp' . getmypid();
    if (file_put_contents($t, json_encode($reg, JSON_UNESCAPED_UNICODE), LOCK_EX) === false) salir(['ok' => false, 'error' => 'escritura'], 500);
    rename($t, $f);
    if (isset($reg['hash'])) @file_put_contents(dirname($f) . '/' . basename($f, '.json') . '.ver', json_encode(['version' => $reg['version'], 'fecha' => $reg['fecha'], 'hash' => $reg['hash'], 'tokens' => $reg['tokens'] ?? [], 'vence' => vence($reg)]), LOCK_EX);   // versión liviana: se consulta sin leer todos los datos
}

/* ---------- Cuenta del negocio: plan, prueba y pago ---------- */
function vence($reg) {                                    // 0 = sin vencimiento (negocios anteriores al registro)
    $c = $reg['cuenta'] ?? null; if (!is_array($c)) return 0;
    return max((int)($c['prueba_hasta'] ?? 0), (int)($c['pagado_hasta'] ?? 0));
}
function vencido($reg) { $v = vence($reg); return $v > 0 && time() > $v; }
function resumen_cuenta($reg) {
    $c = $reg['cuenta'] ?? null; if (!is_array($c)) return null;
    $v = vence($reg); $pagado = (int)($c['pagado_hasta'] ?? 0) >= time();
    return ['plan' => $c['plan'] ?? 'esencial', 'nombre' => $c['nombre'] ?? '', 'estado' => vencido($reg) ? 'vencido' : ($pagado ? 'activo' : 'prueba'),
            'vence' => $v ? gmdate('c', $v) : null, 'dias' => $v ? max(0, (int)ceil(($v - time()) / 86400)) : null,
            'usuarios' => PLANES[$c['plan'] ?? 'esencial']['usuarios'] ?? 0, 'dispositivos' => PLANES[$c['plan'] ?? 'esencial']['dispositivos'] ?? 0];
}
function tope_dispositivos($reg) { $c = $reg['cuenta'] ?? null; return is_array($c) ? (PLANES[$c['plan'] ?? 'esencial']['dispositivos'] ?? 0) : 0; }
function usuarios_activos($datos) { $u = json_decode($datos['gastrobar-pos-usuarios'] ?? '[]', true); return is_array($u) ? count(array_filter($u, fn($x) => is_array($x) && !empty($x['activo']))) : 0; }
function supera_usuarios($reg, $datos) { $c = $reg['cuenta'] ?? null; $max = is_array($c) ? (PLANES[$c['plan'] ?? 'esencial']['usuarios'] ?? 0) : 0; return $max > 0 && usuarios_activos($datos) > $max; }
function nuevo_token(&$reg) {                             // un token por dispositivo; el plan Esencial guarda solo los últimos N (el más antiguo sale)
    $token = bin2hex(random_bytes(32)); $n = tope_dispositivos($reg) ?: 30;
    $reg['tokens'] = array_slice(array_merge($reg['tokens'] ?? [], [hash('sha256', 'gastrobar-sync' . $token)]), -$n);
    return $token;
}

/* Envío de correo del registro: usa el mismo buzón SMTP del sitio (envios@), con el nombre Gastrobar POS System */
function enviar_correo_gb($to, $asunto, $html, $txt) {
    $log = getenv('GASTROBAR_MAIL_LOG');
    if ($log) { @file_put_contents($log, json_encode(['to' => $to, 'asunto' => $asunto, 'txt' => $txt], JSON_UNESCAPED_UNICODE) . "\n", FILE_APPEND | LOCK_EX); return true; }
    $dr = rtrim($_SERVER['DOCUMENT_ROOT'] ?? '', '/');
    $lib = ($dr !== '' ? $dr : dirname(__DIR__, 2)) . '/_correo.php'; if (!is_file($lib)) return false;
    require_once $lib; if (!function_exists('ce_enviar')) return false;
    $ce = getenv('CE_DATA_DIR') ?: (($dr !== '' ? dirname($dr) : dirname(__DIR__, 3)) . '/ce_data');
    if (!is_file($ce . '/smtp.json') && is_file($dr . '/ce_data/smtp.json')) $ce = $dr . '/ce_data';
    try { $r = ce_enviar($ce, $to, $asunto, $html, $txt, ['X-Nombre-Remitente' => 'Gastrobar POS System']); return !empty($r[0]); } catch (Throwable $e) { return false; }
}

/* Busca el negocio de un usuario sin correo: solo negocios donde existe ese usuario activo y donde la contraseña coincide.
   Límite por IP (20 intentos en 15 min) porque cada verificación es costosa. Si coincide en más de un negocio, se pide el nombre del negocio. */
function negocio_por_usuario($dir, $usr, $pw, $fallo) {
    $ipf = $dir . '/entrar_ip.json'; $lk = @fopen($dir . '/entrar_ip.lock', 'c'); if ($lk) flock($lk, LOCK_EX);
    $I = json_decode((string)@file_get_contents($ipf), true); if (!is_array($I)) $I = [];
    $ip = (string)($_SERVER['REMOTE_ADDR'] ?? ''); $ahora = time();
    foreach ($I as $k => $l) { $I[$k] = array_values(array_filter((array)$l, fn($t) => $t > $ahora - 900)); if (!$I[$k]) unset($I[$k]); }
    if (count($I[$ip] ?? []) >= 40) { file_put_contents($ipf, json_encode($I), LOCK_EX); salir(['ok' => false, 'error' => 'bloqueado'], 429); }
    $I[$ip][] = $ahora; file_put_contents($ipf, json_encode($I), LOCK_EX); if ($lk) { flock($lk, LOCK_UN); fclose($lk); }
    $hallados = []; $revisados = 0;
    foreach (negocios($dir) as $f) {
        $reg = leer($f); if (!$reg) continue;
        $us = json_decode($reg['datos']['gastrobar-pos-usuarios'] ?? '[]', true); if (!is_array($us)) continue;
        foreach ($us as $x) {
            if (!is_array($x) || empty($x['activo']) || (($x['usuario'] ?? '') !== $usr && strtolower(trim((string)($x['correo'] ?? ''))) !== $usr)) continue;
            if (++$revisados > 12) break 2;                       // tope de verificaciones por intento
            if (clave_ok($x, $pw)) $hallados[] = basename($f, '.json');
        }
    }
    $hallados = array_values(array_unique($hallados));
    if (count($hallados) > 1) {                              // la contraseña ya coincidió: se ofrecen los negocios para elegir
        $op = []; foreach ($hallados as $h) { $r = leer($dir . '/' . $h . '.json'); $c = $r['cuenta'] ?? []; $cfg = json_decode($r['datos']['gastrobar-pos-config'] ?? '{}', true);
            $nom = !empty($c['nombre']) ? $c['nombre'] : (is_array($cfg) ? (string)($cfg['emisor']['nombreComercial'] ?? '') : '');
            if (!empty($r['negocio'])) $op[] = ['negocio' => $r['negocio'], 'nombre' => $nom !== '' ? $nom : $r['negocio']]; }
        salir(['ok' => false, 'error' => 'negocio_requerido', 'opciones' => $op], 409);
    }
    return $hallados[0] ?? null;
}

function indice($dir) { $j = json_decode(@file_get_contents($dir . '/indice.json'), true); return is_array($j) ? $j : []; }
function registrar_correos($dir, $id, $datos) {            // correo -> negocio (el primero que lo registra se queda con él)
    $u = json_decode($datos['gastrobar-pos-usuarios'] ?? '[]', true); if (!is_array($u)) return;
    $lk = @fopen($dir . '/correos.lock', 'c'); if ($lk) flock($lk, LOCK_EX);
    $cm = json_decode(@file_get_contents($dir . '/correos.json'), true); if (!is_array($cm)) $cm = [];
    foreach ($u as $x) { $c = strtolower(trim((string)($x['correo'] ?? ''))); if ($c !== '' && strlen($c) <= 80 && !isset($cm[$c])) $cm[$c] = $id; }
    file_put_contents($dir . '/correos.json', json_encode($cm), LOCK_EX);
}
function correos_ajenos($dir, $id, $datos, $antes = null) {   // correos NUEVOS de estos usuarios que ya pertenecen a OTRO negocio (los que el negocio ya tenía no bloquean)
    $u = json_decode($datos['gastrobar-pos-usuarios'] ?? '[]', true); $cm = json_decode(@file_get_contents($dir . '/correos.json'), true); $r = [];
    $ya = []; $ua = is_array($antes) ? json_decode($antes['gastrobar-pos-usuarios'] ?? '[]', true) : []; if (is_array($ua)) foreach ($ua as $x) if (is_array($x)) $ya[strtolower(trim((string)($x['correo'] ?? '')))] = 1;
    if (is_array($u) && is_array($cm)) foreach ($u as $x) { $c = strtolower(trim((string)($x['correo'] ?? ''))); if ($c !== '' && empty($ya[$c]) && isset($cm[$c]) && $cm[$c] !== $id) $r[] = $c; }
    return $r;
}
function sal_hex_valida($h) { return is_string($h) && preg_match('/^[a-f0-9]{2,128}$/', $h) && strlen($h) % 2 === 0; }
function clave_ok($u, $clave) {                         // mismo cálculo que el POS: PBKDF2-SHA256 sobre la clave normalizada NFKC
    if (class_exists('Normalizer')) { $n = Normalizer::normalize($clave, Normalizer::FORM_KC); if ($n !== false) $clave = $n; }
    if (!isset($u['sal'], $u['hash'], $u['iteraciones']) || !sal_hex_valida($u['sal'])) return false;
    $it = (int)$u['iteraciones']; if ($it < 1000 || $it > 2000000) return false;
    return hash_equals((string)$u['hash'], hash_pbkdf2('sha256', $clave, hex2bin($u['sal']), $it, 64, false));
}
function google_id_srv($dir) {                          // mismo id de cliente que usa el ingreso con Google de Concursos del Estado (ce_data/google.json); si no está, el que guardó el POS
    $dr = rtrim($_SERVER['DOCUMENT_ROOT'] ?? '', '/'); $ce = getenv('CE_DATA_DIR') ?: ($dr !== '' ? dirname($dr) . '/ce_data' : '');
    $f = $ce !== '' ? $ce . '/google.json' : ''; $j = $f !== '' && is_file($f) ? json_decode((string)@file_get_contents($f), true) : null;
    $i = is_array($j) ? (string)($j['client_id'] ?? '') : '';
    if (preg_match('/^[0-9]+-[A-Za-z0-9_]+\.apps\.googleusercontent\.com$/', $i)) return $i;
    $c = config_srv($dir); return (string)($c['google_client_id'] ?? '');
}
function negocios($dir) { $r = []; foreach ((array)@scandir($dir) as $f) if (preg_match('/^[a-f0-9]{32}\.json$/', $f)) $r[] = $dir . '/' . $f; return $r; }   // solo los archivos de negocio (no correos.json ni config.json)
function config_srv($dir) { $c = json_decode(@file_get_contents($dir . '/config.json'), true); return is_array($c) ? $c : []; }
function recordar_google($dir, $datos) {                 // el id de cliente de Google (es público) se recuerda en el servidor para poder ofrecer el botón en dispositivos nuevos
    $g = json_decode($datos['gastrobar-pos-google'] ?? '{}', true); $cid = is_array($g) ? trim((string)($g['clientId'] ?? '')) : '';
    if ($cid === '' || strlen($cid) > 200 || !preg_match('/^[A-Za-z0-9._-]+$/', $cid)) return;
    $c = config_srv($dir); if (empty($c['google_client_id'])) { $c['google_client_id'] = $cid; file_put_contents($dir . '/config.json', json_encode($c), LOCK_EX); }
}
if ($a === 'hay_negocio') { $n = count(negocios($dir)); salir(['ok' => true, 'existe' => $n > 0, 'unico' => $n === 1]); }
if ($a === 'google_config') salir(['ok' => true, 'clientId' => google_id_srv($dir)]);
if ($a === 'entrar_google') {
    $fallo = function () { usleep(600000); salir(['ok' => false, 'error' => 'ingreso'], 403); };
    $cred = (string)($in['credencial'] ?? ''); $cid = google_id_srv($dir);
    if ($cred === '' || strlen($cred) > 4096 || $cid === '' || !function_exists('curl_init')) $fallo();
    $url = (getenv('GASTROBAR_TOKENINFO') ?: 'https://oauth2.googleapis.com/tokeninfo') . '?id_token=' . rawurlencode($cred);
    $ch = curl_init($url); curl_setopt_array($ch, [CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 10]); $resp = curl_exec($ch); $http = curl_getinfo($ch, CURLINFO_HTTP_CODE); curl_close($ch);
    $d = $http === 200 ? json_decode((string)$resp, true) : null;
    if (!is_array($d) || ($d['aud'] ?? '') !== $cid || (string)($d['email_verified'] ?? '') !== 'true' || (int)($d['exp'] ?? 0) < time()) $fallo();
    $correo = strtolower(trim((string)($d['email'] ?? '')));
    $cm = json_decode(@file_get_contents($dir . '/correos.json'), true); $nid = is_array($cm) ? ($cm[$correo] ?? null) : null;
    if (!$nid || !preg_match('/^[a-f0-9]{32}$/', $nid) || !is_file($dir . '/' . $nid . '.json')) $fallo();
    $fp = @fopen($dir . '/' . $nid . '.lock', 'c'); if ($fp) flock($fp, LOCK_EX);
    $reg = leer($dir . '/' . $nid . '.json'); if (!$reg) $fallo();
    $usuarios = json_decode($reg['datos']['gastrobar-pos-usuarios'] ?? '[]', true); $u = null;
    if (is_array($usuarios)) foreach ($usuarios as $x) if (is_array($x) && !empty($x['correo']) && strtolower($x['correo']) === $correo) { $u = $x; break; }
    if (!$u || empty($u['activo'])) $fallo();
    if (vencido($reg)) salir(['ok' => false, 'error' => 'vencido', 'cuenta' => resumen_cuenta($reg)], 402);
    $token = nuevo_token($reg);
    guardar($dir . '/' . $nid . '.json', $reg);
    salir(['ok' => true, 'id' => $nid, 'clave' => $token, 'version' => $reg['version'], 'cuenta' => resumen_cuenta($reg)]);
}
if ($a === 'entrar') {
    $slug = strtolower(trim((string)($in['negocio'] ?? ''))); $usr = strtolower(trim((string)($in['usuario'] ?? ''))); $pw = (string)($in['clave_usuario'] ?? '');
    $fallo = function () { usleep(600000); salir(['ok' => false, 'error' => 'ingreso'], 403); };
    if (($slug !== '' && !preg_match('/^[a-z0-9-]{3,30}$/', $slug)) || $usr === '' || strlen($usr) > 80 || $pw === '' || strlen($pw) > 200) $fallo();
    if ($slug !== '') { $idx = indice($dir); $nid = $idx[$slug] ?? null; }
    else {
        $cm = json_decode(@file_get_contents($dir . '/correos.json'), true); $nid = is_array($cm) ? ($cm[$usr] ?? null) : null;
        if (strpos($usr, '@') !== false) $nid = negocio_por_usuario($dir, $usr, $pw, $fallo);   // correo: el negocio donde ese correo y esa contraseña coinciden
        elseif (!$nid) {
            $todos = negocios($dir);
            if (count($todos) === 1) $nid = basename($todos[0], '.json');   // un solo negocio en el servidor: basta el usuario
            else $nid = negocio_por_usuario($dir, $usr, $pw, $fallo);      // varios: el negocio donde ese usuario y esa contraseña coinciden
        }
    }   // sin nombre de negocio: se busca por el correo
    if (!$nid || !preg_match('/^[a-f0-9]{32}$/', $nid) || !is_file($dir . '/' . $nid . '.json')) $fallo();
    $fp = @fopen($dir . '/' . $nid . '.lock', 'c'); if ($fp) flock($fp, LOCK_EX);
    $reg = leer($dir . '/' . $nid . '.json'); if (!$reg) $fallo();
    $ahora = time(); $reg['bloqueo'] = array_values(array_filter($reg['bloqueo'] ?? [], fn($t) => $t > $ahora - 900));
    if (count($reg['bloqueo']) >= 8) { salir(['ok' => false, 'error' => 'bloqueado'], 429); }       // 8 intentos fallidos en 15 minutos
    $usuarios = json_decode($reg['datos']['gastrobar-pos-usuarios'] ?? '[]', true); $u = null;
    if (is_array($usuarios)) foreach ($usuarios as $x) if (is_array($x) && (($x['usuario'] ?? '') === $usr || (!empty($x['correo']) && strtolower(trim($x['correo'])) === $usr))) { $u = $x; break; }
    if (!$u || empty($u['activo']) || !clave_ok($u, $pw)) { $reg['bloqueo'][] = $ahora; guardar($dir . '/' . $nid . '.json', $reg); $fallo(); }
    $reg['bloqueo'] = [];
    if (vencido($reg)) { guardar($dir . '/' . $nid . '.json', $reg); salir(['ok' => false, 'error' => 'vencido', 'cuenta' => resumen_cuenta($reg)], 402); }
    $token = nuevo_token($reg);   // un token por dispositivo (según el plan)
    guardar($dir . '/' . $nid . '.json', $reg);
    salir(['ok' => true, 'id' => $nid, 'clave' => $token, 'version' => $reg['version'], 'cuenta' => resumen_cuenta($reg)]);
}
if ($a === 'crear') {
    if (!validar($in['datos'] ?? null)) salir(['ok' => false, 'error' => 'datos'], 400);
    $slug = strtolower(trim((string)($in['negocio'] ?? '')));
    if ($slug === '') $slug = 'n-' . substr($id, 0, 10);
    if (!preg_match('/^[a-z0-9-]{3,30}$/', $slug)) salir(['ok' => false, 'error' => 'nombre'], 400);
    $rg = $in['registro'] ?? null; $cuenta = null; $acepta = null;
    if (!is_array($rg)) salir(['ok' => false, 'error' => 'registro_requerido'], 403);
    if (is_array($rg)) {                                   // registro desde «Crea tu negocio»: términos y política son obligatorios
        $plan = (string)($rg['plan'] ?? ''); $nom = trim(preg_replace('/\s+/u', ' ', (string)($rg['nombre'] ?? '')));
        $correo = strtolower(trim((string)($rg['correo'] ?? '')));
        $tel = preg_replace('/\D/', '', (string)($rg['telefono'] ?? '')); if (strlen($tel) === 12 && substr($tel, 0, 2) === '57') $tel = substr($tel, 2);
        if (!preg_match('/^3\d{9}$/', $tel)) salir(['ok' => false, 'error' => 'telefono'], 400);
        if (($rg['acepta_terminos'] ?? null) !== true || ($rg['acepta_privacidad'] ?? null) !== true) salir(['ok' => false, 'error' => 'aceptacion'], 400);
        if (!isset(PLANES[$plan]) || mb_strlen($nom) < 3 || mb_strlen($nom) > 60 || !filter_var($correo, FILTER_VALIDATE_EMAIL)) salir(['ok' => false, 'error' => 'registro'], 400);
        $tdoc = (string)($rg['tipo_documento'] ?? ''); $ndoc = preg_replace('/[^0-9-]/', '', (string)($rg['documento'] ?? ''));
        if (!in_array($tdoc, ['NIT', 'CC', 'CE'], true) || !preg_match('/^\d{5,12}(-\d)?$/', $ndoc)) salir(['ok' => false, 'error' => 'documento'], 400);
        $vf = $dir . '/verificaciones.json'; $lkv = @fopen($dir . '/verificaciones.lock', 'c'); if ($lkv) flock($lkv, LOCK_EX);
        $VV = is_file($vf) ? (json_decode((string)@file_get_contents($vf), true) ?: []) : []; $kc = hash('sha256', $correo); $xv = $VV['c'][$kc] ?? null;
        if (!$xv || empty($xv['ficha']) || ($xv['exp'] ?? 0) < time() || !hash_equals((string)$xv['ficha'], hash('sha256', (string)($rg['ficha'] ?? '')))) salir(['ok' => false, 'error' => 'sin_verificar'], 403);
        $verificado = (string)($xv['verificado'] ?? '');
        $vt = substr((string)($rg['version_terminos'] ?? ''), 0, 20); $vp = substr((string)($rg['version_privacidad'] ?? ''), 0, 20);
        if ($vt === '' || $vp === '') salir(['ok' => false, 'error' => 'aceptacion'], 400);
        $ahora = time();
        $cuenta = ['plan' => $plan, 'nombre' => $nom, 'correo' => $correo, 'correo_verificado' => $verificado, 'tipo_documento' => $tdoc, 'documento' => $ndoc, 'telefono' => $tel, 'creado' => $ahora, 'prueba_hasta' => $ahora + DIAS_PRUEBA * 86400, 'pagado_hasta' => 0];
        $acepta = ['fecha' => gmdate('c', $ahora), 'negocio' => $slug, 'id' => $id, 'nombre' => $nom, 'correo' => $correo, 'correo_verificado' => $verificado, 'tipo_documento' => $tdoc, 'documento' => $ndoc, 'telefono' => $tel, 'plan' => $plan,
                   'terminos' => $vt, 'privacidad' => $vp, 'acepta_terminos' => true, 'acepta_privacidad' => true,
                   'ip' => (string)($_SERVER['REMOTE_ADDR'] ?? ''), 'agente' => substr((string)($_SERVER['HTTP_USER_AGENT'] ?? ''), 0, 250)];
    } elseif (count(negocios($dir)) > 0) salir(['ok' => false, 'error' => 'registro_requerido'], 403);   // los negocios nuevos se crean desde el registro
    if (correos_ajenos($dir, $id, $in['datos'])) salir(['ok' => false, 'error' => 'correo_usado'], 409);
    if (is_file($f)) salir(['ok' => false, 'error' => 'existe'], 409);
    $lk = @fopen($dir . '/indice.lock', 'c'); if ($lk) flock($lk, LOCK_EX);
    $idx = indice($dir); if (isset($idx[$slug])) salir(['ok' => false, 'error' => 'nombre_usado'], 409);
    if (count(negocios($dir)) >= MAX_NEGOCIOS) salir(['ok' => false, 'error' => 'tope'], 429);
    $reg = ['hash' => $hash, 'negocio' => $slug, 'tokens' => [], 'version' => 1, 'fecha' => gmdate('c'), 'datos' => $in['datos']];
    if ($cuenta) {
        if (supera_usuarios(['cuenta' => $cuenta], $in['datos'])) salir(['ok' => false, 'error' => 'limite_usuarios'], 409);
        $reg['cuenta'] = $cuenta; $reg['aceptacion'] = $acepta;
        $vf = $dir . '/verificaciones.json'; $VV = is_file($vf) ? (json_decode((string)@file_get_contents($vf), true) ?: []) : []; unset($VV['c'][hash('sha256', $cuenta['correo'])]); file_put_contents($vf, json_encode($VV), LOCK_EX);   // la ficha es de un solo uso
        @file_put_contents($dir . '/aceptaciones.log', json_encode($acepta, JSON_UNESCAPED_UNICODE) . "\n", FILE_APPEND | LOCK_EX);   // respaldo jurídico, fuera de la web
    }
    guardar($f, $reg); $idx[$slug] = $id; file_put_contents($dir . '/indice.json', json_encode($idx), LOCK_EX); registrar_correos($dir, $id, $in['datos']); recordar_google($dir, $in['datos']); salir(['ok' => true, 'version' => 1, 'fecha' => $reg['fecha'], 'negocio' => $slug, 'cuenta' => resumen_cuenta($reg)]);
}

if (!is_file($f)) { usleep(400000); salir(['ok' => false, 'error' => 'acceso'], 403); }   // no se crean archivos para ids que no existen
if ($a === 'estado' && is_file($dir . '/' . $id . '.ver')) {
    $v = json_decode((string)@file_get_contents($dir . '/' . $id . '.ver'), true);
    if (is_array($v) && isset($v['hash']) && (hash_equals($v['hash'], $hash) || in_array($hash, $v['tokens'] ?? [], true))) {
        if (!empty($v['vence']) && time() > (int)$v['vence']) salir(['ok' => false, 'error' => 'vencido'], 402);
        salir(['ok' => true, 'version' => $v['version'], 'fecha' => $v['fecha']]);
    }
}
$fp = @fopen($dir . '/' . $id . '.lock', 'c'); if ($fp) flock($fp, LOCK_EX);    // una operacion a la vez por negocio
$reg = leer($f);
$okAuth = $reg && (hash_equals($reg['hash'], $hash) || in_array($hash, $reg['tokens'] ?? [], true));
if (!$okAuth) { usleep(400000); salir(['ok' => false, 'error' => 'acceso'], 403); }

if ($a === 'cuenta') salir(['ok' => true, 'cuenta' => resumen_cuenta($reg), 'negocio' => $reg['negocio'] ?? '']);
if ($a === 'correo_libre') {                              // ¿ese correo está libre (o es de este mismo negocio)?
    $c = strtolower(trim((string)($in['correo'] ?? ''))); if (!filter_var($c, FILTER_VALIDATE_EMAIL)) salir(['ok' => false, 'error' => 'correo'], 400);
    $cm = json_decode((string)@file_get_contents($dir . '/correos.json'), true); $de = is_array($cm) ? ($cm[$c] ?? null) : null;
    salir(['ok' => true, 'libre' => !$de || $de === $id]);
}
if (vencido($reg) && $a !== 'eliminar') salir(['ok' => false, 'error' => 'vencido', 'cuenta' => resumen_cuenta($reg)], 402);
if ($a === 'mesa_wompi') {                                // llaves Wompi del restaurante: se guardan solo en el servidor
    $W = mc_wompi($id);
    if (!empty($in['guardar'])) {
        $pub = trim((string)($in['pub'] ?? '')); $integ = trim((string)($in['integ'] ?? '')); $ev = trim((string)($in['eventos'] ?? ''));
        if ($pub !== '' && !preg_match('/^pub_(test|prod)_[A-Za-z0-9]{8,80}$/', $pub)) salir(['ok' => false, 'error' => 'pub'], 400);
        if ($integ !== '' && !preg_match('/^(test|prod)_integrity_[A-Za-z0-9]{8,80}$/', $integ)) salir(['ok' => false, 'error' => 'integ'], 400);
        if ($ev !== '' && !preg_match('/^(test|prod)_events_[A-Za-z0-9]{8,80}$/', $ev)) salir(['ok' => false, 'error' => 'eventos'], 400);
        if ($pub !== '') $W['pub'] = $pub; if ($integ !== '') $W['integ'] = $integ; if ($ev !== '') $W['eventos'] = $ev;
        $W['activo'] = !empty($in['activo']) && !empty($W['pub']) && !empty($W['integ']);
        if (!empty($W['pub']) && !empty($W['integ']) && (strpos($W['pub'], 'pub_test_') === 0) !== (strpos($W['integ'], 'test_') === 0)) salir(['ok' => false, 'error' => 'mezcla'], 400);
        mc_guardar(mc_dir() . '/wompi-' . $id . '.json', $W);
    }
    salir(['ok' => true, 'activo' => !empty($W['activo']), 'pub' => !empty($W['pub']) ? substr($W['pub'], 0, 9) . '…' . substr($W['pub'], -4) : '', 'integ' => !empty($W['integ']), 'eventos' => !empty($W['eventos']), 'prueba' => strpos($W['pub'] ?? '', 'pub_test_') === 0]);
}
if ($a === 'mesa_avisos') {                               // llamados al mesero y pagos en línea desde «desde»
    $d = (float)($in['desde'] ?? 0); $A = array_values(array_filter(mc_json(mc_dir() . '/avisos-' . $id . '.json'), fn($x) => (float)($x['t'] ?? 0) > $d));
    salir(['ok' => true, 'avisos' => $A, 'ahora' => microtime(true)]);
}
if ($a === 'estado') salir(['ok' => true, 'version' => $reg['version'], 'fecha' => $reg['fecha']]);
if ($a === 'eliminar') {                                  // borra el negocio completo (usuarios, ventas, todo) del servidor
    if (($in['confirmar'] ?? '') !== 'ELIMINAR') salir(['ok' => false, 'error' => 'confirmar'], 400);
    $idx = indice($dir); foreach ($idx as $k => $v) if ($v === $id) unset($idx[$k]); file_put_contents($dir . '/indice.json', json_encode($idx), LOCK_EX);
    $cm = json_decode(@file_get_contents($dir . '/correos.json'), true); if (is_array($cm)) { foreach ($cm as $k => $v) if ($v === $id) unset($cm[$k]); file_put_contents($dir . '/correos.json', json_encode($cm), LOCK_EX); }
    @file_put_contents($dir . '/' . $id . '.borrado', gmdate('c'));   // marca para que los otros dispositivos se enteren
    @unlink($f); @unlink($dir . '/' . $id . '.ver');
    salir(['ok' => true]);
}
if ($a === 'bajar') salir(['ok' => true, 'version' => $reg['version'], 'fecha' => $reg['fecha'], 'datos' => $reg['datos']]);
if ($a === 'subir') {
    if (!validar($in['datos'] ?? null)) salir(['ok' => false, 'error' => 'datos'], 400);
    if ((int)($in['base'] ?? 0) !== (int)$reg['version']) salir(['ok' => false, 'conflicto' => true, 'version' => $reg['version'], 'fecha' => $reg['fecha']], 409);
    if (supera_usuarios($reg, $in['datos'])) salir(['ok' => false, 'error' => 'limite_usuarios', 'cuenta' => resumen_cuenta($reg)], 409);
    if (correos_ajenos($dir, $id, $in['datos'], $reg['datos'] ?? [])) salir(['ok' => false, 'error' => 'correo_usado'], 409);   // un correo nuevo = un solo negocio
    $reg['version']++; $reg['fecha'] = gmdate('c'); $reg['datos'] = $in['datos'];
    guardar($f, $reg); registrar_correos($dir, $id, $reg['datos']); recordar_google($dir, $reg['datos']); mc_indexar($id, $reg['datos']); salir(['ok' => true, 'version' => $reg['version'], 'fecha' => $reg['fecha']]);
}
salir(['ok' => false, 'error' => 'accion'], 400);
