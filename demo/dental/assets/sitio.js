/* Demo Umarti Ecosistema Digital · sitio del consultorio ficticio
   Menú móvil, WhatsApp simulado, agenda simulada (luego Cal.com) y herramientas. */
(function () {
  "use strict";

  var $ = function (s, el) { return (el || document).querySelector(s); };
  var $$ = function (s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); };
  // País de la demo (assets/pais.js): moneda, horarios, WhatsApp y textos.
  var PAIS = window.DEMO_PAIS, CFG = PAIS.cfg, TX = CFG.js;

  function toast(msg) {
    var t = $("#toast");
    t.textContent = msg;
    t.classList.add("show");
    clearTimeout(toast._t);
    toast._t = setTimeout(function () { t.classList.remove("show"); }, 4200);
  }

  /* Menú móvil */
  var navBtn = $(".nav-toggle"), nav = $("#menu");
  navBtn.addEventListener("click", function () {
    var open = nav.classList.toggle("open");
    navBtn.setAttribute("aria-expanded", String(open));
  });
  $$("#menu a").forEach(function (a) {
    a.addEventListener("click", function () { nav.classList.remove("open"); navBtn.setAttribute("aria-expanded", "false"); });
  });

  /* WhatsApp: en la demo no se abre WhatsApp (el número es ficticio).
     En el sitio real cada botón abre https://wa.me/52NUMERO?text=MENSAJE */
  var waBtn = $("#wa-btn"), waMenu = $("#wa-menu"), waPrev = $("#wa-preview");
  waBtn.addEventListener("click", function () {
    var open = waMenu.classList.toggle("open");
    waBtn.setAttribute("aria-expanded", String(open));
    waPrev.style.display = "none";
  });
  $$("[data-wa]").forEach(function (b) {
    b.addEventListener("click", function () {
      var msg = b.getAttribute("data-wa");
      var url = CFG.wa ? "https://wa.me/" + CFG.wa + "?text=" + encodeURIComponent(msg) : "(sin número en la demo)";
      if (waMenu.classList.contains("open")) {
        waPrev.style.display = "block";
        waPrev.textContent = "En el sitio real se abre WhatsApp con este mensaje listo para enviar: “" + msg + "”";
      } else {
        toast("Demo: en el sitio real se abre WhatsApp con el mensaje “" + msg + "”");
      }
      if (window.console && console.info) console.info("Enlace de WhatsApp (demo, no se abre):", url);
    });
  });

  /* ===== Agenda simulada =====
     Reemplazar por el embed de Cal.com (ver comentario en index.html, sección #agenda). */
  function iniciarAgenda() {
    var MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"];
    var DIAS = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"];
    var DIAS_LARGOS = ["domingo", "lunes", "martes", "miércoles", "jueves", "viernes", "sábado"];
    var hoy = new Date(); hoy.setHours(0, 0, 0, 0);
    var limite = new Date(hoy); limite.setDate(limite.getDate() + 45);
    var estado = { tipo: "Primera consulta", dur: 45, mes: new Date(hoy.getFullYear(), hoy.getMonth(), 1), dia: null, hora: null };

    var grid = $("#cal-grid"), title = $("#cal-title"), prev = $("#cal-prev"), next = $("#cal-next");
    var slotsEl = $("#slots"), slotsTitle = $("#slots-title"), form = $("#booking-form"), steps = $$("#steps span");

    function paso(n) { steps.forEach(function (s, i) { s.classList.toggle("on", i < n); }); }

    // Ocupación pseudoaleatoria pero estable por fecha, para que la demo se vea realista.
    function ocupado(fecha, hora) {
      var s = fecha.getDate() * 31 + fecha.getMonth() * 7 + hora.charCodeAt(0) * 3 + parseInt(hora.replace(":", ""), 10);
      return (s * 9301 + 49297) % 233280 / 233280 < 0.38;
    }
    function horarios(fecha) {
      var H = CFG.horario, fin = fecha.getDay() === 6 ? H.sabHasta : H.hasta, out = [];
      for (var h = H.desde; h < fin; h++) {
        if (h === H.comida && fecha.getDay() !== 6) continue; // comida
        out.push(h + ":00");
        if (estado.dur <= 45) out.push(h + ":30");
      }
      if (fecha.getTime() === hoy.getTime()) { // hoy: solo horarios que aún no pasaron
        var ahora = new Date().getHours();
        out = out.filter(function (x) { return parseInt(x, 10) > ahora; });
      }
      return out;
    }

    function pintarMes() {
      var m = estado.mes;
      title.textContent = MESES[m.getMonth()].charAt(0).toUpperCase() + MESES[m.getMonth()].slice(1) + " " + m.getFullYear();
      prev.disabled = m.getFullYear() === hoy.getFullYear() && m.getMonth() === hoy.getMonth();
      next.disabled = new Date(m.getFullYear(), m.getMonth() + 1, 1) > limite;
      grid.innerHTML = "";
      DIAS.forEach(function (d) { var e = document.createElement("div"); e.className = "cal-dow"; e.textContent = d; grid.appendChild(e); });
      var offset = (m.getDay() + 6) % 7;
      for (var i = 0; i < offset; i++) grid.appendChild(document.createElement("div"));
      var total = new Date(m.getFullYear(), m.getMonth() + 1, 0).getDate();
      for (var d = 1; d <= total; d++) {
        var f = new Date(m.getFullYear(), m.getMonth(), d);
        var b = document.createElement("button");
        b.type = "button"; b.className = "cal-day"; b.textContent = d;
        b.setAttribute("aria-label", DIAS_LARGOS[f.getDay()] + " " + d + " de " + MESES[f.getMonth()]);
        var cerrado = f.getDay() === 0 || f < hoy || f > limite;
        var sinLugar = !cerrado && horarios(f).every(function (h) { return ocupado(f, h); });
        b.disabled = cerrado || sinLugar;
        if (f.getTime() === hoy.getTime()) b.classList.add("today");
        if (estado.dia && f.getTime() === estado.dia.getTime()) b.classList.add("sel");
        (function (fecha) { b.addEventListener("click", function () { estado.dia = fecha; estado.hora = null; pintarMes(); pintarHoras(); }); })(f);
        grid.appendChild(b);
      }
    }

    function pintarHoras() {
      slotsEl.innerHTML = ""; form.style.display = "none";
      if (!estado.dia) { slotsTitle.textContent = TX.eligeDia; paso(1); return; }
      paso(2);
      var f = estado.dia;
      slotsTitle.textContent = "Horarios del " + DIAS_LARGOS[f.getDay()] + " " + f.getDate() + " de " + MESES[f.getMonth()] + " · " + estado.tipo + " (" + estado.dur + " min)";
      horarios(f).forEach(function (h) {
        var b = document.createElement("button");
        b.type = "button"; b.className = "slot"; b.textContent = h;
        b.disabled = ocupado(f, h);
        if (b.disabled) b.setAttribute("aria-label", h + " ocupado");
        if (estado.hora === h) b.classList.add("sel");
        b.addEventListener("click", function () {
          estado.hora = h; $$(".slot", slotsEl).forEach(function (x) { x.classList.toggle("sel", x === b); });
          form.style.display = "block"; paso(3); $("#f-name").focus();
        });
        slotsEl.appendChild(b);
      });
    }

    $$(".type-opt").forEach(function (b) {
      b.addEventListener("click", function () {
        $$(".type-opt").forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
        estado.tipo = b.dataset.type; estado.dur = parseInt(b.dataset.dur, 10); estado.hora = null;
        pintarMes(); pintarHoras();
        if (window.matchMedia("(max-width: 860px)").matches) $("#booking-card").scrollIntoView({ behavior: "smooth", block: "start" });
      });
    });
    prev.addEventListener("click", function () { estado.mes = new Date(estado.mes.getFullYear(), estado.mes.getMonth() - 1, 1); pintarMes(); });
    next.addEventListener("click", function () { estado.mes = new Date(estado.mes.getFullYear(), estado.mes.getMonth() + 1, 1); pintarMes(); });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var nombre = $("#f-name").value.trim(), mail = $("#f-mail").value.trim();
      if (!nombre || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(mail)) { $("#form-error").style.display = "block"; return; }
      var f = estado.dia;
      var fecha = DIAS_LARGOS[f.getDay()] + " " + f.getDate() + " de " + MESES[f.getMonth()];
      var card = $("#booking-step");
      card.innerHTML =
        '<div class="confirm">' +
        '<div class="ok" aria-hidden="true">✓</div>' +
        '<h3>¡Listo, ' + escapar(nombre.split(" ")[0]) + '! ' + TX.citaR + '</h3>' +
        '<div class="summary">' +
        '<div><span>Tipo</span><strong>' + estado.tipo + '</strong></div>' +
        '<div><span>Fecha</span><strong>' + fecha + '</strong></div>' +
        '<div><span>Hora</span><strong>' + estado.hora + ' h (' + estado.dur + ' min)</strong></div>' +
        '<div><span>Lugar</span><strong>' + CFG.lugar + '</strong></div>' +
        '</div>' +
        '<p class="muted">Te enviamos la confirmación a <strong>' + escapar(mail) + '</strong>. ' + TX.recordatorio + '</p>' +
        '<p class="small muted">Demo: no se envió ningún correo ni se guardó la reserva.</p>' +
        '<button class="btn btn-ghost" type="button" id="again">' + TX.otra + '</button>' +
        '</div>';
      paso(3);
      $("#again").addEventListener("click", function () { location.hash = "agenda"; location.reload(); });
    });

    pintarMes(); pintarHoras();
  }

  function escapar(s) { return s.replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }

  /* Calculadora de presupuesto */
  function iniciarCalculadora() {
    var boxes = $$("#calc input[type=checkbox]"), qty = $("#calc-qty"), out = $("#calc-total");
    // Precios del país elegido
    boxes.forEach(function (b) {
      var n = CFG.precios[b.getAttribute("data-k")];
      if (n == null) return;
      b.value = n;
      $(".num", b.parentNode).textContent = PAIS.precio(n) + (b.hasAttribute("data-qty") ? " c/u" : "");
    });
    function calc() {
      var total = 0;
      boxes.forEach(function (b) { if (b.checked) total += parseInt(b.value, 10) * (b.hasAttribute("data-qty") ? parseInt(qty.value, 10) : 1); });
      out.textContent = PAIS.precio(total);
    }
    boxes.forEach(function (b) { b.addEventListener("change", calc); });
    qty.addEventListener("change", function () { boxes.forEach(function (b) { if (b.hasAttribute("data-qty")) b.checked = true; }); calc(); });
    calc();
  }

  /* Próxima limpieza */
  function iniciarLimpieza() {
    var input = $("#last-clean"), freq = $("#freq"), out = $("#clean-result");
    input.max = new Date().toISOString().slice(0, 10);
    function calc() {
      if (!input.value) { out.textContent = TX.eligeFecha; return; }
      var p = input.value.split("-");
      var d = new Date(+p[0], +p[1] - 1, +p[2]);
      d.setMonth(d.getMonth() + parseInt(freq.value, 10));
      var hoy = new Date(); hoy.setHours(0, 0, 0, 0);
      var txt = d.toLocaleDateString(CFG.locale, { day: "numeric", month: "long", year: "numeric" });
      out.innerHTML = d <= hoy
        ? TX.tocaba + ' <strong style="font-size:1rem">' + txt + '</strong>. <a href="#agenda">' + TX.reservaAhora + '</a>.'
        : TX.proxima + ' <strong style="font-size:1rem">' + txt + '</strong>. ' + TX.teEscribiremos;
    }
    input.addEventListener("change", calc); freq.addEventListener("change", calc);
  }

  iniciarAgenda();
  iniciarCalculadora();
  iniciarLimpieza();
})();
