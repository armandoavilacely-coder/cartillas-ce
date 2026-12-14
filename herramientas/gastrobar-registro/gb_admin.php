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
