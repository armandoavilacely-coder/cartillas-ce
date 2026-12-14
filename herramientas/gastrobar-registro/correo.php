<?php
// Concursos del Estado - envio de correo. Usa SMTP autenticado (buzon de cPanel) si existe ce_data/smtp.json;
// si no, usa mail() del servidor. Este archivo no se abre desde la web (.htaccess bloquea _*.php).

function ce_smtp_cfg($dir) {
    $f = $dir . '/smtp.json';
    if (!is_file($f)) return null;
    $c = json_decode(@file_get_contents($f), true);
    if (!is_array($c)) return null;
    foreach (['host', 'user', 'pass'] as $k) { if (isset($c[$k]) && is_string($c[$k])) $c[$k] = trim($c[$k]); }
    return (!empty($c['host']) && !empty($c['user']) && isset($c['pass']) && $c['pass'] !== '') ? $c : null;
}

function ce_log($dir, $txt) { @file_put_contents($dir . '/correo.log', date('c') . ' ' . $txt . "\n", FILE_APPEND | LOCK_EX); }

/** Envia un correo. $html y $txt son el cuerpo; $extra son cabeceras adicionales (array 'Nombre' => 'valor').
 *  Devuelve [ok(bool), detalle(string)]. */

/** Correo bonito para "Tu código de acceso": toma los datos del correo sencillo que arma wompi.php y los pone en una plantilla con la marca. Si algo no coincide, se envia el original. */
function ce_plantilla_codigo($html) {
    if (!preg_match('/Hola ([^,<]+),/u', $html, $a) || !preg_match('/\(([^,()]+), plan ([^)]+)\)/u', $html, $b) || !preg_match('/letter-spacing:1px">([^<]+)</u', $html, $c)) return $html;
    $nom = htmlspecialchars(trim(strtok(html_entity_decode($a[1], ENT_QUOTES, 'UTF-8'), ' ')), ENT_QUOTES, 'UTF-8');
    $conc = $b[1]; $plan = $b[2]; $code = $c[1];
    $niv = preg_match('/Nivel de cargo que elegiste: ([^.<]+)\./u', $html, $d) ? $d[1] : '';
    $site = 'https://www.concursosdelestado.com';
    $chip = function ($t) { return '<span style="display:inline-block;background:#E8EEFA;color:#1F5AA8;font-weight:700;font-size:13px;padding:6px 12px;border-radius:999px;margin:0 4px 6px 0">' . $t . '</span>'; };
    $paso = function ($n, $t) { return '<tr><td width="34" valign="top" style="padding:0 0 12px"><div style="width:26px;height:26px;border-radius:13px;background:#0B1B3F;color:#F6C445;font:700 14px/26px Arial,sans-serif;text-align:center">' . $n . '</div></td><td valign="top" style="padding:3px 0 12px;font:15px/1.5 Arial,sans-serif;color:#26324A">' . $t . '</td></tr>'; };
    return '<!doctype html><html><body style="margin:0;padding:0;background:#EEF2F8">'
      . '<div style="display:none;max-height:0;overflow:hidden">Recibimos tu pago. Aquí está tu código de acceso a la cartilla.</div>'
      . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#EEF2F8"><tr><td align="center" style="padding:24px 12px">'
      . '<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="width:100%;max-width:600px;background:#ffffff;border-radius:18px;overflow:hidden;box-shadow:0 6px 24px rgba(11,27,63,.12)">'
      // cabecera con el logo real
      . '<tr><td style="background:#0B1B3F;padding:22px 28px"><table role="presentation" cellpadding="0" cellspacing="0"><tr>'
      . '<td valign="middle" style="padding-right:12px"><img src="' . $site . '/og-logo-firma.png" width="52" height="49" alt="" style="display:block;border:0"></td>'
      . '<td valign="middle" style="font:700 20px/1.1 Georgia,serif;color:#ffffff">Concursos <span style="color:#2DD4BF">del Estado</span></td></tr></table></td></tr>'
      . '<tr><td style="height:5px;background:#F6C445;line-height:5px;font-size:0">&nbsp;</td></tr>'
      // saludo
      . '<tr><td style="padding:30px 32px 6px;font-family:Arial,sans-serif"><div style="font-size:14px;font-weight:700;color:#0E8A8C;letter-spacing:.06em;text-transform:uppercase">✅ Pago recibido</div>'
      . '<h1 style="margin:8px 0 10px;font:700 26px/1.25 Georgia,serif;color:#0B1B3F">¡Gracias, ' . $nom . '!</h1>'
      . '<p style="margin:0 0 4px;font:16px/1.55 Arial,sans-serif;color:#26324A">Tu cartilla ya está lista. Este es tu código de acceso:</p></td></tr>'
      // codigo
      . '<tr><td align="center" style="padding:14px 32px 6px"><table role="presentation" cellpadding="0" cellspacing="0" width="100%"><tr><td align="center" style="background:#FFF8E1;border:2px dashed #F6C445;border-radius:14px;padding:20px 12px">'
      . '<div style="font:700 12px Arial,sans-serif;color:#8A5A00;letter-spacing:.1em;text-transform:uppercase;margin-bottom:6px">Tu código de acceso</div>'
      . '<div style="font:700 30px/1.2 \'Courier New\',monospace;letter-spacing:3px;color:#0B1B3F">' . $code . '</div></td></tr></table></td></tr>'
      . '<tr><td style="padding:12px 32px 0;font-family:Arial,sans-serif">' . $chip(htmlspecialchars($conc)) . $chip('Plan ' . htmlspecialchars($plan)) . ($niv !== '' ? $chip('Nivel: ' . htmlspecialchars($niv)) : '') . '</td></tr>'
      // boton
      . '<tr><td align="center" style="padding:16px 32px 8px"><a href="' . $site . '/acceso" style="display:inline-block;background:#0B7A6C;color:#ffffff;font:700 17px Arial,sans-serif;text-decoration:none;padding:15px 34px;border-radius:12px">Entrar a mi cartilla →</a></td></tr>'
      // pasos
      . '<tr><td style="padding:18px 32px 4px"><div style="font:700 17px Arial,sans-serif;color:#0B1B3F;margin-bottom:10px">Cómo empezar</div><table role="presentation" cellpadding="0" cellspacing="0" width="100%">'
      . $paso(1, 'Toca el botón y escribe tu código. Funciona en <b>un computador y un celular</b>.')
      . $paso(2, 'Entra una vez, toca <b>«🔐 Mi cuenta»</b> y crea una contraseña: así también podrás entrar con tu correo, sin depender del código.')
      . $paso(3, 'Elige tu cargo en el buscador y la cartilla te muestra tus capítulos en orden.')
      . '</table></td></tr>'
      // whatsapp
      . '<tr><td style="padding:6px 32px 26px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td style="background:#F3F6FB;border-radius:12px;padding:16px 18px;font:15px/1.5 Arial,sans-serif;color:#26324A">'
      . '¿Quieres que ajustemos tu cartilla a tu cargo o tienes alguna duda? Escríbenos por WhatsApp al <a href="https://wa.me/573166982472" style="color:#0B7A6C;font-weight:700;text-decoration:none">316 698 2472</a>.</td></tr></table></td></tr>'
      // pie
      . '<tr><td style="background:#0B1B3F;padding:18px 28px;font:13px/1.6 Arial,sans-serif;color:#AEBBD6;text-align:center">Concursos del Estado · Material de estudio independiente y no oficial<br><a href="' . $site . '" style="color:#F6C445;text-decoration:none">www.concursosdelestado.com</a></td></tr>'
      . '</table></td></tr></table></body></html>';
}

function ce_enviar($dir, $to, $asunto, $html, $txt = '', $extra = [], &$traza = null, $adjuntos = []) {
    if ($asunto === 'Tu código de acceso a Concursos del Estado') $html = ce_plantilla_codigo($html);
    $replyTo = 'info@concursosdelestado.com';
    // El remitente es el buzon con el que se inicia sesion en SMTP (Titan exige que coincidan); los clientes responden a info@.
    $cfg0 = ce_smtp_cfg($dir);
    $fromMail = ($cfg0 && strpos((string)$cfg0['user'], '@') !== false) ? (string)$cfg0['user'] : $replyTo;
    $fromName = (string)($extra['X-Nombre-Remitente'] ?? 'Concursos del Estado'); unset($extra['X-Nombre-Remitente']);   // Gastrobar POS System usa su propio nombre de remitente
    if ($txt === '') $txt = trim(html_entity_decode(strip_tags(str_replace(['<br>', '</p>', '</li>', '</h2>'], "\n", $html)), ENT_QUOTES, 'UTF-8'));
    $bd = 'ce' . bin2hex(random_bytes(8));
    $subj = '=?UTF-8?B?' . base64_encode($asunto) . '?=';
    $alt = "--$bd\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n" . chunk_split(base64_encode($txt))
         . "--$bd\r\nContent-Type: text/html; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n" . chunk_split(base64_encode($html)) . "--$bd--\r\n";
    $h = [
        'From' => '=?UTF-8?B?' . base64_encode($fromName) . "?= <$fromMail>",
        'Reply-To' => $replyTo,
        'Date' => date('r'),
        'Message-ID' => '<' . bin2hex(random_bytes(12)) . '@concursosdelestado.com>',
        'MIME-Version' => '1.0',
    ] + $extra;
    $adj = [];
    foreach ($adjuntos as $nombre => $ruta) { if (is_file($ruta) && filesize($ruta) < 8 * 1024 * 1024) $adj[$nombre] = $ruta; }
    if ($adj) {
        $bm = 'cm' . bin2hex(random_bytes(8));
        $h['Content-Type'] = "multipart/mixed; boundary=\"$bm\"";
        $body = "--$bm\r\nContent-Type: multipart/alternative; boundary=\"$bd\"\r\n\r\n" . $alt . "\r\n";
        foreach ($adj as $nombre => $ruta) {
            $body .= "--$bm\r\nContent-Type: application/pdf; name=\"$nombre\"\r\nContent-Transfer-Encoding: base64\r\nContent-Disposition: attachment; filename=\"$nombre\"\r\n\r\n" . chunk_split(base64_encode(file_get_contents($ruta)));
        }
        $body .= "--$bm--\r\n";
    } else {
        $h['Content-Type'] = "multipart/alternative; boundary=\"$bd\"";
        $body = $alt;
    }

    $cfg = ce_smtp_cfg($dir);
    if ($cfg) {
        $r = ce_smtp($cfg, $fromMail, $to, $subj, $h, $body, $traza);
        if ($r[0]) return [true, 'smtp'];
        ce_log($dir, 'smtp FALLO: ' . $r[1] . ' (' . $cfg['host'] . ')');
        // Si el buzon esta en Titan (HostGator) y smtp.json apunta a otro servidor, se reintenta con el de Titan.
        if (stripos((string)$cfg['host'], 'titan.email') === false) {
            $c2 = $cfg; $c2['host'] = 'smtp.titan.email'; $c2['port'] = 465;
            $t2 = [];
            $r2 = ce_smtp($c2, $fromMail, $to, $subj, $h, $body, $t2);
            if ($r2[0]) { ce_log($dir, 'smtp OK con smtp.titan.email: cambia "host" en smtp.json por smtp.titan.email'); $traza = $t2; return [true, 'smtp (titan)']; }
            ce_log($dir, 'smtp titan FALLO: ' . $r2[1]);
        }
        ce_log($dir, 'se intenta con mail()');
    }
    $hs = '';
    foreach ($h as $k => $v) $hs .= "$k: $v\r\n";
    $ok = @mail($to, $subj, $body, rtrim($hs), '-f' . $fromMail);
    return [$ok, $ok ? 'mail()' : 'mail() fallo'];
}

function ce_smtp($cfg, $from, $to, $subj, $h, $body, &$traza) {
    $traza = [];
    $port = (int)($cfg['port'] ?? 465);
    $host = $cfg['host'];
    $pref = $port === 465 ? 'ssl://' : 'tcp://';
    $ctx = stream_context_create(['ssl' => ['verify_peer' => !empty($cfg['verificar_ssl']), 'verify_peer_name' => !empty($cfg['verificar_ssl']), 'allow_self_signed' => true]]);
    $s = @stream_socket_client($pref . $host . ':' . $port, $en, $es, 12, STREAM_CLIENT_CONNECT, $ctx);
    if (!$s) return [false, "no conecta a $host:$port ($es)"];
    stream_set_timeout($s, 15);
    $rd = function () use ($s, &$traza) { $o = ''; while (($l = fgets($s, 1024)) !== false) { $o .= $l; if (strlen($l) < 4 || $l[3] === ' ') break; } $traza[] = 'S: ' . trim($o); return $o; };
    $wr = function ($c, $ocultar = false) use ($s, &$traza) { fwrite($s, $c . "\r\n"); $traza[] = 'C: ' . ($ocultar ? '********' : $c); };
    $esp = function ($o, $cod) { return strpos($o, (string)$cod) === 0; };
    if (!$esp($rd(), 220)) { fclose($s); return [false, 'saludo inválido']; }
    $wr('EHLO concursosdelestado.com'); $o = $rd();
    if ($port !== 465 && stripos($o, 'STARTTLS') !== false) {
        $wr('STARTTLS'); if (!$esp($rd(), 220)) { fclose($s); return [false, 'STARTTLS rechazado']; }
        if (!@stream_socket_enable_crypto($s, true, STREAM_CRYPTO_METHOD_TLS_CLIENT)) { fclose($s); return [false, 'TLS falló']; }
        $wr('EHLO concursosdelestado.com'); $rd();
    }
    // Autenticacion: AUTH LOGIN y, si falla, AUTH PLAIN. Se conserva la respuesta exacta del servidor para el log.
    $ok = false; $det = '';
    $wr('AUTH LOGIN'); $a = $rd();
    if ($esp($a, 334)) {
        $wr(base64_encode($cfg['user']), true); $a = $rd();
        if ($esp($a, 334)) { $wr(base64_encode($cfg['pass']), true); $a = $rd(); $ok = $esp($a, 235); }
    }
    if (!$ok) {
        $det = 'LOGIN: ' . trim($a);
        $wr('AUTH PLAIN ' . base64_encode("\0" . $cfg['user'] . "\0" . $cfg['pass']), true); $a = $rd();
        if ($esp($a, 235)) $ok = true; else $det .= ' | PLAIN: ' . trim($a);
    }
    if (!$ok) { fclose($s); return [false, 'usuario o contraseña SMTP incorrectos (' . $det . ')']; }
    if (!empty($cfg['_solo_login'])) { $wr('QUIT'); fclose($s); return [true, 'login ok']; }
    $wr("MAIL FROM:<$from>"); if (!$esp($rd(), 250)) { fclose($s); return [false, 'MAIL FROM rechazado']; }
    $wr("RCPT TO:<$to>"); $o = $rd(); if (!$esp($o, 250) && !$esp($o, 251)) { fclose($s); return [false, 'destinatario rechazado: ' . trim($o)]; }
    $wr('DATA'); if (!$esp($rd(), 354)) { fclose($s); return [false, 'DATA rechazado']; }
    $msg = "To: <$to>\r\nSubject: $subj\r\n";
    foreach ($h as $k => $v) $msg .= "$k: $v\r\n";
    $msg .= "\r\n" . preg_replace('/^\./m', '..', $body);
    fwrite($s, $msg . "\r\n.\r\n"); $traza[] = 'C: [mensaje ' . strlen($msg) . ' bytes]';
    $o = $rd(); $wr('QUIT'); fclose($s);
    return $esp($o, 250) ? [true, 'ok'] : [false, 'servidor no aceptó el mensaje: ' . trim($o)];
}
