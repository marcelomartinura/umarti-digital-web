<?php
// Funciones del acceso a la demo de Umarti Ecosistema Digital: secreto, tokens firmados y correo.
// La usan contact.php y demo/{autorizar,entrar,ver}.php. No se abre directo (ver .htaccess).
if (realpath($_SERVER['SCRIPT_FILENAME'] ?? '') === __FILE__) { http_response_code(404); exit; }

const DEMO_REMITENTE = 'no-responder@umartidigital.com';
const DEMO_RESPONDER = 'hola@umartidigital.com';
const DEMO_PAISES = ['mx' => 'México', 'ar' => 'Argentina', 'latam' => 'Otro país'];
const DEMO_COOKIE = 'umarti_demo';
const DEMO_DIAS_AUTORIZAR = 14;   // link "Autorizar acceso" del correo a hola@
const DEMO_DIAS_LINK = 30;        // link personal que recibe el visitante
const DEMO_DIAS_COOKIE = 90;      // cookie firmada que abre /demo/dental/

// Archivo del secreto: fuera de public_html (al lado de umarti-leads-demo-fallidos.log).
function demo_ruta_privada($archivo) {
    return dirname(__DIR__, 2) . '/' . $archivo;
}

// Secreto HMAC. Se genera en el primer uso (32 bytes aleatorios, permisos 0600).
// Si no se puede leer ni crear, devuelve null y nadie obtiene acceso (falla cerrado).
function demo_secreto() {
    static $s = null;
    if ($s !== null) return $s ?: null;
    $ruta = demo_ruta_privada('umarti-demo-secreto.key');
    $leer = function () use ($ruta) {
        if (!is_file($ruta)) return '';
        $v = @file_get_contents($ruta);
        return ($v !== false && strlen($v) >= 32) ? $v : '';
    };
    $s = $leer();
    if ($s === '' && !file_exists($ruta)) {
        $f = @fopen($ruta, 'x');   // 'x': si otro pedido lo creó al mismo tiempo, falla y se relee
        if ($f) {
            @chmod($ruta, 0600);
            fwrite($f, bin2hex(random_bytes(32)));
            fclose($f);
        }
        clearstatcache();
        $s = $leer();
    }
    if ($s === '') {
        error_log('umarti: demo sin secreto HMAC; no se pudo leer ni crear ' . $ruta . ' (acceso a la demo cerrado)');
        $s = false;
        return null;
    }
    return $s;
}

function demo_b64($bin) { return rtrim(strtr(base64_encode($bin), '+/', '-_'), '='); }
function demo_unb64($txt) { return base64_decode(strtr($txt, '-_', '+/'), true); }

// Token firmado: base64url(JSON) . "." . base64url(HMAC-SHA256). "k" separa los usos
// (aut = autorizar, acc = link personal, ck = cookie) para que uno no sirva por otro.
function demo_firmar($tipo, array $datos, $dias) {
    $sec = demo_secreto();
    if ($sec === null) return null;
    $datos = ['k' => $tipo] + $datos + ['x' => time() + $dias * 86400];
    $p = demo_b64(json_encode($datos, JSON_UNESCAPED_UNICODE));
    return $p . '.' . demo_b64(hash_hmac('sha256', $tipo . '|' . $p, $sec, true));
}

// Devuelve los datos si la firma es válida, del tipo pedido y no venció; si no, null.
// $motivo queda en 'firma', 'vencido' o 'secreto' para mostrar un mensaje claro.
function demo_verificar($token, $tipo, &$motivo = null) {
    $motivo = 'firma';
    if (!is_string($token) || strlen($token) > 2000 || substr_count($token, '.') !== 1) return null;
    $sec = demo_secreto();
    if ($sec === null) { $motivo = 'secreto'; return null; }
    [$p, $f] = explode('.', $token);
    $esperada = demo_b64(hash_hmac('sha256', $tipo . '|' . $p, $sec, true));
    if (!hash_equals($esperada, $f)) return null;
    $json = demo_unb64($p);
    $d = $json === false ? null : json_decode($json, true);
    if (!is_array($d) || ($d['k'] ?? '') !== $tipo || !is_int($d['x'] ?? null)) return null;
    if ($d['x'] < time()) { $motivo = 'vencido'; return null; }
    $motivo = '';
    return $d;
}

// La cookie firmada que abre la demo (HMAC del email y el vencimiento).
function demo_cookie_valida() {
    return demo_verificar($_COOKIE[DEMO_COOKIE] ?? '', 'ck') !== null;
}

function demo_poner_cookie($email) {
    $v = demo_firmar('ck', ['e' => $email], DEMO_DIAS_COOKIE);
    if ($v === null) return false;
    // Sin HttpOnly: el chequeo de respaldo en JS de las páginas solo mira si existe.
    return setcookie(DEMO_COOKIE, $v, ['expires' => time() + DEMO_DIAS_COOKIE * 86400, 'path' => '/demo/',
                                       'secure' => true, 'samesite' => 'Lax']);
}

function demo_borrar_cookie() {
    setcookie(DEMO_COOKIE, '', ['expires' => time() - 3600, 'path' => '/demo/', 'secure' => true, 'samesite' => 'Lax']);
}

// Base de los links de los correos: el dominio del sitio (o el temporal de Hostinger);
// nunca un Host arbitrario del pedido.
function demo_base() {
    $h = strtolower($_SERVER['HTTP_HOST'] ?? '');
    if (preg_match('/^([a-z0-9-]+\.)*(umartidigital\.com|hostingersite\.com)$/', $h)) return 'https://' . $h;
    if (preg_match('/^(127\.0\.0\.1|localhost)(:\d+)?$/', $h)) return 'http://' . $h;   // pruebas locales
    return 'https://www.umartidigital.com';
}

function demo_mail($para, $asunto, $cuerpo, $responderA) {
    $cab = "From: Umarti Digital <" . DEMO_REMITENTE . ">\r\n"
         . "Reply-To: $responderA\r\n"
         . "Content-Type: text/plain; charset=UTF-8\r\n";
    return @mail($para, '=?UTF-8?B?' . base64_encode($asunto) . '?=', $cuerpo, $cab);
}

function demo_e($v) { return htmlspecialchars((string)$v, ENT_QUOTES, 'UTF-8'); }

// Página simple con la estética del sitio, para autorizar.php y entrar.php.
function demo_pagina($titulo, $html) {
    header('Content-Type: text/html; charset=UTF-8');
    header('X-Robots-Tag: noindex, nofollow');
    header('Cache-Control: private, no-store');
    header('Referrer-Policy: no-referrer');
    echo '<!doctype html><html lang="es"><head><meta charset="utf-8">'
       . '<meta name="viewport" content="width=device-width, initial-scale=1">'
       . '<meta name="robots" content="noindex, nofollow"><title>' . demo_e($titulo) . ' | Umarti Digital</title>'
       . '<link rel="stylesheet" href="/assets/css/styles.css"><link rel="icon" href="/favicon.png">'
       . '</head><body class="page-inner"><main class="demo-admin"><div class="demo-admin__card">'
       . '<p class="eyebrow eyebrow--dark">Umarti Ecosistema Digital · demo</p>'
       . $html . '</div></main></body></html>';
    exit;
}
