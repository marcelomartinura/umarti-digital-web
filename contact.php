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
    // Acceso a la demo de Umarti Profesionales (/demo/dental/): deja sus datos, recibe la
    // cookie umarti_demo (ver .htaccess, bloque 3d) y entra a la demo del país que eligió.
    $paises = ['mx' => 'México', 'ar' => 'Argentina', 'latam' => 'Otro país'];
    $pais = $_POST['pais'] ?? '';
    if (!isset($paises[$pais])) $pais = 'latam';
    // Página de la demo a la que quería ir: [archivo, ancla]
    $destinos = ['' => ['', ''], 'sitio' => ['', ''], 'index.html' => ['', ''], 'agenda' => ['', '#agenda'],
                 'panel' => ['panel.html', ''], 'panel.html' => ['panel.html', ''],
                 'precios' => ['precios.html', ''], 'precios.html' => ['precios.html', '']];
    $ir = (string)($_POST['ir'] ?? '');
    if (!isset($destinos[$ir])) $ir = '';
    $rubro    = $limpiar($_POST['rubro'] ?? '', 120);
    $telefono = $limpiar($_POST['telefono'] ?? '', 40);
    $nombre   = mb_substr($nombre, 0, 120);
    if ($nombre === '' || !$email || $rubro === '' || ($_POST['consentimiento'] ?? '') !== '1') {
        header('Location: /demo/?enviado=0&pais=' . $pais . ($ir !== '' ? '&ir=' . rawurlencode($ir) : ''), true, 303);
        exit;
    }
    $asunto = "Acceso a la demo de Umarti Profesionales: $nombre ({$paises[$pais]})";
    $cuerpo = "Dejó sus datos para ver la demo de Umarti Profesionales (consultorio dental)\n"
            . "Nombre: $nombre\nEmail: $email\nWhatsApp: $telefono\nProfesión o rubro: $rubro\n"
            . "País: {$paises[$pais]}\nAceptó el aviso de privacidad: sí\n"
            . "Fecha: " . date('Y-m-d H:i:s T') . "\n";
    $cabeceras = "From: Umarti Digital <" . REMITENTE . ">\r\n"
               . "Reply-To: $email\r\n"
               . "Content-Type: text/plain; charset=UTF-8\r\n";
    $ok = @mail(DESTINO, '=?UTF-8?B?' . base64_encode($asunto) . '?=', $cuerpo, $cabeceras);
    if (!$ok) {
        // No perder al lead: queda en el registro de errores de PHP (hPanel) y, si se puede,
        // en un archivo fuera de la carpeta pública (al lado de public_html, no se sirve por web).
        $linea = date('c') . "\tACCESO DEMO SIN CORREO\t$nombre\t$email\t$telefono\t$rubro\t{$paises[$pais]}\n";
        error_log('umarti: ' . trim($linea));
        @file_put_contents(dirname(__DIR__) . '/umarti-leads-demo-fallidos.log', $linea, FILE_APPEND | LOCK_EX);
    }
    // La cookie abre /demo/dental/ (ver .htaccess). Dura 90 días. Sin HttpOnly: el chequeo
    // de respaldo en JavaScript de las páginas de la demo la lee.
    setcookie('umarti_demo', '1', ['expires' => time() + 90 * 86400, 'path' => '/demo/', 'secure' => true, 'samesite' => 'Lax']);
    [$archivo, $ancla] = $destinos[$ir];
    header('Cache-Control: no-store');
    header('Location: /demo/dental/' . $archivo . '?pais=' . $pais . $ancla, true, 303);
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
             : ($interesRaw === 'profesionales' ? 'Propuesta Umarti Profesionales'
             : ($interesRaw === 'ecosistema-digital' ? 'Propuesta Ecosistema Digital'
             : ($interesRaw === 'demo-profesionales' ? 'Solicitar demo Umarti Profesionales'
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
