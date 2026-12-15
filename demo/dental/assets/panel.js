/* Demo Umarti Profesionales · panel de seguimiento con datos ficticios.
   Las fechas se calculan a partir de hoy para que la demo siempre se vea actual. */
(function () {
  "use strict";

  var $ = function (s, el) { return (el || document).querySelector(s); };
  var $$ = function (s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); };
  var hoy = new Date(); hoy.setHours(0, 0, 0, 0);
  var fmt = new Intl.NumberFormat("es-MX");

  function dias(n) { var d = new Date(hoy); d.setDate(d.getDate() + n); return d; }
  function corta(d) { return d.toLocaleDateString("es-MX", { day: "numeric", month: "short", year: d.getFullYear() !== hoy.getFullYear() ? "numeric" : undefined }); }
  function diaSemana(d) { return d.toLocaleDateString("es-MX", { weekday: "short", day: "numeric", month: "short" }); }
  function hace(d) {
    var n = Math.round((hoy - d) / 86400000);
    if (n === 0) return "hoy";
    if (n === 1) return "ayer";
    if (n < 30) return "hace " + n + " días";
    var m = Math.round(n / 30);
    return "hace " + m + (m === 1 ? " mes" : " meses");
  }
  function toast(msg) {
    var t = $("#toast"); t.textContent = msg; t.classList.add("show");
    clearTimeout(toast._t); toast._t = setTimeout(function () { t.classList.remove("show"); }, 3500);
  }

  var mesTxt = hoy.toLocaleDateString("es-MX", { month: "long", year: "numeric" });
  $("#periodo").textContent = "Periodo: " + mesTxt + " · actualizado hoy";

  /* Pacientes ficticios (nombres inventados) */
  var pacientes = [
    { n: "Paciente Ejemplo 01 · Mariana G.", t: "Limpieza", v: -12, c: -2, canal: "WhatsApp" },
    { n: "Paciente Ejemplo 02 · Jorge R.", t: "Resina (2 piezas)", v: -20, c: -20, canal: "Correo" },
    { n: "Paciente Ejemplo 03 · Lucía M.", t: "Ortodoncia, control", v: -27, c: -5, canal: "WhatsApp" },
    { n: "Paciente Ejemplo 04 · Carlos V.", t: "Endodoncia", v: -41, c: -9, canal: "Teléfono" },
    { n: "Paciente Ejemplo 05 · Fernanda S.", t: "Blanqueamiento", v: -63, c: -63, canal: "Correo" },
    { n: "Paciente Ejemplo 06 · Ricardo P.", t: "Primera consulta", v: -95, c: -30, canal: "WhatsApp" },
    { n: "Paciente Ejemplo 07 · Ana L.", t: "Limpieza", v: -190, c: -190, canal: "Correo" },
    { n: "Paciente Ejemplo 08 · Diego H.", t: "Limpieza", v: -205, c: -150, canal: "WhatsApp" },
    { n: "Paciente Ejemplo 09 · Paola T.", t: "Resina", v: -232, c: -232, canal: "Teléfono" },
    { n: "Paciente Ejemplo 10 · Luis A.", t: "Limpieza", v: -260, c: -200, canal: "Correo" },
    { n: "Paciente Ejemplo 11 · Sofía C.", t: "Primera consulta", v: -300, c: -300, canal: "WhatsApp" }
  ];
  var SEIS_MESES = 182;

  function estadoPaciente(p) {
    var d = -p.v;
    if (d > SEIS_MESES) return '<span class="tag amber">Recontactar</span>';
    if (d > 120) return '<span class="tag">Próxima limpieza pronto</span>';
    return '<span class="tag green">Al día</span>';
  }

  function pintarPacientes(filtro) {
    var tb = $("#tabla-pacientes tbody"); tb.innerHTML = "";
    pacientes.filter(function (p) { return !filtro || p.n.toLowerCase().indexOf(filtro) > -1 || p.t.toLowerCase().indexOf(filtro) > -1; })
      .forEach(function (p) {
        var tr = document.createElement("tr");
        tr.innerHTML =
          '<td data-label="Paciente"><strong>' + p.n + '</strong></td>' +
          '<td data-label="Tratamiento">' + p.t + '</td>' +
          '<td data-label="Última visita">' + corta(dias(p.v)) + '</td>' +
          '<td data-label="Último contacto">' + hace(dias(p.c)) + '</td>' +
          '<td data-label="Canal">' + p.canal + '</td>' +
          '<td data-label="Estado">' + estadoPaciente(p) + '</td>';
        tb.appendChild(tr);
      });
  }
  $("#buscar").addEventListener("input", function (e) { pintarPacientes(e.target.value.trim().toLowerCase()); });
  pintarPacientes("");
  $("#c-pacientes").textContent = pacientes.length;

  /* Próximas citas */
  var citas = [
    { d: 0, h: "17:30", n: "Paciente Ejemplo 03 · Lucía M.", t: "Ortodoncia, control", por: "Sitio web", r: "Enviado" },
    { d: 1, h: "09:00", n: "Paciente Ejemplo 12 · Tomás B.", t: "Primera consulta", por: "Sitio web", r: "Enviado" },
    { d: 1, h: "10:30", n: "Paciente Ejemplo 01 · Mariana G.", t: "Resina", por: "WhatsApp", r: "Enviado" },
    { d: 1, h: "12:00", n: "Paciente Ejemplo 13 · Elena F.", t: "Limpieza dental", por: "Sitio web", r: "Enviado" },
    { d: 1, h: "16:00", n: "Paciente Ejemplo 14 · Mateo D.", t: "Urgencia", por: "Sitio web", r: "Enviado" },
    { d: 2, h: "11:00", n: "Paciente Ejemplo 04 · Carlos V.", t: "Endodoncia (2.ª sesión)", por: "Teléfono", r: "Programado" },
    { d: 3, h: "13:00", n: "Paciente Ejemplo 15 · Valeria N.", t: "Limpieza dental", por: "Sitio web", r: "Programado" },
    { d: 4, h: "09:30", n: "Paciente Ejemplo 06 · Ricardo P.", t: "Resina", por: "WhatsApp", r: "Programado" }
  ];
  (function () {
    var tb = $("#tabla-citas tbody");
    citas.forEach(function (c) {
      var f = dias(c.d);
      if (f.getDay() === 0) f = dias(c.d + 1); // el consultorio no abre en domingo
      var tr = document.createElement("tr");
      tr.innerHTML =
        '<td data-label="Fecha"><strong>' + (c.d === 0 ? "Hoy" : diaSemana(f)) + '</strong></td>' +
        '<td data-label="Hora">' + c.h + '</td>' +
        '<td data-label="Paciente">' + c.n + '</td>' +
        '<td data-label="Tipo">' + c.t + '</td>' +
        '<td data-label="Reservó por">' + c.por + '</td>' +
        '<td data-label="Recordatorio"><span class="tag ' + (c.r === "Enviado" ? "green" : "gray") + '">' + c.r + '</span></td>';
      tb.appendChild(tr);
    });
    $("#c-citas").textContent = citas.length;
  })();

  /* Recontactar: no volvieron en 6 meses */
  (function () {
    var ul = $("#lista-recontactar");
    var lista = pacientes.filter(function (p) { return -p.v > SEIS_MESES; });
    lista.forEach(function (p) {
      var li = document.createElement("li");
      li.innerHTML = '<span><span class="who">' + p.n + '</span><br><span class="meta">Última visita: ' + p.t.toLowerCase() + ', ' + hace(dias(p.v)) + ' · contacto ' + hace(dias(p.c)) + '</span></span>';
      var b = document.createElement("button");
      b.className = "mini-btn"; b.type = "button"; b.textContent = "Enviar recordatorio";
      b.addEventListener("click", function () {
        b.textContent = "Enviado ✓"; b.classList.add("done"); b.disabled = true;
        toast("Demo: en el panel real se abre WhatsApp con el mensaje sugerido.");
      });
      li.appendChild(b);
      ul.appendChild(li);
    });
    $("#c-recontactar").textContent = lista.length;
  })();

  /* Reseñas pedidas */
  (function () {
    var res = [
      { n: "Paciente Ejemplo 01 · Mariana G.", d: -2, e: "Dejó reseña", s: 5 },
      { n: "Paciente Ejemplo 02 · Jorge R.", d: -6, e: "Dejó reseña", s: 5 },
      { n: "Paciente Ejemplo 03 · Lucía M.", d: -4, e: "Pedida, sin respuesta" },
      { n: "Paciente Ejemplo 04 · Carlos V.", d: -9, e: "Dejó reseña", s: 4 },
      { n: "Paciente Ejemplo 12 · Tomás B.", d: -1, e: "Por pedir" },
      { n: "Paciente Ejemplo 13 · Elena F.", d: -1, e: "Por pedir" }
    ];
    var ul = $("#lista-resenas");
    res.forEach(function (r) {
      var li = document.createElement("li");
      var tag = r.e === "Dejó reseña" ? '<span class="tag green">' + "★".repeat(r.s) + ' Dejó reseña</span>'
        : r.e === "Por pedir" ? "" : '<span class="tag amber">' + r.e + '</span>';
      li.innerHTML = '<span><span class="who">' + r.n + '</span><br><span class="meta">Atendido ' + hace(dias(r.d)) + '</span></span>' + tag;
      if (r.e === "Por pedir") {
        var b = document.createElement("button");
        b.className = "mini-btn"; b.type = "button"; b.textContent = "Pedir reseña";
        b.addEventListener("click", function () { b.textContent = "Pedida ✓"; b.classList.add("done"); b.disabled = true; toast("Demo: se enviaría el enlace a tu perfil de Google."); });
        li.appendChild(b);
      }
      ul.appendChild(li);
    });
    var pedidas = res.filter(function (r) { return r.e !== "Por pedir"; }).length;
    var dejadas = res.filter(function (r) { return r.e === "Dejó reseña"; }).length;
    $("#kpi-resenas").innerHTML =
      '<div class="kpi"><div class="label">Pedidas este mes</div><div class="value">' + pedidas + '</div></div>' +
      '<div class="kpi"><div class="label">Recibidas</div><div class="value">' + dejadas + '</div></div>' +
      '<div class="kpi"><div class="label">Calificación en Google</div><div class="value">4.8</div></div>';
    $("#c-resenas").textContent = res.filter(function (r) { return r.e === "Por pedir"; }).length + " por pedir";
  })();

  /* De dónde llegan las citas (barras horizontales de un solo color) */
  (function () {
    var datos = [["Sitio web (agenda en línea)", 34], ["WhatsApp", 15], ["Teléfono", 9]];
    var max = 34;
    $("#origen").innerHTML = datos.map(function (d) {
      return '<li style="display:block"><div style="display:flex;justify-content:space-between;gap:8px"><span>' + d[0] + '</span><strong>' + d[1] + '</strong></div>' +
        '<div style="height:8px;background:#edf1f5;border-radius:4px;margin-top:6px"><div style="height:8px;width:' + (d[1] / max * 100) + '%;background:#1f6fb2;border-radius:4px"></div></div></li>';
    }).join("");
  })();

  /* Gráfico: visitas por semana, una sola serie */
  (function () {
    var vals = [212, 236, 248, 231, 265, 284, 297, 318];
    var labels = vals.map(function (_, i) { return "Sem. del " + corta(dias(-7 * (vals.length - 1 - i) - ((hoy.getDay() + 6) % 7))); });
    var W = 560, H = 220, padL = 36, padB = 28, padT = 12, padR = 8;
    var max = 350, bw = (W - padL - padR) / vals.length;
    var svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Visitas al sitio por semana, de ' + vals[0] + ' a ' + vals[vals.length - 1] + '">';
    [0, 100, 200, 300].forEach(function (g) {
      var y = H - padB - (g / max) * (H - padB - padT);
      svg += '<line x1="' + padL + '" x2="' + (W - padR) + '" y1="' + y + '" y2="' + y + '" stroke="#e6edf3" stroke-width="1"/>';
      svg += '<text x="' + (padL - 6) + '" y="' + (y + 4) + '" text-anchor="end" font-size="11" fill="#6f8193" font-family="Plus Jakarta Sans, sans-serif">' + g + '</text>';
    });
    vals.forEach(function (v, i) {
      var h = (v / max) * (H - padB - padT), x = padL + i * bw + bw * 0.22, w = bw * 0.56, y = H - padB - h;
      var last = i === vals.length - 1;
      svg += '<rect class="bar" data-i="' + i + '" x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="4" fill="' + (last ? "#1f6fb2" : "#8db8dd") + '"/>';
      svg += '<rect class="hit" data-i="' + i + '" x="' + (padL + i * bw) + '" y="' + padT + '" width="' + bw + '" height="' + (H - padB - padT) + '" fill="transparent"/>';
      svg += '<text x="' + (x + w / 2) + '" y="' + (H - 8) + '" text-anchor="middle" font-size="11" fill="#6f8193" font-family="Plus Jakarta Sans, sans-serif">S' + (i + 1) + '</text>';
      if (last) svg += '<text x="' + (x + w / 2) + '" y="' + (y - 6) + '" text-anchor="middle" font-size="12" font-weight="700" fill="#12263a" font-family="Plus Jakarta Sans, sans-serif">' + v + '</text>';
    });
    svg += "</svg>";
    var box = $("#chart"), tip = $("#tip");
    box.insertAdjacentHTML("beforeend", svg);
    $$(".hit", box).forEach(function (r) {
      function show() {
        var i = +r.getAttribute("data-i"), bar = $('.bar[data-i="' + i + '"]', box);
        var bb = bar.getBoundingClientRect(), cb = box.getBoundingClientRect();
        tip.innerHTML = "<strong>" + fmt.format(vals[i]) + " visitas</strong><br>" + labels[i];
        tip.style.left = (bb.left - cb.left + bb.width / 2) + "px";
        tip.style.top = (bb.top - cb.top) + "px";
        tip.style.display = "block";
        $$(".bar", box).forEach(function (b) { b.style.opacity = b === bar ? 1 : .55; });
      }
      r.addEventListener("mouseenter", show);
      r.addEventListener("click", show);
      r.addEventListener("mouseleave", function () { tip.style.display = "none"; $$(".bar", box).forEach(function (b) { b.style.opacity = 1; }); });
    });
    $("#chart-table tbody").innerHTML = vals.map(function (v, i) { return "<tr><td>" + labels[i] + '</td><td class="num">' + fmt.format(v) + "</td></tr>"; }).join("");
  })();

  /* Pestañas */
  var titulos = { resumen: "Resumen del mes", pacientes: "Pacientes", citas: "Próximas citas", recontactar: "Recontactar", resenas: "Reseñas", red: "Red Dental" };
  function abrir(id) {
    $$(".tab").forEach(function (t) { t.setAttribute("aria-selected", String(t.id === "t-" + id)); });
    $$(".view").forEach(function (v) { v.classList.toggle("active", v.id === "v-" + id); });
    $("#view-title").textContent = titulos[id];
    if (history.replaceState) history.replaceState(null, "", "#" + id);
  }
  $$(".tab").forEach(function (t) { t.addEventListener("click", function () { abrir(t.id.slice(2)); }); });
  var inicial = location.hash.slice(1);
  if (titulos[inicial]) abrir(inicial);
})();
