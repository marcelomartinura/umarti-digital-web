<?php
// Sirve las páginas de /demo/dental/ solo con la cookie firmada (ver .htaccess, bloque 7).
// La URL del navegador sigue siendo /demo/dental/..., así que los assets relativos cargan igual.
require __DIR__ . '/lib.php';

$paginas = ['' => 'index.html', 'index' => 'index.html', 'panel' => 'panel.html', 'precios' => 'precios.html'];
$p = (string)($_GET['p'] ?? '');
if (!isset($paginas[$p])) $p = '';

header('X-Robots-Tag: noindex, nofollow');
header('Cache-Control: private, no-store');

if (!demo_cookie_valida()) {
    if (isset($_COOKIE[DEMO_COOKIE])) demo_borrar_cookie();
    $pais = $_GET['pais'] ?? '';
    $ir = ['' => '', 'index' => '', 'panel' => 'panel', 'precios' => 'precios'][$p];
    $q = array_filter(['ir' => $ir, 'pais' => isset(DEMO_PAISES[$pais]) ? $pais : '']);
    header('Location: /demo/' . ($q ? '?' . http_build_query($q) : ''), true, 302);
    exit;
}
header('Content-Type: text/html; charset=UTF-8');
readfile(__DIR__ . '/dental/' . $paginas[$p]);
