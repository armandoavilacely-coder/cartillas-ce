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

function indice($dir) { $j = json_decode(@file_get_contents($dir . '/indice.json'), true); return is_array($j) ? $j : []; }
function registrar_correos($dir, $id, $datos) {            // correo -> negocio (el primero que lo registra se queda con él)
    $u = json_decode($datos['gastrobar-pos-usuarios'] ?? '[]', true); if (!is_array($u)) return;
    $lk = @fopen($dir . '/correos.lock', 'c'); if ($lk) flock($lk, LOCK_EX);
    $cm = json_decode(@file_get_contents($dir . '/correos.json'), true); if (!is_array($cm)) $cm = [];
    foreach ($u as $x) { $c = strtolower(trim((string)($x['correo'] ?? ''))); if ($c !== '' && strlen($c) <= 80 && !isset($cm[$c])) $cm[$c] = $id; }
    file_put_contents($dir . '/correos.json', json_encode($cm), LOCK_EX);
}
function correos_ajenos($dir, $id, $datos) {                // correos de estos usuarios que ya pertenecen a OTRO negocio
    $u = json_decode($datos['gastrobar-pos-usuarios'] ?? '[]', true); $cm = json_decode(@file_get_contents($dir . '/correos.json'), true); $r = [];
    if (is_array($u) && is_array($cm)) foreach ($u as $x) { $c = strtolower(trim((string)($x['correo'] ?? ''))); if ($c !== '' && isset($cm[$c]) && $cm[$c] !== $id) $r[] = $c; }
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
        if (!$nid && strpos($usr, '@') === false) { $todos = negocios($dir); if (count($todos) === 1) $nid = basename($todos[0], '.json'); }   // un solo negocio en el servidor: basta el usuario
    }   // sin nombre de negocio: se busca por el correo
    if (!$nid || !preg_match('/^[a-f0-9]{32}$/', $nid) || !is_file($dir . '/' . $nid . '.json')) $fallo();
    $fp = @fopen($dir . '/' . $nid . '.lock', 'c'); if ($fp) flock($fp, LOCK_EX);
    $reg = leer($dir . '/' . $nid . '.json'); if (!$reg) $fallo();
    $ahora = time(); $reg['bloqueo'] = array_values(array_filter($reg['bloqueo'] ?? [], fn($t) => $t > $ahora - 900));
    if (count($reg['bloqueo']) >= 8) { salir(['ok' => false, 'error' => 'bloqueado'], 429); }       // 8 intentos fallidos en 15 minutos
    $usuarios = json_decode($reg['datos']['gastrobar-pos-usuarios'] ?? '[]', true); $u = null;
    if (is_array($usuarios)) foreach ($usuarios as $x) if (is_array($x) && (($x['usuario'] ?? '') === $usr || (!empty($x['correo']) && $x['correo'] === $usr))) { $u = $x; break; }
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
    if (is_array($rg)) {                                   // registro desde «Crea tu negocio»: términos y política son obligatorios
        $plan = (string)($rg['plan'] ?? ''); $nom = trim(preg_replace('/\s+/u', ' ', (string)($rg['nombre'] ?? '')));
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
    if (correos_ajenos($dir, $id, $in['datos'])) salir(['ok' => false, 'error' => 'correo_usado'], 409);
    if (is_file($f)) salir(['ok' => false, 'error' => 'existe'], 409);
    $lk = @fopen($dir . '/indice.lock', 'c'); if ($lk) flock($lk, LOCK_EX);
    $idx = indice($dir); if (isset($idx[$slug])) salir(['ok' => false, 'error' => 'nombre_usado'], 409);
    if (count(negocios($dir)) >= MAX_NEGOCIOS) salir(['ok' => false, 'error' => 'tope'], 429);
    $reg = ['hash' => $hash, 'negocio' => $slug, 'tokens' => [], 'version' => 1, 'fecha' => gmdate('c'), 'datos' => $in['datos']];
    if ($cuenta) {
        if (supera_usuarios(['cuenta' => $cuenta], $in['datos'])) salir(['ok' => false, 'error' => 'limite_usuarios'], 409);
        $reg['cuenta'] = $cuenta; $reg['aceptacion'] = $acepta;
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
if (vencido($reg) && $a !== 'eliminar') salir(['ok' => false, 'error' => 'vencido', 'cuenta' => resumen_cuenta($reg)], 402);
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
    $reg['version']++; $reg['fecha'] = gmdate('c'); $reg['datos'] = $in['datos'];
    guardar($f, $reg); registrar_correos($dir, $id, $reg['datos']); recordar_google($dir, $reg['datos']); salir(['ok' => true, 'version' => $reg['version'], 'fecha' => $reg['fecha']]);
}
salir(['ok' => false, 'error' => 'accion'], 400);
