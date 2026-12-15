/* Demo Umarti Ecosistema Digital · configuración por país.
   Un mismo sitio para México (mx), Argentina (ar) y otro país / Latam (latam).
   Elección: ?pais=mx|ar|latam en la URL; si no viene, se detecta por la zona horaria.
   El HTML trae el texto de México; aquí solo se reemplaza lo que cambia en cada país:
     data-t="clave"            -> contenido del elemento (HTML)
     data-ta="atributo:clave"  -> atributo (varios separados por ";")
   Todo es ficticio: nombres, direcciones, teléfonos, matrículas y precios. */
(function () {
  "use strict";

  var PAISES = {
    mx: {
      nombre: "México", lang: "es-MX", locale: "es-MX", moneda: "MXN",
      clinica: "Sonrisa Querétaro", lugar: "Av. Ejemplo 123, Querétaro",
      wa: "524420000000",
      horario: { desde: 9, hasta: 19, sabHasta: 14, comida: 14 },
      // precios orientativos de los servicios (moneda local)
      precios: { consulta: 400, limpieza: 650, resina: 900, endodoncia: 3500, blanqueamiento: 3800, ortodoncia: 1200 },
      js: {
        cita: "cita", citaR: "Tu cita quedó reservada.", otra: "Reservar otra cita",
        recordatorio: "Recibirás un recordatorio por correo 24 horas antes de tu cita.",
        eligeDia: "Elige un día para ver los horarios disponibles",
        eligeFecha: "Elige una fecha para calcular.", reservaAhora: "Reserva ahora",
        teEscribiremos: "Te escribiremos para recordártelo.", tocaba: "Tu limpieza tocaba el",
        proxima: "Tu próxima limpieza:"
      },
      pacientes: ["Mariana G.", "Jorge R.", "Lucía M.", "Carlos V.", "Fernanda S.", "Ricardo P.", "Ana L.", "Diego H.", "Paola T.", "Luis A.", "Sofía C.", "Tomás B.", "Elena F.", "Mateo D.", "Valeria N."],
      t: {}
    },

    ar: {
      nombre: "Argentina", lang: "es-AR", locale: "es-AR", moneda: "ARS",
      clinica: "Sonrisa Palermo", lugar: "Av. Ejemplo 1234, Palermo, CABA",
      wa: "5491100000000",
      horario: { desde: 9, hasta: 20, sabHasta: 13, comida: null },
      precios: { consulta: 40000, limpieza: 55000, resina: 70000, endodoncia: 250000, blanqueamiento: 280000, ortodoncia: 90000 },
      js: {
        cita: "turno", citaR: "Tu turno quedó reservado.", otra: "Reservar otro turno",
        recordatorio: "Vas a recibir un recordatorio por correo 24 horas antes de tu turno.",
        eligeDia: "Elegí un día para ver los horarios disponibles",
        eligeFecha: "Elegí una fecha para calcular.", reservaAhora: "Reservá ahora",
        teEscribiremos: "Te vamos a escribir para recordártelo.", tocaba: "Tu limpieza tocaba el",
        proxima: "Tu próxima limpieza:"
      },
      pacientes: ["Camila G.", "Facundo R.", "Lucía M.", "Santiago V.", "Florencia S.", "Matías P.", "Agustina L.", "Nicolás H.", "Micaela T.", "Gonzalo A.", "Valentina C.", "Joaquín B.", "Julieta F.", "Tomás D.", "Rocío N."],
      t: {
        titulo: "Sonrisa Palermo · Consultorio odontológico (demo)",
        nombre: "Sonrisa Palermo",
        subnombre: "Consultorio odontológico · ficticio",
        cta: "Reservá tu turno",
        eyebrow: "Odontología general y estética en Palermo, CABA",
        lead: "Atención cercana, precios claros y turnos en línea en menos de un minuto. Te recordamos tu turno por correo y te avisamos cuando te toque la próxima limpieza.",
        wa_hero: "Escribinos por WhatsApp",
        fact1: "Turnos de lunes a sábado", fact2: "Urgencias en el día",
        hero_prox: "Próximo turno",
        servicios_lead: "El precio final se confirma en la primera consulta, después de revisar tu caso. Valores de ejemplo en pesos argentinos.",
        servicios_nota: "Ejemplo: los servicios y precios de esta página son ficticios (valores orientativos en pesos argentinos) y solo ilustran cómo se ve la sección.",
        agenda_h2: "Reservá tu turno",
        agenda_lead: "Elegí el tipo de turno, el día y la hora. Recibís la confirmación al instante y un recordatorio por correo.",
        tipo_aria: "Tipo de turno",
        horario: "Horario: lunes a viernes de 9:00 a 20:00 y sábados de 9:00 a 13:00. Domingos cerrado.",
        f_error: "Completá tu nombre y un correo válido.",
        confirmar: "Confirmar turno",
        equipo_h2: "Quiénes te atienden",
        mat1: "Matrícula nacional M.N. 00000 (ejemplo).",
        mat2: "Matrícula de especialista M.N. 00000 (ejemplo).",
        recep: "Te confirma el turno y responde por WhatsApp.",
        equipo_nota: "Ejemplo: personas y matrículas ficticias.",
        res1: "\"Saqué turno desde el celular a las 11 de la noche y al otro día ya estaba atendida. Muy clara con el presupuesto.\"",
        res2: "\"Llegué con dolor un sábado y me atendieron en el día. Me explicaron todo antes de empezar.\"",
        res3: "\"Me gustó que me escribieran a los seis meses para la siguiente limpieza. Ya no me la olvido.\"",
        herr_h2: "Informate antes de tu turno",
        tr1: "Podés comer normal. Evitá café y vino unas horas si hubo pulido.",
        tr2: "Esperá a que pase la anestesia antes de comer.",
        tr3: "Puede haber molestia unos días. Después suele hacer falta una corona.",
        tr4: "Evitá alimentos con colorantes por 48 h.",
        calc_lead: "Marcá lo que creés que necesitás. Es una referencia: el presupuesto real se da en la consulta.",
        limp_lead: "Lo habitual es cada 6 meses, salvo que tu odontólogo te indique otra frecuencia.",
        blog_p3: "Al reservar en línea te llega un recordatorio por correo, y a los seis meses te escribimos para tu próximo turno.",
        blog_btn1: "Reservá tu limpieza",
        blog2_p1: "Enjuagate con agua tibia, usá hilo dental con cuidado por si quedó comida atrapada y evitá alimentos muy fríos, muy calientes o duros del lado que duele.",
        blog2_p2: "No pongas aspirinas ni otros productos directamente sobre la encía: pueden lastimarla. No te automediques: preguntale a tu odontólogo o médico qué tomar.",
        blog2_p3: "Si hay hinchazón en la cara, fiebre, sangrado que no para o el dolor no te deja dormir, pedí un turno de urgencia en el día.",
        blog_btn2: "Pedí un turno de urgencia",
        ubic_h2: "Visitanos en Palermo",
        direccion: "Av. Ejemplo 1234, Palermo, Ciudad Autónoma de Buenos Aires",
        h_sem: "9:00 a 20:00", h_sab: "9:00 a 13:00",
        tel: "+54 11 0000-0000",
        ubic_extra: "A pocas cuadras del subte · Consultorio en planta baja.",
        pie: "<strong style=\"color:#fff\">Sonrisa Palermo</strong> · Consultorio odontológico ficticio · Av. Ejemplo 1234, Palermo, CABA · +54 11 0000-0000 · demo@ejemplo.com · CUIT 00-00000000-0 (ficticio)",
        wa_agendar: "Quiero sacar turno",
        wa_msg1: "Hola, quiero sacar un turno.",
        // panel
        p_titulo: "Panel de seguimiento (demo) · Sonrisa Palermo",
        p_citas_tab: "Próximos turnos",
        p_kpi_citas: "Turnos reservados en línea", p_kpi_citas_d: "▲ 12 turnos más",
        p_visitas: "1.240",
        p_hoy1: "Confirmar 4 turnos de mañana",
        p_busqueda: "\"dentista en Palermo\"",
        p_ausentes_l: "Turnos a los que no vinieron",
        p_origen: "De dónde llegan los turnos",
        p_citas_h2: "Próximos turnos",
        p_msg: "Mensaje sugerido: \"Hola, [nombre]. Ya pasaron 6 meses desde tu última limpieza en Sonrisa Palermo. ¿Te reservamos un turno? Podés elegir día y hora acá: [enlace]\".",
        p_red_pie: "¿Sos técnico dental o tenés un depósito? Esta sección va a estar disponible más adelante.",
        p_chat_ph: "Escribí un mensaje...",
        p_chat3: "Confirmado, A2. Te mando fotos antes de enviarla.",
        p_chat2: "Perfecto, ¿me confirmás el color A2?",
        // precios
        pr_bar: "Mirá cómo quedaría el tuyo.",
        pr_paso1: "Nos contás tu especialidad, servicios y horarios en una llamada corta.",
        pr_paso2: "Adaptamos el sitio de tu rubro con tus datos, fotos y textos.",
        pr_paso3_t: "3 · Empezás a recibir turnos",
        pr_paso3: "Publicamos tu sitio y te mostramos cómo pedir cambios desde tu panel.",
        pr_anual: "Pagás 10 meses y te regalamos 2.",
        pr_launch: "50 % de descuento en el alta para los primeros 5 clientes, a cambio de un testimonio y permiso para mostrar tu sitio."
      }
    },

    latam: {
      nombre: "otro país", lang: "es", locale: "es", moneda: "USD",
      clinica: "Sonrisa Dental", lugar: "Av. Ejemplo 123, Ciudad Ejemplo",
      wa: "",
      horario: { desde: 9, hasta: 19, sabHasta: 14, comida: 14 },
      precios: { consulta: 25, limpieza: 40, resina: 50, endodoncia: 200, blanqueamiento: 220, ortodoncia: 70 },
      js: {
        cita: "cita", citaR: "Tu cita quedó reservada.", otra: "Reservar otra cita",
        recordatorio: "Recibirás un recordatorio por correo 24 horas antes de tu cita.",
        eligeDia: "Elige un día para ver los horarios disponibles",
        eligeFecha: "Elige una fecha para calcular.", reservaAhora: "Reserva ahora",
        teEscribiremos: "Te escribiremos para recordártelo.", tocaba: "Tu limpieza tocaba el",
        proxima: "Tu próxima limpieza:"
      },
      pacientes: ["Daniela G.", "Andrés R.", "Lucía M.", "Carlos V.", "Gabriela S.", "Pablo P.", "Ana L.", "Diego H.", "Paola T.", "Luis A.", "Sofía C.", "Tomás B.", "Elena F.", "Mateo D.", "Valeria N."],
      t: {
        titulo: "Sonrisa Dental · Consultorio dental (demo)",
        nombre: "Sonrisa Dental",
        eyebrow: "Odontología general y estética",
        servicios_lead: "El precio final se confirma en la primera consulta, después de revisar tu caso. Valores de ejemplo en dólares.",
        servicios_nota: "Ejemplo: los servicios y precios de esta página son ficticios (valores orientativos en dólares) y solo ilustran cómo se ve la sección.",
        mat1: "Registro profesional 0000000 (ejemplo).",
        mat2: "Registro de especialidad 0000000 (ejemplo).",
        equipo_nota: "Ejemplo: personas y registros profesionales ficticios.",
        ubic_h2: "Visítanos",
        direccion: "Av. Ejemplo 123, Ciudad Ejemplo",
        tel: "+00 000 000 0000",
        ubic_extra: "Estacionamiento cercano · Consultorio en planta baja.",
        pie: "<strong style=\"color:#fff\">Sonrisa Dental</strong> · Consultorio dental ficticio · Av. Ejemplo 123, Ciudad Ejemplo · +00 000 000 0000 · demo@ejemplo.com",
        p_titulo: "Panel de seguimiento (demo) · Sonrisa Dental",
        p_busqueda: "\"dentista cerca de mí\"",
        p_msg: "Mensaje sugerido: \"Hola, [nombre]. Ya pasaron 6 meses desde tu última limpieza en Sonrisa Dental. ¿Te reservamos una cita? Puedes elegir día y hora aquí: [enlace]\"."
      }
    }
  };

  var ZONAS_MX = ["America/Mexico_City", "America/Monterrey", "America/Merida", "America/Cancun", "America/Chihuahua",
    "America/Ciudad_Juarez", "America/Hermosillo", "America/Mazatlan", "America/Matamoros", "America/Ojinaga",
    "America/Tijuana", "America/Bahia_Banderas", "Mexico/General", "Mexico/BajaNorte", "Mexico/BajaSur"];

  function detectar() {
    var tz = "";
    try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (e) {}
    if (ZONAS_MX.indexOf(tz) > -1) return "mx";
    if (tz.indexOf("America/Argentina/") === 0 || ["America/Buenos_Aires", "America/Cordoba", "America/Mendoza",
      "America/Catamarca", "America/Jujuy", "America/Rosario"].indexOf(tz) > -1) return "ar";
    return "latam";
  }

  var param = "";
  try { param = (new URLSearchParams(location.search).get("pais") || "").toLowerCase(); } catch (e) {}
  var codigo = PAISES[param] ? param : detectar();
  var P = PAISES[codigo];

  function fmtNum(n) { return new Intl.NumberFormat(codigo === "mx" || codigo === "latam" ? "en-US" : "es-AR").format(n); }
  function precio(n) { return "$" + fmtNum(n); }

  window.DEMO_PAIS = {
    codigo: codigo,
    porUrl: !!PAISES[param],
    cfg: P,
    fmtNum: fmtNum,
    precio: precio,
    // URL relativa con el país, para navegar entre sitio, panel y precios
    url: function (href, c) {
      var m = href.match(/^([^?#]*)(\?[^#]*)?(#.*)?$/);
      var qs = new URLSearchParams((m[2] || "").slice(1));
      qs.set("pais", c || codigo);
      return m[1] + "?" + qs.toString() + (m[3] || "");
    }
  };

  /* Textos */
  document.documentElement.lang = P.lang;
  if (P.t.titulo && document.querySelector('[data-t-titulo="sitio"]')) document.title = P.t.titulo;
  if (P.t.p_titulo && document.querySelector('[data-t-titulo="panel"]')) document.title = P.t.p_titulo;
  Array.prototype.forEach.call(document.querySelectorAll("[data-t]"), function (el) {
    var v = P.t[el.getAttribute("data-t")];
    if (v != null) el.innerHTML = v;
  });
  Array.prototype.forEach.call(document.querySelectorAll("[data-ta]"), function (el) {
    el.getAttribute("data-ta").split(";").forEach(function (par) {
      var kv = par.split(":"), v = P.t[kv[1]];
      if (v != null) el.setAttribute(kv[0], v);
    });
  });
  // Nombre del consultorio y lugar donde aparecen sueltos
  Array.prototype.forEach.call(document.querySelectorAll("[data-clinica]"), function (el) { el.textContent = P.clinica; });

  /* Precios de los servicios: data-precio="clave" data-pre="desde " data-suf=" por pieza" */
  Array.prototype.forEach.call(document.querySelectorAll("[data-precio]"), function (el) {
    var n = P.precios[el.getAttribute("data-precio")];
    el.innerHTML = (el.getAttribute("data-pre") || "") + precio(n) + ' <span>' + P.moneda + (el.getAttribute("data-suf") || "") + "</span>";
  });
  Array.prototype.forEach.call(document.querySelectorAll("[data-moneda]"), function (el) { el.textContent = P.moneda; });

  /* Enlaces internos de la demo: conservan el país */
  Array.prototype.forEach.call(document.querySelectorAll("a[href]"), function (a) {
    var h = a.getAttribute("href");
    if (/^(index|panel|precios)\.html/.test(h)) a.setAttribute("href", window.DEMO_PAIS.url(h));
  });

  /* Selector de país en la franja de demo */
  var bar = document.querySelector(".demo-bar .wrap");
  if (bar) {
    var box = document.createElement("label");
    box.className = "demo-pais";
    box.innerHTML = '<span>País de la demo</span><select aria-label="País de la demo">' +
      '<option value="mx">México</option><option value="ar">Argentina</option><option value="latam">Otro país</option></select>';
    var sel = box.querySelector("select");
    sel.value = codigo;
    sel.addEventListener("change", function () {
      location.href = window.DEMO_PAIS.url(location.pathname.split("/").pop() + location.hash, sel.value);
    });
    bar.appendChild(box);
  }
})();
