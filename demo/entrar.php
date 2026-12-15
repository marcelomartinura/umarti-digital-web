<?php
// Link personal de acceso a la demo (lo recibe el visitante cuando Marcelo lo autoriza).
// Valida el token, deja la cookie firmada y lleva a la demo del país autorizado.
require __DIR__ . '/lib.php';

$d = demo_verificar((string)($_GET['t'] ?? ''), 'acc', $motivo);
if ($d === null || !demo_poner_cookie((string)($d['e'] ?? ''))) {
    if ($d !== null) $motivo = 'secreto';
    header('Cache-Control: no-store');
    header('Location: /demo/?acceso=' . ($motivo === 'vencido' ? 'vencido' : 'invalido') . '#acceso', true, 302);
    exit;
}
$pais = $d['p'] ?? 'latam';
if (!isset(DEMO_PAISES[$pais])) $pais = 'latam';
header('Cache-Control: no-store');
header('Referrer-Policy: no-referrer');
header('Location: /demo/dental/?pais=' . $pais, true, 302);
