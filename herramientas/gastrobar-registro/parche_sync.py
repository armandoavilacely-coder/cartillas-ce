import os
"""Parche exacto sobre gastrobarpossystem/api/sync.php (versión publicada en php.pak).
Agrega: registro de negocios con aceptación obligatoria de términos y política (guardada como respaldo),
cuenta con plan y prueba de 5 días, bloqueo al vencer, acción «cuenta» y límites del plan Esencial.
Uso: python3 parche_sync.py entrada.php salida.php"""
import sys

src, dst = sys.argv[1:3]
t = open(src, encoding="utf8").read()

def una(viejo, nuevo):
    global t
    assert t.count(viejo) == 1, (viejo[:80], t.count(viejo))
    t = t.replace(viejo, nuevo)

# 1) Tope de negocios y constantes de planes
una("const MAX_NEGOCIOS = 50;         // tope de negocios en este servidor (subelo cuando se venda)",
    """const MAX_NEGOCIOS = 300;        // tope de negocios en este servidor
const DIAS_PRUEBA = 5;           // prueba gratis de los negocios que se registran
const PLANES = ['esencial' => ['usuarios' => 5, 'dispositivos' => 3], 'pro' => ['usuarios' => 0, 'dispositivos' => 0]];   // 0 = sin límite""")

# 2) La versión liviana (.ver) guarda también el vencimiento, para que «estado» lo revise sin leer todo
una("""    if (isset($reg['hash'])) @file_put_contents(dirname($f) . '/' . basename($f, '.json') . '.ver', json_encode(['version' => $reg['version'], 'fecha' => $reg['fecha'], 'hash' => $reg['hash'], 'tokens' => $reg['tokens'] ?? []]), LOCK_EX);""",
    """    if (isset($reg['hash'])) @file_put_contents(dirname($f) . '/' . basename($f, '.json') . '.ver', json_encode(['version' => $reg['version'], 'fecha' => $reg['fecha'], 'hash' => $reg['hash'], 'tokens' => $reg['tokens'] ?? [], 'vence' => vence($reg)]), LOCK_EX);""")

# 3) Funciones de cuenta: vencimiento, resumen y límites
una("function indice($dir) {",
    """/* ---------- Cuenta del negocio: plan, prueba y pago ---------- */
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

function indice($dir) {""")

# 4) Ingreso con Google y con usuario: tokens según el plan y bloqueo al vencer
una("""    if (!$u || empty($u['activo'])) $fallo();
    $token = bin2hex(random_bytes(32)); $reg['tokens'] = array_slice(array_merge($reg['tokens'] ?? [], [hash('sha256', 'gastrobar-sync' . $token)]), -30);
    guardar($dir . '/' . $nid . '.json', $reg);
    salir(['ok' => true, 'id' => $nid, 'clave' => $token, 'version' => $reg['version']]);""",
    """    if (!$u || empty($u['activo'])) $fallo();
    if (vencido($reg)) salir(['ok' => false, 'error' => 'vencido', 'cuenta' => resumen_cuenta($reg)], 402);
    $token = nuevo_token($reg);
    guardar($dir . '/' . $nid . '.json', $reg);
    salir(['ok' => true, 'id' => $nid, 'clave' => $token, 'version' => $reg['version'], 'cuenta' => resumen_cuenta($reg)]);""")
una("""    $reg['bloqueo'] = [];
    $token = bin2hex(random_bytes(32)); $reg['tokens'] = array_slice(array_merge($reg['tokens'] ?? [], [hash('sha256', 'gastrobar-sync' . $token)]), -30);   // un token por dispositivo (los 30 últimos)
    guardar($dir . '/' . $nid . '.json', $reg);
    salir(['ok' => true, 'id' => $nid, 'clave' => $token, 'version' => $reg['version']]);""",
    """    $reg['bloqueo'] = [];
    if (vencido($reg)) { guardar($dir . '/' . $nid . '.json', $reg); salir(['ok' => false, 'error' => 'vencido', 'cuenta' => resumen_cuenta($reg)], 402); }
    $token = nuevo_token($reg);   // un token por dispositivo (según el plan)
    guardar($dir . '/' . $nid . '.json', $reg);
    salir(['ok' => true, 'id' => $nid, 'clave' => $token, 'version' => $reg['version'], 'cuenta' => resumen_cuenta($reg)]);""")

# 5) Crear: con registro (aceptación obligatoria) o, sin registro, solo el primer negocio del servidor
una("""    if (!preg_match('/^[a-z0-9-]{3,30}$/', $slug)) salir(['ok' => false, 'error' => 'nombre'], 400);
    if (correos_ajenos($dir, $id, $in['datos'])) salir(['ok' => false, 'error' => 'correo_usado'], 409);""",
    """    if (!preg_match('/^[a-z0-9-]{3,30}$/', $slug)) salir(['ok' => false, 'error' => 'nombre'], 400);
    $rg = $in['registro'] ?? null; $cuenta = null; $acepta = null;
    if (is_array($rg)) {                                   // registro desde «Crea tu negocio»: términos y política son obligatorios
        $plan = (string)($rg['plan'] ?? ''); $nom = trim(preg_replace('/\\s+/u', ' ', (string)($rg['nombre'] ?? '')));
        $correo = strtolower(trim((string)($rg['correo'] ?? '')));
        if (($rg['acepta_terminos'] ?? null) !== true || ($rg['acepta_privacidad'] ?? null) !== true) salir(['ok' => false, 'error' => 'aceptacion'], 400);
        if (!isset(PLANES[$plan]) || mb_strlen($nom) < 3 || mb_strlen($nom) > 60 || !filter_var($correo, FILTER_VALIDATE_EMAIL)) salir(['ok' => false, 'error' => 'registro'], 400);
        $vt = substr((string)($rg['version_terminos'] ?? ''), 0, 20); $vp = substr((string)($rg['version_privacidad'] ?? ''), 0, 20);
        if ($vt === '' || $vp === '') salir(['ok' => false, 'error' => 'aceptacion'], 400);
        $ahora = time();
        $cuenta = ['plan' => $plan, 'nombre' => $nom, 'correo' => $correo, 'creado' => $ahora, 'prueba_hasta' => $ahora + DIAS_PRUEBA * 86400, 'pagado_hasta' => 0];
        $acepta = ['fecha' => gmdate('c', $ahora), 'negocio' => $slug, 'id' => $id, 'nombre' => $nom, 'correo' => $correo, 'plan' => $plan,
                   'terminos' => $vt, 'privacidad' => $vp, 'acepta_terminos' => true, 'acepta_privacidad' => true,
                   'ip' => (string)($_SERVER['REMOTE_ADDR'] ?? ''), 'agente' => substr((string)($_SERVER['HTTP_USER_AGENT'] ?? ''), 0, 250)];
    } elseif (count(negocios($dir)) > 0) salir(['ok' => false, 'error' => 'registro_requerido'], 403);   // los negocios nuevos se crean desde el registro
    if (correos_ajenos($dir, $id, $in['datos'])) salir(['ok' => false, 'error' => 'correo_usado'], 409);""")
una("""    $reg = ['hash' => $hash, 'negocio' => $slug, 'tokens' => [], 'version' => 1, 'fecha' => gmdate('c'), 'datos' => $in['datos']];
    guardar($f, $reg);""",
    """    $reg = ['hash' => $hash, 'negocio' => $slug, 'tokens' => [], 'version' => 1, 'fecha' => gmdate('c'), 'datos' => $in['datos']];
    if ($cuenta) {
        if (supera_usuarios(['cuenta' => $cuenta], $in['datos'])) salir(['ok' => false, 'error' => 'limite_usuarios'], 409);
        $reg['cuenta'] = $cuenta; $reg['aceptacion'] = $acepta;
        @file_put_contents($dir . '/aceptaciones.log', json_encode($acepta, JSON_UNESCAPED_UNICODE) . "\\n", FILE_APPEND | LOCK_EX);   // respaldo jurídico, fuera de la web
    }
    guardar($f, $reg);""")
una("""recordar_google($dir, $in['datos']); salir(['ok' => true, 'version' => 1, 'fecha' => $reg['fecha']]);""",
    """recordar_google($dir, $in['datos']); salir(['ok' => true, 'version' => 1, 'fecha' => $reg['fecha'], 'negocio' => $slug, 'cuenta' => resumen_cuenta($reg)]);""")

# 6) Estado rápido: si venció, avisar
una("""    if (is_array($v) && isset($v['hash']) && (hash_equals($v['hash'], $hash) || in_array($hash, $v['tokens'] ?? [], true))) salir(['ok' => true, 'version' => $v['version'], 'fecha' => $v['fecha']]);""",
    """    if (is_array($v) && isset($v['hash']) && (hash_equals($v['hash'], $hash) || in_array($hash, $v['tokens'] ?? [], true))) {
        if (!empty($v['vence']) && time() > (int)$v['vence']) salir(['ok' => false, 'error' => 'vencido'], 402);
        salir(['ok' => true, 'version' => $v['version'], 'fecha' => $v['fecha']]);
    }""")

# 7) Después de autenticar: cuenta, bloqueo al vencer y límite de usuarios al subir
una("""if ($a === 'estado') salir(['ok' => true, 'version' => $reg['version'], 'fecha' => $reg['fecha']]);""",
    """if ($a === 'cuenta') salir(['ok' => true, 'cuenta' => resumen_cuenta($reg), 'negocio' => $reg['negocio'] ?? '']);
if (vencido($reg) && $a !== 'eliminar') salir(['ok' => false, 'error' => 'vencido', 'cuenta' => resumen_cuenta($reg)], 402);
if ($a === 'estado') salir(['ok' => true, 'version' => $reg['version'], 'fecha' => $reg['fecha']]);""")
una("""    if ((int)($in['base'] ?? 0) !== (int)$reg['version']) salir(['ok' => false, 'conflicto' => true, 'version' => $reg['version'], 'fecha' => $reg['fecha']], 409);""",
    """    if ((int)($in['base'] ?? 0) !== (int)$reg['version']) salir(['ok' => false, 'conflicto' => true, 'version' => $reg['version'], 'fecha' => $reg['fecha']], 409);
    if (supera_usuarios($reg, $in['datos'])) salir(['ok' => false, 'error' => 'limite_usuarios', 'cuenta' => resumen_cuenta($reg)], 409);""")


# 8) Panel de administración (acciones panel_*), antes de la validación de credenciales de negocio
PANEL = open(__import__('os').path.join(__import__('os').path.dirname(__file__) or '.', 'panel_api.php'), encoding='utf8').read()
una("$a = $in['a'] ?? '';\n$id = $in['id'] ?? ''; $clave = $in['clave'] ?? '';",
    "$a = $in['a'] ?? '';\n" + PANEL + "\n$id = $in['id'] ?? ''; $clave = $in['clave'] ?? '';")

# 9) Celular del negocio en el registro (para el seguimiento comercial)
una("""        $correo = strtolower(trim((string)($rg['correo'] ?? '')));""",
    """        $correo = strtolower(trim((string)($rg['correo'] ?? '')));
        $tel = preg_replace('/\\D/', '', (string)($rg['telefono'] ?? '')); if (strlen($tel) === 12 && substr($tel, 0, 2) === '57') $tel = substr($tel, 2);
        if (!preg_match('/^3\\d{9}$/', $tel)) salir(['ok' => false, 'error' => 'telefono'], 400);""")
una("""        $cuenta = ['plan' => $plan, 'nombre' => $nom, 'correo' => $correo, 'creado' => $ahora,""",
    """        $cuenta = ['plan' => $plan, 'nombre' => $nom, 'correo' => $correo, 'telefono' => $tel, 'creado' => $ahora,""")
una("""        $acepta = ['fecha' => gmdate('c', $ahora), 'negocio' => $slug, 'id' => $id, 'nombre' => $nom, 'correo' => $correo, 'plan' => $plan,""",
    """        $acepta = ['fecha' => gmdate('c', $ahora), 'negocio' => $slug, 'id' => $id, 'nombre' => $nom, 'correo' => $correo, 'telefono' => $tel, 'plan' => $plan,""")

# 10) Verificación del correo por código (reg_codigo / reg_validar) y función de envío
VERIF = open(__import__('os').path.join(__import__('os').path.dirname(__file__) or '.', 'verificacion_api.php'), encoding='utf8').read()
una("\n$id = $in['id'] ?? ''; $clave = $in['clave'] ?? '';", VERIF + "\n$id = $in['id'] ?? ''; $clave = $in['clave'] ?? '';")
una("function indice($dir) {", """/* Envío de correo del registro: usa el mismo buzón SMTP del sitio (envios@), con el nombre Gastrobar POS System */
function enviar_correo_gb($to, $asunto, $html, $txt) {
    $log = getenv('GASTROBAR_MAIL_LOG');
    if ($log) { @file_put_contents($log, json_encode(['to' => $to, 'asunto' => $asunto, 'txt' => $txt], JSON_UNESCAPED_UNICODE) . "\\n", FILE_APPEND | LOCK_EX); return true; }
    $dr = rtrim($_SERVER['DOCUMENT_ROOT'] ?? '', '/');
    $lib = ($dr !== '' ? $dr : dirname(__DIR__, 2)) . '/_correo.php'; if (!is_file($lib)) return false;
    require_once $lib; if (!function_exists('ce_enviar')) return false;
    $ce = getenv('CE_DATA_DIR') ?: (($dr !== '' ? dirname($dr) : dirname(__DIR__, 3)) . '/ce_data');
    if (!is_file($ce . '/smtp.json') && is_file($dr . '/ce_data/smtp.json')) $ce = $dr . '/ce_data';
    try { $r = ce_enviar($ce, $to, $asunto, $html, $txt, ['X-Nombre-Remitente' => 'Gastrobar POS System']); return !empty($r[0]); } catch (Throwable $e) { return false; }
}

function indice($dir) {""")

# 11) Crear exige correo verificado (ficha) y documento (NIT o cédula)
una("""        $vt = substr((string)($rg['version_terminos'] ?? ''), 0, 20); $vp = substr((string)($rg['version_privacidad'] ?? ''), 0, 20);""",
    """        $tdoc = (string)($rg['tipo_documento'] ?? ''); $ndoc = preg_replace('/[^0-9-]/', '', (string)($rg['documento'] ?? ''));
        if (!in_array($tdoc, ['NIT', 'CC', 'CE'], true) || !preg_match('/^\\d{5,12}(-\\d)?$/', $ndoc)) salir(['ok' => false, 'error' => 'documento'], 400);
        $vf = $dir . '/verificaciones.json'; $lkv = @fopen($dir . '/verificaciones.lock', 'c'); if ($lkv) flock($lkv, LOCK_EX);
        $VV = is_file($vf) ? (json_decode((string)@file_get_contents($vf), true) ?: []) : []; $kc = hash('sha256', $correo); $xv = $VV['c'][$kc] ?? null;
        if (!$xv || empty($xv['ficha']) || ($xv['exp'] ?? 0) < time() || !hash_equals((string)$xv['ficha'], hash('sha256', (string)($rg['ficha'] ?? '')))) salir(['ok' => false, 'error' => 'sin_verificar'], 403);
        $verificado = (string)($xv['verificado'] ?? '');
        $vt = substr((string)($rg['version_terminos'] ?? ''), 0, 20); $vp = substr((string)($rg['version_privacidad'] ?? ''), 0, 20);""")
una("""        $cuenta = ['plan' => $plan, 'nombre' => $nom, 'correo' => $correo, 'telefono' => $tel, 'creado' => $ahora,""",
    """        $cuenta = ['plan' => $plan, 'nombre' => $nom, 'correo' => $correo, 'correo_verificado' => $verificado, 'tipo_documento' => $tdoc, 'documento' => $ndoc, 'telefono' => $tel, 'creado' => $ahora,""")
una("""'nombre' => $nom, 'correo' => $correo, 'telefono' => $tel, 'plan' => $plan,""",
    """'nombre' => $nom, 'correo' => $correo, 'correo_verificado' => $verificado, 'tipo_documento' => $tdoc, 'documento' => $ndoc, 'telefono' => $tel, 'plan' => $plan,""")
una("""        $reg['cuenta'] = $cuenta; $reg['aceptacion'] = $acepta;""",
    """        $reg['cuenta'] = $cuenta; $reg['aceptacion'] = $acepta;
        $vf = $dir . '/verificaciones.json'; $VV = is_file($vf) ? (json_decode((string)@file_get_contents($vf), true) ?: []) : []; unset($VV['c'][hash('sha256', $cuenta['correo'])]); file_put_contents($vf, json_encode($VV), LOCK_EX);   // la ficha es de un solo uso""")

# 12) Ingreso solo con usuario (sin correo) cuando hay varios negocios: se busca el negocio por usuario y contraseña
una("""        if (!$nid && strpos($usr, '@') === false) { $todos = negocios($dir); if (count($todos) === 1) $nid = basename($todos[0], '.json'); }   // un solo negocio en el servidor: basta el usuario""",
    """        if (!$nid && strpos($usr, '@') === false) {
            $todos = negocios($dir);
            if (count($todos) === 1) $nid = basename($todos[0], '.json');   // un solo negocio en el servidor: basta el usuario
            else $nid = negocio_por_usuario($dir, $usr, $pw, $fallo);      // varios: el negocio donde ese usuario y esa contraseña coinciden
        }""")
una("function indice($dir) {", """/* Busca el negocio de un usuario sin correo: solo negocios donde existe ese usuario activo y donde la contraseña coincide.
   Límite por IP (20 intentos en 15 min) porque cada verificación es costosa. Si coincide en más de un negocio, se pide el nombre del negocio. */
function negocio_por_usuario($dir, $usr, $pw, $fallo) {
    $ipf = $dir . '/entrar_ip.json'; $lk = @fopen($dir . '/entrar_ip.lock', 'c'); if ($lk) flock($lk, LOCK_EX);
    $I = json_decode((string)@file_get_contents($ipf), true); if (!is_array($I)) $I = [];
    $ip = (string)($_SERVER['REMOTE_ADDR'] ?? ''); $ahora = time();
    foreach ($I as $k => $l) { $I[$k] = array_values(array_filter((array)$l, fn($t) => $t > $ahora - 900)); if (!$I[$k]) unset($I[$k]); }
    if (count($I[$ip] ?? []) >= 20) { file_put_contents($ipf, json_encode($I), LOCK_EX); salir(['ok' => false, 'error' => 'bloqueado'], 429); }
    $I[$ip][] = $ahora; file_put_contents($ipf, json_encode($I), LOCK_EX); if ($lk) { flock($lk, LOCK_UN); fclose($lk); }
    $hallados = []; $revisados = 0;
    foreach (negocios($dir) as $f) {
        $reg = leer($f); if (!$reg) continue;
        $us = json_decode($reg['datos']['gastrobar-pos-usuarios'] ?? '[]', true); if (!is_array($us)) continue;
        foreach ($us as $x) {
            if (!is_array($x) || ($x['usuario'] ?? '') !== $usr || empty($x['activo'])) continue;
            if (++$revisados > 12) break 2;                       // tope de verificaciones por intento
            if (clave_ok($x, $pw)) $hallados[] = basename($f, '.json');
        }
    }
    if (count($hallados) > 1) salir(['ok' => false, 'error' => 'negocio_requerido'], 409);
    return $hallados[0] ?? null;
}

function indice($dir) {""")

# 13) Correo obligatorio y único entre negocios: consulta previa y rechazo al subir
una("""if ($a === 'cuenta') salir(['ok' => true, 'cuenta' => resumen_cuenta($reg), 'negocio' => $reg['negocio'] ?? '']);""",
    """if ($a === 'cuenta') salir(['ok' => true, 'cuenta' => resumen_cuenta($reg), 'negocio' => $reg['negocio'] ?? '']);
if ($a === 'correo_libre') {                              // ¿ese correo está libre (o es de este mismo negocio)?
    $c = strtolower(trim((string)($in['correo'] ?? ''))); if (!filter_var($c, FILTER_VALIDATE_EMAIL)) salir(['ok' => false, 'error' => 'correo'], 400);
    $cm = json_decode((string)@file_get_contents($dir . '/correos.json'), true); $de = is_array($cm) ? ($cm[$c] ?? null) : null;
    salir(['ok' => true, 'libre' => !$de || $de === $id]);
}""")
una("""    if (supera_usuarios($reg, $in['datos'])) salir(['ok' => false, 'error' => 'limite_usuarios', 'cuenta' => resumen_cuenta($reg)], 409);""",
    """    if (supera_usuarios($reg, $in['datos'])) salir(['ok' => false, 'error' => 'limite_usuarios', 'cuenta' => resumen_cuenta($reg)], 409);
    if (correos_ajenos($dir, $id, $in['datos'])) salir(['ok' => false, 'error' => 'correo_usado'], 409);   // un correo = un solo negocio""")


# 14) Ingreso con correo en todos los negocios donde está ese correo, y subir sin bloquear correos que el negocio ya tenía
una("""            if (!is_array($x) || ($x['usuario'] ?? '') !== $usr || empty($x['activo'])) continue;""",
    """            if (!is_array($x) || empty($x['activo']) || (($x['usuario'] ?? '') !== $usr && strtolower(trim((string)($x['correo'] ?? ''))) !== $usr)) continue;""")
una("""    if (count($hallados) > 1) salir(['ok' => false, 'error' => 'negocio_requerido'], 409);
    return $hallados[0] ?? null;""",
    """    $hallados = array_values(array_unique($hallados));
    if (count($hallados) > 1) {                              // la contraseña ya coincidió: se ofrecen los negocios para elegir
        $op = []; foreach ($hallados as $h) { $r = leer($dir . '/' . $h . '.json'); $c = $r['cuenta'] ?? []; $cfg = json_decode($r['datos']['gastrobar-pos-config'] ?? '{}', true);
            $nom = !empty($c['nombre']) ? $c['nombre'] : (is_array($cfg) ? (string)($cfg['emisor']['nombreComercial'] ?? '') : '');
            if (!empty($r['negocio'])) $op[] = ['negocio' => $r['negocio'], 'nombre' => $nom !== '' ? $nom : $r['negocio']]; }
        salir(['ok' => false, 'error' => 'negocio_requerido', 'opciones' => $op], 409);
    }
    return $hallados[0] ?? null;""")
una("""        $cm = json_decode(@file_get_contents($dir . '/correos.json'), true); $nid = is_array($cm) ? ($cm[$usr] ?? null) : null;
        if (!$nid && strpos($usr, '@') === false) {""",
    """        $cm = json_decode(@file_get_contents($dir . '/correos.json'), true); $nid = is_array($cm) ? ($cm[$usr] ?? null) : null;
        if (strpos($usr, '@') !== false) $nid = negocio_por_usuario($dir, $usr, $pw, $fallo);   // correo: el negocio donde ese correo y esa contraseña coinciden
        elseif (!$nid) {""")
una("""if (is_array($x) && (($x['usuario'] ?? '') === $usr || (!empty($x['correo']) && $x['correo'] === $usr))) { $u = $x; break; }""",
    """if (is_array($x) && (($x['usuario'] ?? '') === $usr || (!empty($x['correo']) && strtolower(trim($x['correo'])) === $usr))) { $u = $x; break; }""")
una("""function correos_ajenos($dir, $id, $datos) {                // correos de estos usuarios que ya pertenecen a OTRO negocio
    $u = json_decode($datos['gastrobar-pos-usuarios'] ?? '[]', true); $cm = json_decode(@file_get_contents($dir . '/correos.json'), true); $r = [];
    if (is_array($u) && is_array($cm)) foreach ($u as $x) { $c = strtolower(trim((string)($x['correo'] ?? ''))); if ($c !== '' && isset($cm[$c]) && $cm[$c] !== $id) $r[] = $c; }""",
    """function correos_ajenos($dir, $id, $datos, $antes = null) {   // correos NUEVOS de estos usuarios que ya pertenecen a OTRO negocio (los que el negocio ya tenía no bloquean)
    $u = json_decode($datos['gastrobar-pos-usuarios'] ?? '[]', true); $cm = json_decode(@file_get_contents($dir . '/correos.json'), true); $r = [];
    $ya = []; $ua = is_array($antes) ? json_decode($antes['gastrobar-pos-usuarios'] ?? '[]', true) : []; if (is_array($ua)) foreach ($ua as $x) if (is_array($x)) $ya[strtolower(trim((string)($x['correo'] ?? '')))] = 1;
    if (is_array($u) && is_array($cm)) foreach ($u as $x) { $c = strtolower(trim((string)($x['correo'] ?? ''))); if ($c !== '' && empty($ya[$c]) && isset($cm[$c]) && $cm[$c] !== $id) $r[] = $c; }""")
una("""    if (correos_ajenos($dir, $id, $in['datos'])) salir(['ok' => false, 'error' => 'correo_usado'], 409);   // un correo = un solo negocio""",
    """    if (correos_ajenos($dir, $id, $in['datos'], $reg['datos'] ?? [])) salir(['ok' => false, 'error' => 'correo_usado'], 409);   // un correo nuevo = un solo negocio""")

una("""    if (count($I[$ip] ?? []) >= 20) {""", """    if (count($I[$ip] ?? []) >= 40) {""")   # el ingreso con correo también pasa por aquí


# 15) Un negocio solo nace con el registro (5 días gratis) o la compra: «crear» sin registro se rechaza
una("""    $rg = $in['registro'] ?? null; $cuenta = null; $acepta = null;""",
    """    $rg = $in['registro'] ?? null; $cuenta = null; $acepta = null;
    if (!is_array($rg)) salir(['ok' => false, 'error' => 'registro_requerido'], 403);""")


# 16) Cuenta del cliente en la mesa (código), carta pública, llamar al mesero y pago con el Wompi del restaurante
_mesa_api = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mesa_api.php"), encoding="utf-8").read()
_mesa_auth = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mesa_auth.php"), encoding="utf-8").read()
una("""$id = $in['id'] ?? ''; $clave = $in['clave'] ?? '';""", _mesa_api + "\n$id = $in['id'] ?? ''; $clave = $in['clave'] ?? '';")
una("""if ($a === 'estado') salir(['ok' => true, 'version' => $reg['version'], 'fecha' => $reg['fecha']]);""", _mesa_auth + """if ($a === 'estado') salir(['ok' => true, 'version' => $reg['version'], 'fecha' => $reg['fecha']]);""")
una("""    guardar($f, $reg); registrar_correos($dir, $id, $reg['datos']); recordar_google($dir, $reg['datos']); salir(['ok' => true, 'version' => $reg['version'], 'fecha' => $reg['fecha']]);""",
    """    guardar($f, $reg); registrar_correos($dir, $id, $reg['datos']); recordar_google($dir, $reg['datos']); mc_indexar($id, $reg['datos']); salir(['ok' => true, 'version' => $reg['version'], 'fecha' => $reg['fecha']]);""")

open(dst, "w", encoding="utf8").write(t)
print("ok", len(t))
