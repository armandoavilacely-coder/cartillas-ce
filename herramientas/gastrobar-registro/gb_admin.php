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
                $gbMsg = 'Clave del panel guardada. Se cerraron las sesiones abiertas del panel. Entra en /guias/gastrobar-panel';
            }
        }

        $filas = [];
        header('Content-Type: text/html; charset=utf-8');
        ?><!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>Gastrobar POS · Clave del panel</title><link rel="icon" href="/favicon.svg" type="image/svg+xml">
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
<header><h1>Gastrobar POS · Clave del panel</h1><a href="/admin/">Volver al panel</a><a href="/admin/?salir=1">Cerrar sesión</a></header>
<main>
<?php if (!$gbDir): ?><div class="aviso mal">No se encontró la carpeta de datos del Gastrobar en el servidor.</div><?php endif; ?>
<?php if ($gbErr): ?><div class="aviso mal"><?= $h($gbErr) ?></div><?php endif; ?>
<?php if ($gbMsg): ?><div class="aviso ok"><?= $h($gbMsg) ?><?php if ($gbTemporal): ?><br><span class="temp"><?= $h($gbTemporal) ?></span><?php endif; ?></div><?php endif; ?>
<?php $gbPanelListo = $gbDir && is_file($gbDir . '/panel.json') && !empty((json_decode((string)@file_get_contents($gbDir . '/panel.json'), true) ?: [])['hash']); ?>
<section class="n" style="border-color:#1F6FEB">
  <h2>Panel de Gastrobar POS System <span class="chip <?= $gbPanelListo ? 'c-activo' : 'c-prueba' ?>"><?= $gbPanelListo ? 'Con clave' : 'Sin clave' ?></span></h2>
  <div class="meta">El panel completo (resumen, negocios, pagos y seguimiento) está en <a href="/guias/gastrobar-panel" target="_blank" rel="noopener">/guias/gastrobar-panel</a> y tiene su propia clave. Aquí la creas o la cambias; al cambiarla se cierran las sesiones abiertas del panel.</div>
  <form method="post" class="acciones" autocomplete="off"><input type="hidden" name="op" value="panel_clave"><input type="password" name="clave1" placeholder="Clave nueva del panel (12 o más)" minlength="12" required autocomplete="new-password"><input type="password" name="clave2" placeholder="Repite la clave" minlength="12" required autocomplete="new-password"><button class="p"><?= $gbPanelListo ? 'Cambiar clave' : 'Crear clave' ?></button></form>
</section>
<p class="meta" style="margin-top:12px">Los negocios, pagos, planes, rescate de usuarios y seguimiento se manejan en el panel. Esta página solo sirve para crear o recuperar la clave del panel.</p>
</main></body></html><?php
        exit;
    }
