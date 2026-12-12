<?php
// Recibe los formularios del sitio y los envía por correo al estudio.
header('Content-Type: application/json; charset=utf-8');
$cfg = require __DIR__ . '/config.php';

function salir($ok, $error = '') { echo json_encode($ok ? ['ok' => true] : ['ok' => false, 'error' => $error]); exit; }
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); salir(false, 'Método no permitido.'); }
if (!empty($_POST['sitio_web'])) salir(true); // trampa para robots

$campos = ['tipo','nombre','email','telefono','rubro','consulta','horario','empresa','formato','mensaje'];
$d = [];
foreach ($campos as $c) { $d[$c] = trim(substr(strip_tags($_POST[$c] ?? ''), 0, 2000)); }
if ($d['nombre'] === '' || !filter_var($d['email'], FILTER_VALIDATE_EMAIL)) salir(false, 'Revisá tu nombre y tu correo.');
if (empty($_POST['acepto'])) salir(false, 'Necesitamos tu conformidad para usar tus datos.');
if (empty($cfg['destino'])) salir(false, 'El formulario todavía no está activo. Escribinos por los otros canales del estudio.');

$tipos = ['contacto' => 'Nueva consulta', 'cursos' => 'Aviso de cursos', 'publicidad' => 'Consulta de publicidad'];
$asunto = ($tipos[$d['tipo']] ?? 'Nuevo mensaje') . ' desde el sitio: ' . $d['nombre'];
$cuerpo = '';
foreach ($d as $k => $v) { if ($v !== '' && $k !== 'tipo') $cuerpo .= ucfirst($k) . ': ' . $v . "\n"; }
$cab = 'From: ' . $cfg['remitente'] . "\r\n" . 'Reply-To: ' . $d['email'] . "\r\n" . "Content-Type: text/plain; charset=utf-8\r\n";
$ok = mail($cfg['destino'], '=?UTF-8?B?' . base64_encode($asunto) . '?=', $cuerpo, $cab);
if (!$ok) salir(false, 'No pudimos enviar el mensaje. Probá de nuevo en unos minutos.');

// Confirmación automática al interesado
$conf = "Hola " . $d['nombre'] . ":\n\nRecibimos tu mensaje y te vamos a contactar a la brevedad.\n\n" . $cfg['firma'] . "\n";
@mail($d['email'], '=?UTF-8?B?' . base64_encode('Recibimos tu mensaje') . '?=', $conf, 'From: ' . $cfg['remitente'] . "\r\nContent-Type: text/plain; charset=utf-8\r\n");
salir(true);
