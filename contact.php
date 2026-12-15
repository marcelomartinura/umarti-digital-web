<?php
// Recibe los formularios del sitio (contacto y newsletter del Hub) y los envía por email.
// CONFIGURAR: casilla que recibe los contactos.
const DESTINO   = 'hola@umartidigital.com';
const REMITENTE = 'no-responder@umartidigital.com';

// Página a la que vuelve cada formulario.
const ORIGENES = ['contacto' => '/contacto/', 'hub' => '/hub/',
                  'presencia' => '/presencia-digital/', 'presencia-auto' => '/presencia-digital/automotriz/',
                  'digitalizacion' => '/digitalizacion-optimizada/',
                  'profesionales' => '/profesionales/',
                  'expansion' => '/expansion-latam/',
                  'soluciones' => '/soluciones/',
                  'diag-auto' => '/diagnostico/procesos-comerciales/',
                  'diag-inmo' => '/diagnostico/captacion-inmobiliaria/',
                  'diag-pymes' => '/diagnostico/digitalizacion/',
                  'ecosistema-digital' => '/ecosistema-digital/',
                  'ecosistema-odontologia' => '/ecosistema-digital/odontologia/',
                  'ecosistema-contables' => '/ecosistema-digital/estudios-contables/',
                  'demo-acceso' => '/demo/'];

$origen = $_POST['origen'] ?? 'contacto';
$volverA = ORIGENES[$origen] ?? '/contacto/';

$esDemo = ($_POST['interes'] ?? '') === 'demo-ecosistema';

function volver($ok, $lead = false) {
    global $volverA, $origen, $esDemo;
    $ancla = (strpos($volverA, '/presencia-digital/') === 0 || strpos($volverA, '/ecosistema-digital/') === 0 || $volverA === '/digitalizacion-optimizada/' || $volverA === '/profesionales/') ? '#presupuesto' : (($volverA === '/expansion-latam/' || $volverA === '/soluciones/') ? '#reunion' : (strpos($volverA, '/diagnostico/') === 0 ? '#diagnostico' : ''));
    if ($esDemo) $ancla = '#ejemplo';
    $q = 'enviado=' . ($ok ? '1' : '0') . ($esDemo ? '&form=demo' : '');
    if ($ok && $lead) {
        // Datos para el evento generate_lead de GA4. Solo origen, interés y la página: nada personal.
        $interes = preg_replace('/[^a-z0-9-]/', '', strtolower((string)($_POST['interes'] ?? '')));
        $pagina = $volverA;
        $ref = parse_url($_SERVER['HTTP_REFERER'] ?? '');
        if (!empty($ref['host']) && preg_match('/(^|\.)umartidigital\.com$/', $ref['host'])
            && !empty($ref['path']) && preg_match('#^/[A-Za-z0-9/_-]*$#', $ref['path'])) {
            $pagina = $ref['path'];
        }
        $q .= '&lead=1&lo=' . rawurlencode(array_key_exists($origen, ORIGENES) ? $origen : 'contacto')
            . '&li=' . rawurlencode(substr($interes, 0, 40))
            . '&lp=' . rawurlencode($pagina);
    }
    header('Location: ' . $volverA . '?' . $q . $ancla, true, 303);
    exit;
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') volver(false);

// Trampa para bots: este campo está oculto para las personas.
if (!empty($_POST['sitio'])) volver(true);

$limpiar = function ($v, $max = 300) {
    $v = trim((string)($v ?? ''));
    $v = str_replace(["\r", "\n"], ' ', $v);
    return mb_substr($v, 0, $max);
};

$nombre = $limpiar($_POST['nombre'] ?? '');
$email  = filter_var(trim($_POST['email'] ?? ''), FILTER_VALIDATE_EMAIL);
$interesRaw = $_POST['interes'] ?? '';

if ($esDemo) {
    // Pedido de acceso al sitio de ejemplo de Ecosistema Digital: deja sus datos y ve la demo.
    $demos = ['odontologia' => 'odontología', 'estudio-contable' => 'estudio contable'];
    $demo = $_POST['demo'] ?? '';
    if ($nombre === '' || !$email || !isset($demos[$demo])) volver(false);
    $empresa  = $limpiar($_POST['empresa'] ?? '');
    $telefono = $limpiar($_POST['telefono'] ?? '', 40);
    $asunto = "Vio el sitio de ejemplo de {$demos[$demo]}: $nombre";
    $cuerpo = "Pidió ver el sitio de ejemplo de Ecosistema Digital ({$demos[$demo]})\nNombre: $nombre\nEmail: $email\nWhatsApp: $telefono\nClínica o estudio: $empresa\n";
    $cabeceras = "From: Umarti Digital <" . REMITENTE . ">\r\n"
               . "Reply-To: $email\r\n"
               . "Content-Type: text/plain; charset=UTF-8\r\n";
    $ok = mail(DESTINO, '=?UTF-8?B?' . base64_encode($asunto) . '?=', $cuerpo, $cabeceras);
    // La cookie abre los sitios de ejemplo (ver .htaccess). Dura 90 días.
    setcookie('eco_demo', '1', ['expires' => time() + 90 * 86400, 'path' => '/', 'secure' => true, 'samesite' => 'Lax']);
    // Ve el ejemplo aunque el correo falle; generate_lead solo si el envío fue real.
    volver(true, $ok);
}

if ($interesRaw === 'acceso-demo') {
    // Solicitud de acceso a la demo en línea de Umarti Ecosistema Digital. No entra al enviar:
    // Marcelo recibe el lead con un link firmado "Autorizar acceso" (demo/autorizar.php)
    // y el visitante recibe su link personal cuando él lo autoriza.
    require __DIR__ . '/demo/lib.php';
    $pais = $_POST['pais'] ?? '';
    if (!isset(DEMO_PAISES[$pais])) $pais = 'latam';
    $rubro    = $limpiar($_POST['rubro'] ?? '', 120);
    $telefono = $limpiar($_POST['telefono'] ?? '', 40);
    $nombre   = mb_substr($nombre, 0, 120);
    $mensaje  = mb_substr(trim((string)($_POST['mensaje'] ?? '')), 0, 2000);
    if ($nombre === '' || !$email || $rubro === '' || ($_POST['consentimiento'] ?? '') !== '1') {
        header('Location: /demo/?enviado=0&pais=' . $pais . '#acceso', true, 303);
        exit;
    }
    $paisTxt = DEMO_PAISES[$pais];
    $token = demo_firmar('aut', ['e' => $email, 'n' => $nombre, 'p' => $pais, 'r' => $rubro, 'w' => $telefono], DEMO_DIAS_AUTORIZAR);
    if ($token !== null) {
        $base = demo_base() . '/demo/autorizar.php?t=' . $token;
        $links = "Autorizar acceso (demo de $paisTxt):\n$base\n\nAutorizar y elegir país:\n$base&elegir=1\n\n"
               . "Los links vencen en " . DEMO_DIAS_AUTORIZAR . " días. Al autorizar, la persona recibe por correo su link personal "
               . "(vence en " . DEMO_DIAS_LINK . " días) y en pantalla te queda el link para mandárselo también por WhatsApp.\n";
    } else {
        $links = "ATENCIÓN: no se pudo generar el link de autorización (falta el secreto del servidor; ver el error_log).\n"
               . "Responde a esta persona a mano.\n";
    }
    $asunto = "Solicitud de acceso a la demo: $nombre ($rubro, $paisTxt)";
    $cuerpo = "Pidió acceso a la demo en línea de Umarti Ecosistema Digital\n\n"
            . "Nombre: $nombre\nEmail: $email\nWhatsApp: $telefono\nProfesión o rubro: $rubro\nPaís: $paisTxt\n"
            . "Qué le gustaría ver o resolver: " . ($mensaje !== '' ? $mensaje : '(no completó)') . "\n"
            . "Aceptó el aviso de privacidad: sí\nFecha: " . date('Y-m-d H:i:s T') . "\n\n" . $links;
    $ok = demo_mail(DESTINO, $asunto, $cuerpo, $email);
    if (!$ok) {
        // No perder al lead: queda en el registro de errores de PHP (hPanel) y, si se puede,
        // en un archivo fuera de la carpeta pública (al lado de public_html, no se sirve por web).
        $linea = date('c') . "\tSOLICITUD DEMO SIN CORREO\t$nombre\t$email\t$telefono\t$rubro\t$paisTxt\t"
               . str_replace(["\r", "\n", "\t"], ' ', $mensaje) . "\n";
        error_log('umarti: ' . trim($linea));
        @file_put_contents(dirname(__DIR__) . '/umarti-leads-demo-fallidos.log', $linea, FILE_APPEND | LOCK_EX);
    }
    header('Cache-Control: no-store');
    header('Location: /demo/?enviado=1&pais=' . $pais . ($ok ? '&lead=1&lo=demo-acceso&li=acceso-demo&lp=%2Fdemo%2F' : '') . '#acceso', true, 303);
    exit;
}

if ($interesRaw === 'newsletter') {
    if ($nombre === '' || !$email) volver(false);
    $asunto = "Nueva suscripción al Radar Automotriz: $nombre";
    $cuerpo = "Suscripción al newsletter Radar Automotriz\nNombre: $nombre\nEmail: $email\n";
} else {
    $empresa  = $limpiar($_POST['empresa'] ?? '');
    $telefono = $limpiar($_POST['telefono'] ?? '', 40);
    $pais     = $limpiar($_POST['pais'] ?? '', 40);
    $interes  = $interesRaw === 'presentacion' ? 'Recibir la presentación comercial'
             : ($interesRaw === 'presencia' ? 'Presupuesto de presencia digital'
             : ($interesRaw === 'digitalizacion' ? 'Propuesta de digitalización optimizada'
             : ($interesRaw === 'profesionales' ? 'Propuesta Umarti Ecosistema Digital'
             : ($interesRaw === 'ecosistema-digital' ? 'Propuesta Ecosistema Digital'
             : ($interesRaw === 'demo-profesionales' ? 'Solicitar demo Umarti Ecosistema Digital'
             : ($interesRaw === 'expansion' ? 'Reunión LATAM Market Expansion'
             : ($interesRaw === 'soluciones' ? 'Diagnóstico con partners especializados'
             : ($interesRaw === 'diag-auto' ? 'Diagnóstico de procesos comerciales (automotriz)'
             : ($interesRaw === 'diag-inmo' ? 'Diagnóstico de captación y seguimiento (inmobiliaria)'
             : ($interesRaw === 'diag-pymes' ? 'Diagnóstico de digitalización (pyme)' : 'Agendar una llamada de 20 minutos'))))))))));
    $mensaje  = mb_substr(trim((string)($_POST['mensaje'] ?? '')), 0, 3000);
    if ($interesRaw === 'expansion') {
        $extra = "Sitio web: " . $limpiar($_POST['web'] ?? '') . "\nMercado objetivo: " . $limpiar($_POST['mercado'] ?? '')
               . "\nAcompañamiento: " . $limpiar($_POST['acompanamiento'] ?? '') . "\n\n";
        $mensaje = $extra . $mensaje;
    }
    if ($interesRaw === 'soluciones') {
        $mensaje = "Industria: " . $limpiar($_POST['industria'] ?? '') . "\nQuiere resolver: " . $limpiar($_POST['necesidad'] ?? '') . "\n\n" . $mensaje;
    }
    if ($interesRaw === 'demo-profesionales') {
        $plan = $limpiar($_POST['plan'] ?? '', 40);
        $mensaje = "Plan que le interesa: " . ($plan !== '' ? $plan : 'todavía no sabe') . "\n\n" . $mensaje;
    }
    if ($nombre === '' || $empresa === '' || !$email) volver(false);
    $asunto = "Nuevo contacto desde umartidigital.com: $empresa ($pais) - $interes";
    $cuerpo = "Quiere: $interes\nNombre: $nombre\nEmpresa: $empresa\nEmail: $email\nWhatsApp: $telefono\nPaís: $pais\n\nMensaje:\n$mensaje\n";
}

$cabeceras = "From: Umarti Digital <" . REMITENTE . ">\r\n"
           . "Reply-To: $email\r\n"
           . "Content-Type: text/plain; charset=UTF-8\r\n";

$ok = mail(DESTINO, '=?UTF-8?B?' . base64_encode($asunto) . '?=', $cuerpo, $cabeceras);
// Solo un envío real y exitoso dispara generate_lead (la trampa de bots vuelve con éxito pero sin evento).
volver($ok, true);
