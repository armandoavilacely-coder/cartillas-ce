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
