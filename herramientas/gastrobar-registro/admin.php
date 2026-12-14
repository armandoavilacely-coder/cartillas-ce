<?php
require __DIR__ . '/../acceso/lib.php';
header('Cache-Control: no-store');
ce_headers_seguras();
header('X-Robots-Tag: noindex, nofollow');
$b = ce_boot();
$msg = '';
if ($b === true) {
    if (($_GET['salir'] ?? '') === '1') { ce_logout(); header('Location: /admin/'); exit; }
    $isAdmin = ($S = ce_session()) && $S['role'] === 'admin';
    $cfg = ce_config();
    $setup = empty($cfg['admin_hash']);
    if ($setup && $_SERVER['REQUEST_METHOD'] === 'POST') {
        $sc = strtoupper(preg_replace('/[^A-Za-z0-9]/', '', (string)($_POST['s'] ?? '')));
        $p1 = (string)($_POST['p'] ?? ''); $p2 = (string)($_POST['p2'] ?? '');
        if (ce_rate_blocked()) { $msg = 'Demasiados intentos. Espera unos minutos.'; }
        elseif (!hash_equals((string)($cfg['setup_hash'] ?? ''), hash('sha256', $sc))) { ce_rate_fail(); $msg = 'El código de instalación no es correcto.'; }
        elseif (strlen($p1) < 10) { $msg = 'La contraseña debe tener al menos 10 caracteres.'; }
        elseif ($p1 !== $p2) { $msg = 'Las dos contraseñas no coinciden.'; }
        else {
            $cfg['admin_hash'] = password_hash($p1, PASSWORD_BCRYPT); unset($cfg['setup_hash']);
            file_put_contents(ce_dir() . '/config.json', json_encode($cfg, JSON_UNESCAPED_UNICODE), LOCK_EX);
            ce_rate_clear(); ce_login_admin(); header('Location: /admin/'); exit;
        }
    } elseif (!$setup && !$isAdmin && $_SERVER['REQUEST_METHOD'] === 'POST') {
        if (ce_rate_blocked()) { $msg = 'Demasiados intentos. Espera unos minutos.'; }
        else {
            $h = ce_config()['admin_hash'] ?? '';
            if ($h && password_verify((string)($_POST['p'] ?? ''), $h)) { ce_rate_clear(); ce_login_admin(); header('Location: /admin/'); exit; }
            ce_rate_fail(); $msg = 'Contraseña incorrecta.';
        }
    }
} else { $msg = $b; $isAdmin = false; $setup = false; }

/* ---- Administradora con sesion: pagina de administracion independiente (solo el panel, nada de la cartilla) ---- */
if (!empty($isAdmin)) {
    /* ================= Gastrobar POS: superadministrador de negocios (/admin/?gastrobar=1) =================
       Solo con sesión de administradora. Ve todos los negocios registrados y permite rescatarlos:
       activar o extender el pago, cambiar plan, dar días de prueba, restablecer la contraseña de un usuario
       (temporal, con cambio obligatorio), desbloquear, cerrar sesiones de dispositivos, descargar copia y suspender. */
    if (isset($_GET['gastrobar'])) {
        $gbDir = (function () {
            $dr = rtrim($_SERVER['DOCUMENT_ROOT'] ?? '', '/'); $c = [];
            if (getenv('GASTROBAR_DATOS')) $c[] = rtrim(getenv('GASTROBAR_DATOS'), '/');
            if ($dr !== '') $c[] = dirname($dr) . '/gastrobar_datos';
            $c[] = __DIR__ . '/../gastrobarpossystem/api/datos';
            foreach ($c as $d) if (is_dir($d) && (is_file($d . '/indice.json') || glob($d . '/*.json'))) return $d;
            return null;
        })();
        $gbPlanes = ['esencial' => 'Esencial', 'pro' => 'Pro'];
        $gbVence = function ($r) { $c = $r['cuenta'] ?? null; return is_array($c) ? max((int)($c['prueba_hasta'] ?? 0), (int)($c['pagado_hasta'] ?? 0)) : 0; };
        $gbGuardar = function ($f, $r) use ($gbVence) {
            $t = $f . '.tmp' . getmypid();
            if (file_put_contents($t, json_encode($r, JSON_UNESCAPED_UNICODE), LOCK_EX) === false) return false;
            rename($t, $f);
            @file_put_contents(dirname($f) . '/' . basename($f, '.json') . '.ver', json_encode(['version' => $r['version'], 'fecha' => $r['fecha'], 'hash' => $r['hash'], 'tokens' => $r['tokens'] ?? [], 'vence' => $gbVence($r)]), LOCK_EX);
            return true;
        };
        $gbClave = function () {                              // temporal: cumple las reglas del POS (12+, mayúscula, minúscula, número, símbolo)
            $g = ['ABCDEFGHJKLMNPQRSTUVWXYZ', 'abcdefghijkmnpqrstuvwxyz', '23456789', '#$%&*+?!@'];
            do { $s = ''; foreach ($g as $x) $s .= $x[random_int(0, strlen($x) - 1)]; $all = implode('', $g);
                 for ($i = 0; $i < 10; $i++) $s .= $all[random_int(0, strlen($all) - 1)];
                 $s = str_shuffle($s); } while (preg_match('/(.)\1\1/', $s));
            return $s;
        };
        $h = fn($s) => htmlspecialchars((string)$s, ENT_QUOTES, 'UTF-8');
        $fecha = fn($ts) => $ts ? date('d/m/Y H:i', (int)$ts) : '—';
        $gbMsg = ''; $gbErr = ''; $gbTemporal = null;

        if ($_SERVER['REQUEST_METHOD'] === 'POST' && $gbDir && ($_POST['op'] ?? '') === 'panel_clave') {
            /* Clave del panel aparte de Gastrobar POS System (/gastrobarpossystem/panel) */
            $c1 = (string)($_POST['clave1'] ?? ''); $c2 = (string)($_POST['clave2'] ?? '');
            if (!function_exists('ce_origen_ok') || !ce_origen_ok()) $gbErr = 'Solicitud rechazada (origen).';
            elseif (strlen($c1) < 12) $gbErr = 'La clave del panel debe tener al menos 12 caracteres.';
            elseif ($c1 !== $c2) $gbErr = 'Las dos claves no coinciden.';
            else {
                $pf = $gbDir . '/panel.json'; $P = is_file($pf) ? (json_decode((string)@file_get_contents($pf), true) ?: []) : [];
                $P['hash'] = password_hash($c1, PASSWORD_BCRYPT); $P['sesiones'] = []; $P['intentos'] = []; $P['cambiada'] = gmdate('c');
                file_put_contents($pf, json_encode($P), LOCK_EX);
                $gbMsg = 'Clave del panel guardada. Se cerraron las sesiones abiertas del panel. Entra en /gastrobarpossystem/panel';
            }
        } elseif ($_SERVER['REQUEST_METHOD'] === 'POST' && $gbDir) {
            $id = (string)($_POST['id'] ?? ''); $op = (string)($_POST['op'] ?? '');
            if (!function_exists('ce_origen_ok') || !ce_origen_ok()) { $gbErr = 'Solicitud rechazada (origen).'; }
            elseif (!preg_match('/^[a-f0-9]{32}$/', $id) || !is_file($gbDir . '/' . $id . '.json')) { $gbErr = 'Negocio no encontrado.'; }
            else {
                $f = $gbDir . '/' . $id . '.json';
                $lk = @fopen($gbDir . '/' . $id . '.lock', 'c'); if ($lk) flock($lk, LOCK_EX);
                $r = json_decode((string)@file_get_contents($f), true);
                if (!is_array($r)) { $gbErr = 'No se pudo leer el negocio.'; }
                elseif ($op === 'copia') {
                    header('Content-Type: application/json; charset=utf-8');
                    header('Content-Disposition: attachment; filename="gastrobar-' . preg_replace('/[^a-z0-9-]/', '', (string)($r['negocio'] ?? $id)) . '-' . date('Ymd-His') . '.json"');
                    echo json_encode(['negocio' => $r['negocio'] ?? '', 'fecha' => $r['fecha'] ?? '', 'version' => $r['version'] ?? 0, 'datos' => $r['datos'] ?? []], JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT);
                    exit;
                } else {
                    $cambia = false; $sube = false; $ahora = time();
                    if (!isset($r['cuenta']) || !is_array($r['cuenta'])) $r['cuenta'] = null;
                    $asegurar = function () use (&$r, $ahora) { if (!is_array($r['cuenta'])) $r['cuenta'] = ['plan' => 'pro', 'nombre' => (string)($r['negocio'] ?? ''), 'correo' => '', 'creado' => $ahora, 'prueba_hasta' => 0, 'pagado_hasta' => 0, 'anterior' => true]; };
                    if (in_array($op, ['pagar', 'prueba', 'plan', 'suspender'], true) && !is_array($r['cuenta'])) { $gbErr = 'Este negocio es anterior al registro: no tiene plan ni vencimiento.'; }
                    elseif ($op === 'pagar') {
                        $dias = max(1, min(400, (int)($_POST['dias'] ?? 30))); $asegurar();
                        $base = max($ahora, (int)$r['cuenta']['pagado_hasta'], (int)$r['cuenta']['prueba_hasta']);
                        $r['cuenta']['pagado_hasta'] = $base + $dias * 86400;
                        $r['cuenta']['pagos'][] = ['fecha' => gmdate('c'), 'dias' => $dias, 'nota' => mb_substr(trim((string)($_POST['nota'] ?? '')), 0, 120)];
                        $cambia = true; $gbMsg = "Acceso pagado por $dias días: vence el " . $fecha($r['cuenta']['pagado_hasta']) . '.';
                    } elseif ($op === 'prueba') {
                        $asegurar(); $r['cuenta']['prueba_hasta'] = max($ahora, (int)$r['cuenta']['prueba_hasta']) + 5 * 86400;
                        $cambia = true; $gbMsg = 'Prueba extendida 5 días: hasta el ' . $fecha($r['cuenta']['prueba_hasta']) . '.';
                    } elseif ($op === 'plan' && isset($gbPlanes[$_POST['plan'] ?? ''])) {
                        $asegurar(); $r['cuenta']['plan'] = $_POST['plan']; $cambia = true; $gbMsg = 'Plan cambiado a ' . $gbPlanes[$_POST['plan']] . '.';
                    } elseif ($op === 'suspender') {
                        $asegurar(); $r['cuenta']['pagado_hasta'] = 0; $r['cuenta']['prueba_hasta'] = $ahora - 1; $cambia = true; $gbMsg = 'Acceso suspendido. Los datos se conservan.';
                    } elseif ($op === 'eliminar') {
                        if (trim((string)($_POST['confirmar'] ?? '')) !== (string)($r['negocio'] ?? '')) { $gbErr = 'Para eliminar escribe exactamente el nombre del negocio: ' . ($r['negocio'] ?? ''); }
                        else {
                            $pap = $gbDir . '/papelera'; if (!is_dir($pap)) @mkdir($pap, 0750, true);
                            @file_put_contents($pap . '/.htaccess', "Require all denied\nDeny from all\n");
                            $sello = date('Ymd-His');
                            $idx = json_decode((string)@file_get_contents($gbDir . '/indice.json'), true); if (is_array($idx)) { foreach ($idx as $k => $v) if ($v === $id) unset($idx[$k]); file_put_contents($gbDir . '/indice.json', json_encode($idx), LOCK_EX); }
                            $cm = json_decode((string)@file_get_contents($gbDir . '/correos.json'), true); if (is_array($cm)) { foreach ($cm as $k => $v) if ($v === $id) unset($cm[$k]); file_put_contents($gbDir . '/correos.json', json_encode($cm), LOCK_EX); }
                            @rename($f, $pap . '/' . $id . '-' . $sello . '.json'); @unlink($gbDir . '/' . $id . '.ver');
                            @file_put_contents($gbDir . '/' . $id . '.borrado', gmdate('c'));
                            @file_put_contents($pap . '/eliminados.log', json_encode(['fecha' => gmdate('c'), 'id' => $id, 'negocio' => $r['negocio'] ?? '', 'ip' => (string)($_SERVER['REMOTE_ADDR'] ?? '')]) . "\n", FILE_APPEND | LOCK_EX);
                            $gbMsg = 'Negocio «' . ($r['negocio'] ?? '') . '» eliminado. Quedó una copia en la papelera del servidor (gastrobar_datos/papelera).';
                        }
                    } elseif ($op === 'sesiones') {
                        $r['tokens'] = []; $cambia = true; $gbMsg = 'Se cerraron las sesiones de todos los dispositivos. Cada uno debe volver a entrar con su usuario.';
                    } elseif ($op === 'desbloquear' || $op === 'clave') {
                        $uid = (int)($_POST['usuario'] ?? 0);
                        $us = json_decode($r['datos']['gastrobar-pos-usuarios'] ?? '[]', true);
                        $pos = null; if (is_array($us)) foreach ($us as $k => $x) if ((int)($x['id'] ?? -1) === $uid) { $pos = $k; break; }
                        if ($pos === null) { $gbErr = 'Usuario no encontrado.'; }
                        else {
                            $us[$pos]['bloqueadoHasta'] = 0; $us[$pos]['intentosFallidos'] = 0; $r['bloqueo'] = [];
                            if ($op === 'clave') {
                                $gbTemporal = $gbClave();
                                $sal = bin2hex(random_bytes(16)); $it = max(1000, min(2000000, (int)($us[$pos]['iteraciones'] ?? 600000)));
                                $us[$pos]['sal'] = $sal; $us[$pos]['iteraciones'] = $it;
                                $us[$pos]['hash'] = hash_pbkdf2('sha256', class_exists('Normalizer') ? (Normalizer::normalize($gbTemporal, Normalizer::FORM_KC) ?: $gbTemporal) : $gbTemporal, hex2bin($sal), $it, 64, false);
                                $us[$pos]['debeCambiar'] = true;
                                $gbMsg = 'Contraseña temporal de «' . ($us[$pos]['usuario'] ?? '') . '». Dásela por un canal seguro: al entrar, el sistema le pide cambiarla.';
                            } else { $gbMsg = 'Usuario «' . ($us[$pos]['usuario'] ?? '') . '» desbloqueado.'; }
                            $r['datos']['gastrobar-pos-usuarios'] = json_encode($us, JSON_UNESCAPED_UNICODE);
                            $cambia = true; $sube = true;
                        }
                    } else { $gbErr = 'Acción no válida.'; }
                    if ($cambia && !$gbErr) {
                        if ($sube) { $r['version'] = (int)($r['version'] ?? 0) + 1; $r['fecha'] = gmdate('c'); }
                        $r['bitacora_admin'][] = ['fecha' => gmdate('c'), 'op' => $op, 'ip' => (string)($_SERVER['REMOTE_ADDR'] ?? '')];
                        $r['bitacora_admin'] = array_slice($r['bitacora_admin'], -100);
                        if (!$gbGuardar($f, $r)) { $gbErr = 'No se pudo guardar.'; $gbMsg = ''; $gbTemporal = null; }
                    }
                }
            }
        }

        /* ---------- Listado ---------- */
        $filas = [];
        if ($gbDir) foreach ((array)@scandir($gbDir) as $fn) {
            if (!preg_match('/^([a-f0-9]{32})\.json$/', $fn, $mm)) continue;
            $r = json_decode((string)@file_get_contents($gbDir . '/' . $fn), true); if (!is_array($r)) continue;
            $us = json_decode($r['datos']['gastrobar-pos-usuarios'] ?? '[]', true); $us = is_array($us) ? $us : [];
            $cfgN = json_decode($r['datos']['gastrobar-pos-config'] ?? '{}', true);
            $c = $r['cuenta'] ?? null; $v = $gbVence($r);
            $estado = !is_array($c) ? 'Sin plan (anterior al registro)' : ($v && time() > $v ? 'Vencido' : (((int)($c['pagado_hasta'] ?? 0)) >= time() ? 'Activo (pagado)' : 'En prueba'));
            $filas[] = ['id' => $mm[1], 'r' => $r, 'us' => $us, 'c' => $c, 'v' => $v, 'estado' => $estado,
                        'nombre' => is_array($c) && !empty($c['nombre']) ? $c['nombre'] : (is_array($cfgN) ? ($cfgN['emisor']['nombreComercial'] ?? '') : ''),
                        'orden' => is_array($c) ? (int)($c['creado'] ?? 0) : 0];
        }
        usort($filas, fn($a, $b) => $b['orden'] <=> $a['orden']);
        $q = mb_strtolower(trim((string)($_GET['q'] ?? '')));
        if ($q !== '') $filas = array_values(array_filter($filas, function ($x) use ($q) {
            $t = mb_strtolower($x['nombre'] . ' ' . ($x['r']['negocio'] ?? '') . ' ' . ($x['c']['correo'] ?? '') . ' ' . implode(' ', array_map(fn($u) => ($u['usuario'] ?? '') . ' ' . ($u['correo'] ?? ''), $x['us'])));
            return strpos($t, $q) !== false;
        }));

        header('Content-Type: text/html; charset=utf-8');
        ?><!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>Gastrobar POS · Superadministrador</title><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>
*{box-sizing:border-box}body{margin:0;background:#F4F6F9;color:#0F1B2D;font:15px/1.5 Inter,system-ui,Arial,sans-serif}
header{background:#0B2545;color:#fff;padding:14px 20px;display:flex;gap:16px;align-items:center;flex-wrap:wrap}header h1{font-size:18px;margin:0}header a{color:#C9D6EA}
main{max-width:1200px;margin:0 auto;padding:18px}
.aviso{padding:12px 14px;border-radius:10px;margin-bottom:14px;font-weight:600}.ok{background:#E3F6EE;color:#0B6B4A}.mal{background:#FCE8EB;color:#9B1C2E}
.temp{font:700 22px/1.3 ui-monospace,Consolas,monospace;background:#fff;border:2px dashed #1F6FEB;padding:10px 14px;border-radius:10px;display:inline-block;margin-top:8px;user-select:all}
.buscar{display:flex;gap:8px;margin-bottom:14px}.buscar input{flex:1;padding:10px 12px;border:1px solid #C9D2E0;border-radius:8px;font:inherit}
.n{background:#fff;border:1px solid #DDE3EC;border-radius:14px;padding:16px;margin-bottom:14px}
.n h2{font-size:17px;margin:0 0 4px}.meta{color:#566175;font-size:13px}.chip{display:inline-block;padding:2px 10px;border-radius:999px;font-size:12px;font-weight:700;margin-left:6px}
.c-prueba{background:#FFF4D6;color:#7A5200}.c-activo{background:#E3F6EE;color:#0B6B4A}.c-vencido{background:#FCE8EB;color:#9B1C2E}.c-anterior{background:#E6EFFD;color:#1859C4}
.acciones{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}.acciones form{display:flex;gap:6px;align-items:center;margin:0}
button,select,input[type=number],input[type=text]{font:inherit;padding:7px 10px;border-radius:8px;border:1px solid #C9D2E0;background:#fff}
button{cursor:pointer;font-weight:600}button.p{background:#1F6FEB;color:#fff;border-color:#1F6FEB}button.r{color:#9B1C2E;border-color:#E3A3AD}
table{width:100%;border-collapse:collapse;margin-top:10px;font-size:14px}th,td{text-align:left;padding:6px 8px;border-bottom:1px solid #EEF1F6;vertical-align:middle}th{color:#566175;font-weight:600;font-size:12px;text-transform:uppercase}
details summary{cursor:pointer;font-weight:600;margin-top:10px}
</style></head><body>
<header><h1>Gastrobar POS · Superadministrador</h1><span><?= count($filas) ?> negocio(s)</span><a href="/admin/">Volver al panel</a><a href="/admin/?salir=1">Cerrar sesión</a></header>
<main>
<?php if (!$gbDir): ?><div class="aviso mal">No se encontró la carpeta de datos del Gastrobar en el servidor.</div><?php endif; ?>
<?php if ($gbErr): ?><div class="aviso mal"><?= $h($gbErr) ?></div><?php endif; ?>
<?php if ($gbMsg): ?><div class="aviso ok"><?= $h($gbMsg) ?><?php if ($gbTemporal): ?><br><span class="temp"><?= $h($gbTemporal) ?></span><?php endif; ?></div><?php endif; ?>
<?php $gbPanelListo = $gbDir && is_file($gbDir . '/panel.json') && !empty((json_decode((string)@file_get_contents($gbDir . '/panel.json'), true) ?: [])['hash']); ?>
<section class="n" style="border-color:#1F6FEB">
  <h2>Panel de Gastrobar POS System <span class="chip <?= $gbPanelListo ? 'c-activo' : 'c-prueba' ?>"><?= $gbPanelListo ? 'Con clave' : 'Sin clave' ?></span></h2>
  <div class="meta">El panel completo (resumen, negocios, pagos y seguimiento) está en <a href="/gastrobarpossystem/panel" target="_blank" rel="noopener">/gastrobarpossystem/panel</a> y tiene su propia clave. Aquí la creas o la cambias; al cambiarla se cierran las sesiones abiertas del panel.</div>
  <form method="post" class="acciones" autocomplete="off"><input type="hidden" name="op" value="panel_clave"><input type="password" name="clave1" placeholder="Clave nueva del panel (12 o más)" minlength="12" required autocomplete="new-password"><input type="password" name="clave2" placeholder="Repite la clave" minlength="12" required autocomplete="new-password"><button class="p"><?= $gbPanelListo ? 'Cambiar clave' : 'Crear clave' ?></button></form>
</section>
<form class="buscar" method="get"><input type="hidden" name="gastrobar" value="1"><input type="search" name="q" value="<?= $h($_GET['q'] ?? '') ?>" placeholder="Buscar por negocio, correo o usuario"><button>Buscar</button></form>
<?php foreach ($filas as $x): $r = $x['r']; $c = $x['c']; $cls = !is_array($c) ? 'c-anterior' : ($x['estado'] === 'Vencido' ? 'c-vencido' : ($x['estado'] === 'En prueba' ? 'c-prueba' : 'c-activo')); ?>
<section class="n">
  <h2><?= $h($x['nombre'] ?: '(sin nombre)') ?><span class="chip <?= $cls ?>"><?= $h($x['estado']) ?></span><?php if (is_array($c)): ?><span class="chip c-anterior">Plan <?= $h($gbPlanes[$c['plan'] ?? 'esencial'] ?? '') ?></span><?php endif; ?></h2>
  <div class="meta">Negocio: <b><?= $h($r['negocio'] ?? '') ?></b> · Correo: <?= $h($c['correo'] ?? '—') ?> · Creado: <?= $fecha($c['creado'] ?? 0) ?> · Vence: <?= $x['v'] ? $fecha($x['v']) : 'sin vencimiento' ?> · Última sincronización: <?= $h($r['fecha'] ?? '') ?> · Dispositivos con sesión: <?= count($r['tokens'] ?? []) ?><?php if (!empty($r['aceptacion']['fecha'])): ?> · Aceptó términos (v<?= $h($r['aceptacion']['terminos']) ?>) y política (v<?= $h($r['aceptacion']['privacidad']) ?>) el <?= $h($r['aceptacion']['fecha']) ?> desde IP <?= $h($r['aceptacion']['ip']) ?><?php endif; ?></div>
  <div class="acciones">
    <?php if (is_array($c)): ?>
    <form method="post"><input type="hidden" name="id" value="<?= $x['id'] ?>"><input type="hidden" name="op" value="pagar"><input type="number" name="dias" value="30" min="1" max="400" style="width:80px" aria-label="Días"><input type="text" name="nota" placeholder="Nota del pago (opcional)" maxlength="120"><button class="p">Registrar pago</button></form>
    <form method="post"><input type="hidden" name="id" value="<?= $x['id'] ?>"><input type="hidden" name="op" value="prueba"><button>+5 días de prueba</button></form>
    <form method="post"><input type="hidden" name="id" value="<?= $x['id'] ?>"><input type="hidden" name="op" value="plan"><select name="plan"><?php foreach ($gbPlanes as $k => $n): ?><option value="<?= $k ?>"<?= is_array($c) && ($c['plan'] ?? '') === $k ? ' selected' : '' ?>><?= $n ?></option><?php endforeach; ?></select><button>Cambiar plan</button></form>
    <?php else: ?><span class="meta">Negocio anterior al registro: no tiene plan ni vencimiento.</span><?php endif; ?>
    <form method="post"><input type="hidden" name="id" value="<?= $x['id'] ?>"><input type="hidden" name="op" value="copia"><button>Descargar copia</button></form>
    <form method="post" onsubmit="return confirm('¿Cerrar la sesión de todos los dispositivos de este negocio?')"><input type="hidden" name="id" value="<?= $x['id'] ?>"><input type="hidden" name="op" value="sesiones"><button>Cerrar sesiones</button></form>
    <?php if (is_array($c)): ?><form method="post" onsubmit="return confirm('¿Suspender el acceso de este negocio? Los datos se conservan.')"><input type="hidden" name="id" value="<?= $x['id'] ?>"><input type="hidden" name="op" value="suspender"><button class="r">Suspender</button></form><?php endif; ?>
    <form method="post" onsubmit="var v=prompt('Para eliminar este negocio escribe su nombre exacto: <?= $h($r['negocio'] ?? '') ?>');if(!v)return false;this.confirmar.value=v;return true;"><input type="hidden" name="id" value="<?= $x['id'] ?>"><input type="hidden" name="op" value="eliminar"><input type="hidden" name="confirmar" value=""><button class="r">Eliminar negocio</button></form>
  </div>
  <details><summary>Usuarios (<?= count($x['us']) ?>): rescatar a quien olvidó su contraseña o quedó bloqueado</summary>
  <table><tr><th>Nombre</th><th>Usuario</th><th>Correo</th><th>Rol</th><th>Estado</th><th></th></tr>
  <?php foreach ($x['us'] as $u): $bloq = !empty($u['bloqueadoHasta']) && ($u['bloqueadoHasta'] / 1000) > time(); ?>
  <tr><td><?= $h($u['nombre'] ?? '') ?></td><td><?= $h($u['usuario'] ?? '') ?></td><td><?= $h($u['correo'] ?? '') ?></td><td><?= !empty($u['esPrincipal']) ? 'Administrador principal' : $h($u['rol'] ?? 'Usuario') ?></td>
    <td><?= empty($u['activo']) ? 'Inactivo' : ($bloq ? 'Bloqueado' : 'Activo') ?></td>
    <td style="white-space:nowrap"><form method="post" style="display:inline" onsubmit="return confirm('¿Crear una contraseña temporal para este usuario?')"><input type="hidden" name="id" value="<?= $x['id'] ?>"><input type="hidden" name="op" value="clave"><input type="hidden" name="usuario" value="<?= (int)($u['id'] ?? 0) ?>"><button>Contraseña temporal</button></form>
    <form method="post" style="display:inline"><input type="hidden" name="id" value="<?= $x['id'] ?>"><input type="hidden" name="op" value="desbloquear"><input type="hidden" name="usuario" value="<?= (int)($u['id'] ?? 0) ?>"><button>Desbloquear</button></form></td></tr>
  <?php endforeach; ?>
  </table></details>
</section>
<?php endforeach; ?>
<?php if (!$filas && $gbDir): ?><p>No hay negocios<?= $q !== '' ? ' con esa búsqueda' : '' ?>.</p><?php endif; ?>
</main></body></html><?php
        exit;
    }

    $html = (string)@file_get_contents(ce_dir() . '/cartilla.html');
    $m = '<script>/*<<ACCESS>>*/'; $i = strpos($html, $m); $j = $i === false ? false : strpos($html, '</script>', $i);
    $js = ($i === false || $j === false) ? '' : substr($html, $i + 8, $j - $i - 8);   // solo el modulo del panel, nunca las lecciones
    $pa = strpos((string)$html, '<script type="application/json" id="pub-data">'); $pb = $pa === false ? false : strpos($html, '</script>', $pa);
    $pub = ($pa === false || $pb === false) ? '' : substr($html, $pa, $pb + 9 - $pa);   // datos de Publicidad (solo administradora)
    unset($html);
    $shim = (string)@file_get_contents(__DIR__ . '/../acceso/shim.js');
    header('Content-Type: text/html; charset=utf-8');
    if (function_exists('ob_gzhandler') && !ini_get('zlib.output_compression')) ob_start('ob_gzhandler');
    echo '<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Administración | Concursos del Estado</title><link rel="icon" href="/favicon.svg" type="image/svg+xml">'
       . '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Outfit:wght@700;800&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">'
       . '<style>html,body{margin:0;background:#F4F6FB;font-family:Inter,system-ui,Arial,sans-serif;color:#1A2236}</style></head><body>';
    if ($js === '') {
        echo '<p style="padding:24px">La cartilla todavia no se ha actualizado en el servidor. Espera unos minutos y recarga esta pagina. <a href="/admin/?salir=1">Cerrar sesion</a></p>';
    } else {
        echo $pub . '<script>window.__CE=' . json_encode(['ok' => true, 'admin' => true, 'c' => 'ambos']) . ';</script><script>' . $shim . '</script><script>' . $js . '</script>'
           . '<script>if(window.ACCESS&&ACCESS.adminPage){ACCESS.adminPage();}else{document.body.innerHTML=\'<p style="padding:24px">El panel nuevo se esta instalando. Espera unos minutos y recarga. <a href="/admin/?salir=1">Cerrar sesion</a></p>\';}</script>';
    }
    echo '</body></html>';
    exit;
}
?><!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Administración | Concursos del Estado</title>
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:wght@700&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light;--bg:#F2F4F8;--surface:#fff;--ink:#0E1A33;--muted:#53607A;--line:#D5DBE7;--hero:#0E1830;--bad:#B3261E}
@media (prefers-color-scheme:dark){:root{--bg:#0B1226;--surface:#131C36;--ink:#E9EDF7;--muted:#9AA6C1;--line:#26325A;--bad:#FF8E85;color-scheme:dark}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:400 1.05rem/1.6 Inter,system-ui,sans-serif;min-height:100vh;display:grid;place-items:center;padding:16px}
.card{width:100%;max-width:26rem;background:var(--surface);border:1.5px solid var(--line);border-radius:20px;padding:1.5rem}
h1{font:700 1.8rem/1.1 "Source Serif 4",Georgia,serif,system-ui,sans-serif;margin:.2rem 0 .6rem}p{color:var(--muted)}
input{width:100%;font:inherit;padding:.85rem 1rem;border:2px solid var(--ink);border-radius:12px;background:var(--bg);color:var(--ink);margin:.6rem 0}
.btn{display:block;width:100%;text-align:center;text-decoration:none;font:600 1rem Inter,system-ui,sans-serif;box-shadow:0 3px 0 rgba(0,0,0,.28);border:0;border-radius:999px;padding:.95rem;background:var(--hero);color:#fff;cursor:pointer;margin-top:.6rem}
.btn.alt{background:transparent;color:var(--ink);border:2px solid var(--ink)}
.lgo{display:inline-flex;align-items:center;gap:.6rem;font:700 1.05rem/1 "Source Serif 4",Georgia,serif;color:var(--ink);margin-bottom:.6rem}.lgo .lgm{border:1px solid var(--line)}.lgm{display:inline-grid;place-items:center;background:#fff;border-radius:9px;padding:4px;line-height:0;flex:none}.err{color:var(--bad);font-weight:600;min-height:1.4em}
</style></head><body><div class="card">
<div class="lgo"><span class="lgm"><svg viewBox="0 0 64 60" width="30" height="28" aria-hidden="true" focusable="false"><path d="M3 25 32 6l29 19v4H3z" fill="#1E5AA8"/><circle cx="23" cy="19" r="3.6" fill="#E8B04B"/><rect x="8" y="32" width="7" height="21" fill="#1E5AA8"/><rect x="19" y="32" width="7" height="21" fill="#1E5AA8"/><rect x="3" y="54" width="46" height="4" rx="1" fill="#1E5AA8"/><rect x="30" y="26" width="17" height="24" rx="2" fill="#fff" stroke="#1E5AA8" stroke-width="1.6"/><path d="M34 33h9M34 38h9M34 43h6" stroke="#1E5AA8" stroke-width="2.2" stroke-linecap="round"/><circle cx="47" cy="46" r="11" fill="#0E8A8C" stroke="#fff" stroke-width="2"/><path d="M41.5 46.5l4 4 7.5-8" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></span><span>Concursos del Estado</span></div>
<h1>Administración</h1>
<?php if (!empty($setup)): ?>
  <p>Primera vez: crea tu contraseña de administradora. Necesitas el código de instalación que está en el archivo LEEME-ACCESO.txt.</p>
  <form method="post" autocomplete="off">
    <input name="s" placeholder="Código de instalación" required autofocus>
    <input type="password" name="p" placeholder="Contraseña nueva (mínimo 10 caracteres)" required>
    <input type="password" name="p2" placeholder="Repite la contraseña" required>
    <label class="ver"><input type="checkbox" data-ver="p,p2"> 👁 Mostrar contraseñas</label>
    <div class="err"><?= htmlspecialchars($msg) ?></div>
    <button class="btn" type="submit">Guardar y entrar</button>
  </form>
<?php elseif ($isAdmin): ?>
  <p>Ya iniciaste sesión como administradora.</p>
  <a class="btn" href="/acceso/">Abrir la cartilla y el panel de códigos</a>
  <a class="btn alt" href="/admin/?salir=1">Cerrar sesión</a>
<?php else: ?>
  <p>Escribe tu contraseña para abrir el panel de administración.</p>
  <form method="post" autocomplete="off">
    <input type="password" name="p" placeholder="Contraseña" required autofocus>
    <label class="ver"><input type="checkbox" data-ver="p"> 👁 Mostrar contraseña</label>
    <div class="err"><?= htmlspecialchars($msg) ?></div>
    <button class="btn" type="submit">Entrar</button>
  </form>
  <?php $gid = function_exists('goo_id') ? goo_id() : ''; if ($gid): ?>
  <div style="display:flex;align-items:center;gap:10px;margin:.9rem 0 .6rem;color:var(--muted);font-size:.9rem"><span style="flex:1;height:1px;background:var(--line)"></span>o<span style="flex:1;height:1px;background:var(--line)"></span></div>
  <div id="gbtn" style="display:flex;justify-content:center;min-height:44px"></div>
  <div id="gmsg" role="alert" style="min-height:1.4em;font-weight:600;color:var(--bad);font-size:.92rem;text-align:center;margin-top:.4rem"></div>
  <script>
  function gcb(r){var g=document.getElementById("gmsg");g.textContent="Verificando…";g.style.color="var(--muted)";
   fetch("/acceso/api.php",{method:"POST",credentials:"same-origin",headers:{"Content-Type":"application/json"},body:JSON.stringify({op:"login_google",credential:r.credential})})
   .then(function(x){return x.json().catch(function(){return {ok:false};});})
   .then(function(j){if(j.ok&&j.rol==="admin"){g.textContent="Entrando…";location.href="/admin/";return;}
    g.style.color="var(--bad)";g.textContent=j.ok?"Ese correo no es de administrador. Entra por /acceso/.":j.why==="bloqueado"?"Demasiados intentos. Espera unos minutos.":j.why==="sin_codigo"?"Ese correo no es de administrador.":"No se pudo verificar con Google.";})
   .catch(function(){g.style.color="var(--bad)";g.textContent="Sin conexión. Inténtalo de nuevo.";});}
  function gini(){google.accounts.id.initialize({client_id:<?= json_encode($gid) ?>,callback:gcb,auto_select:false});google.accounts.id.renderButton(document.getElementById("gbtn"),{theme:"outline",size:"large",text:"signin_with",locale:"es",width:280});}
  </script><script src="https://accounts.google.com/gsi/client" async defer onload="gini()"></script>
  <?php endif; ?>
<?php endif; ?>
</div><style>.ver{display:flex;align-items:center;gap:10px;font-size:.92rem;font-weight:600;cursor:pointer;margin:8px 0;min-height:44px}.ver input{width:20px;height:20px;margin:0;flex:none}</style><script>document.querySelectorAll("[data-ver]").forEach(function(c){c.onchange=function(){var f=c.closest("form");c.dataset.ver.split(",").forEach(function(n){var e=f&&f.querySelector("[name="+n+"]");if(e)e.type=c.checked?"text":"password"})}});</script>
</body></html>
