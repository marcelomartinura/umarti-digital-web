<?php
// Marcelo autoriza una solicitud de acceso a la demo (link del correo que llega a hola@).
// GET: valida el token y muestra la confirmación (un solo botón). Se confirma con POST para que
// los antivirus de correo, que abren los links solos, no autoricen a nadie sin que él lo vea.
// POST: envía al visitante su link personal y muestra ese link para copiarlo o mandarlo por WhatsApp.
require __DIR__ . '/lib.php';

$token = (string)($_POST['t'] ?? $_GET['t'] ?? '');
$d = demo_verificar($token, 'aut', $motivo);
if ($d === null) {
    $txt = $motivo === 'vencido' ? 'Este link de autorización venció (dura ' . DEMO_DIAS_AUTORIZAR . ' días). Responde a la persona a mano o pídele que vuelva a solicitar el acceso en /demo/.'
         : ($motivo === 'secreto' ? 'El servidor no tiene el secreto para firmar los accesos, así que no se puede autorizar. Revisa el error_log en hPanel.'
         : 'El link no es válido (está incompleto o fue modificado).');
    http_response_code($motivo === 'secreto' ? 500 : 403);
    demo_pagina('No se pudo autorizar', '<h1>No se pudo autorizar</h1><p>' . demo_e($txt) . '</p>');
}

$nombre = (string)($d['n'] ?? ''); $email = (string)($d['e'] ?? '');
$rubro = (string)($d['r'] ?? ''); $tel = (string)($d['w'] ?? '');
$pais = $_POST['pais'] ?? $d['p'] ?? 'latam';
if (!isset(DEMO_PAISES[$pais])) $pais = 'latam';

$ficha = '<dl class="demo-admin__ficha"><dt>Nombre</dt><dd>' . demo_e($nombre) . '</dd><dt>Email</dt><dd>' . demo_e($email) . '</dd>'
       . ($tel !== '' ? '<dt>WhatsApp</dt><dd>' . demo_e($tel) . '</dd>' : '')
       . '<dt>Profesión o rubro</dt><dd>' . demo_e($rubro) . '</dd><dt>País pedido</dt><dd>' . demo_e(DEMO_PAISES[$d['p'] ?? 'latam'] ?? '') . '</dd></dl>';

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    $elegir = isset($_GET['elegir']);
    $ops = '';
    foreach (DEMO_PAISES as $k => $v) $ops .= '<option value="' . $k . '"' . ($k === $pais ? ' selected' : '') . '>' . demo_e($v) . '</option>';
    demo_pagina('Autorizar acceso a la demo',
        '<h1>Autorizar acceso a la demo</h1>' . $ficha
        . '<form class="form" method="post" action="/demo/autorizar.php">'
        . '<input type="hidden" name="t" value="' . demo_e($token) . '">'
        . '<label>Demo del país<select name="pais"' . ($elegir ? ' autofocus' : '') . '>' . $ops . '</select></label>'
        . '<button class="btn" type="submit">Autorizar y enviar el acceso</button>'
        . '<p class="form__legal">Le llega a ' . demo_e($email) . ' un correo con su link personal (vence en ' . DEMO_DIAS_LINK . ' días).</p>'
        . '</form>');
}

// Autorizado: link personal firmado, correo al visitante y pantalla con el link.
$acceso = demo_firmar('acc', ['e' => $email, 'n' => $nombre, 'p' => $pais], DEMO_DIAS_LINK);
if ($acceso === null) {
    http_response_code(500);
    demo_pagina('No se pudo autorizar', '<h1>No se pudo autorizar</h1><p>El servidor no tiene el secreto para firmar los accesos. Revisa el error_log en hPanel.</p>');
}
$link = demo_base() . '/demo/entrar.php?t=' . $acceso;
$primer = trim(explode(' ', trim($nombre))[0] ?? '');
$vos = ($d['p'] ?? '') === 'ar';   // voseo según el país de quien pidió, no el de la demo elegida
$cuerpo = "Hola" . ($primer !== '' ? " $primer" : '') . ",\n\n"
        . ($vos ? "Gracias por tu interés en Umarti Ecosistema Digital. Ya podés entrar a la demo en línea con este link personal:\n\n"
                : "Gracias por tu interés en Umarti Ecosistema Digital. Ya puedes entrar a la demo en línea con este link personal:\n\n")
        . "$link\n\n"
        . "La demo es un ejemplo de un consultorio de odontología, con datos ficticios: el sitio, la agenda de turnos, el panel de seguimiento y los planes. "
        . "Lo adaptamos a tu profesión" . ($rubro !== '' ? " ($rubro)" : '')
        . ": colores, textos, contenido, herramientas, agenda y panel, según lo que necesites.\n\n"
        . ($vos ? "Si querés, la recorremos juntos en una llamada corta y te mostramos cómo quedaría la tuya. Respondé este correo y coordinamos.\n\n"
                : "Si quieres, la recorremos juntos en una llamada corta y te mostramos cómo quedaría la tuya. Responde este correo y coordinamos.\n\n")
        . "El link es personal y vence en " . DEMO_DIAS_LINK . " días.\n\nUn saludo,\nMarcelo\nUmarti Digital\nhttps://www.umartidigital.com/ecosistema-digital/\n";
$ok = demo_mail($email, 'Tu acceso a la demo de Umarti Ecosistema Digital', $cuerpo, DEMO_RESPONDER);
if (!$ok) error_log('umarti: no se pudo enviar el acceso a la demo a ' . $email . ' (el link quedó en pantalla para mandarlo a mano)');

$msgWa = "Hola" . ($primer !== '' ? " $primer" : '') . ", " . ($vos ? "te paso tu acceso a la demo de Umarti Ecosistema Digital (es un ejemplo de odontología que adaptamos a tu profesión): " : "te comparto tu acceso a la demo de Umarti Ecosistema Digital (es un ejemplo de odontología que adaptamos a tu profesión): ") . $link;
$numero = preg_replace('/\D/', '', $tel);
$wa = 'https://wa.me/' . ($numero !== '' ? $numero : '') . '?text=' . rawurlencode($msgWa);

demo_pagina('Acceso autorizado',
    '<h1>Acceso autorizado</h1>'
    . ($ok ? '<div class="notice notice--ok" role="status">Le enviamos el correo con su link personal a ' . demo_e($email) . '.</div>'
           : '<div class="notice notice--error" role="alert">No se pudo enviar el correo a ' . demo_e($email) . '. Mándale el link a mano (por WhatsApp o por correo).</div>')
    . $ficha
    . '<label class="demo-admin__link">Link personal (demo de ' . demo_e(DEMO_PAISES[$pais]) . ', vence en ' . DEMO_DIAS_LINK . ' días)'
    . '<input type="text" id="link" readonly value="' . demo_e($link) . '" onclick="this.select()"></label>'
    . '<p class="landing-actions"><button class="btn" type="button" id="copiar">Copiar link</button> '
    . '<a class="btn btn--ghost" href="' . demo_e($wa) . '" target="_blank" rel="noopener">Enviar por WhatsApp</a></p>'
    . '<script>document.getElementById("copiar").addEventListener("click",function(){var i=document.getElementById("link");i.select();'
    . '(navigator.clipboard?navigator.clipboard.writeText(i.value):Promise.reject()).catch(function(){document.execCommand("copy")});this.textContent="Copiado";});</script>');
