# Acceso a la demo de Umarti Ecosistema Digital

La demo (`/demo/dental/`) solo se ve con un acceso que autoriza Marcelo.

1. **Solicitud** (`/demo/`, fuente `_build/pages/demo-acceso.html`): el formulario postea a `contact.php` con `interes=acceso-demo`. La persona no entra al enviar: ve "Recibimos tu solicitud".
2. **Correo a hola@**: asunto "Solicitud de acceso a la demo: {nombre} ({profesión}, {país})", con dos links:
   - "Autorizar acceso": `/demo/autorizar.php?t=...`
   - "Autorizar y elegir país": el mismo link con `&elegir=1`

   El token va firmado con HMAC-SHA256 (tipo `aut`, con email, nombre, país, rubro y WhatsApp) y vence en 14 días.
3. **`autorizar.php`**:
   - Al abrir el link, valida el token y muestra la ficha con un botón "Autorizar y enviar el acceso". Se confirma con un POST para que los antivirus de correo, que abren los links solos, no autoricen a nadie.
   - Al confirmar, envía a la persona su link personal `/demo/entrar.php?t=...` (tipo `acc`, vence en 30 días) desde no-responder@, con respuesta a hola@.
   - Muestra el link para copiarlo o mandarlo por WhatsApp. Si el correo falla, lo avisa y el link queda igual en pantalla.
4. **`entrar.php`**: valida el link personal, deja la cookie `umarti_demo`, firmada con el email y el vencimiento (tipo `ck`, 90 días, `path=/demo/`, Secure, SameSite=Lax), y redirige a `/demo/dental/?pais=XX`.
5. **`ver.php`**: el `.htaccess` raíz (bloque 7) reescribe `/demo/dental/` y sus páginas `index`, `panel` y `precios` (`.html`) hacia `ver.php`.
   - Con la cookie válida, hace `readfile()` del HTML con `noindex` y `Cache-Control: private, no-store`.
   - Sin la cookie válida, redirige a `/demo/` (y borra una cookie inválida).
   - Los `assets/` quedan libres.

**Secreto HMAC**:
- Archivo: `umarti-demo-secreto.key`, fuera de `public_html`, al lado de `umarti-leads-demo-fallidos.log`.
- Se crea solo en el primer uso (`random_bytes`, permisos 0600) y no está en el repositorio.
- Si no se puede leer ni crear, nadie obtiene acceso y se avisa en el `error_log`.
- Para invalidar todos los accesos y links, se borra el archivo: el siguiente uso crea un secreto nuevo.

Las páginas de la demo tienen además un chequeo en JS de respaldo: si no existe la cookie, vuelven a `/demo/`.
