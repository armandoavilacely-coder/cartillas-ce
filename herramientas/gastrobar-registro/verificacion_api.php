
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
