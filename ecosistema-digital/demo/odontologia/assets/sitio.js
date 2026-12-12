(function () {
  "use strict";
  var btn = document.querySelector(".menu-btn"), menu = document.getElementById("menu");
  if (btn && menu) btn.addEventListener("click", function () {
    var abierto = menu.classList.toggle("abierto");
    btn.setAttribute("aria-expanded", abierto ? "true" : "false");
  });

  var q = new URLSearchParams(location.search);
  var sel = document.querySelector('select[name="consulta"]');
  if (sel && q.get("consulta")) sel.value = q.get("consulta");

  document.querySelectorAll("[data-form]").forEach(function (f) {
    var msg = f.querySelector(".form__msg");
    f.addEventListener("submit", function (ev) {
      ev.preventDefault();
      if (!f.reportValidity()) return;
      var b = f.querySelector("button[type=submit]");
      b.disabled = true; msg.className = "form__msg"; msg.textContent = "Enviando…";
      fetch(f.action, { method: "POST", body: new FormData(f), headers: { "Accept": "application/json" } })
        .then(function (r) { return r.json().catch(function () { return { ok: false }; }); })
        .then(function (r) {
          if (r.ok) { f.reset(); msg.className = "form__msg ok"; msg.textContent = "¡Gracias! Recibimos tu mensaje y te vamos a contactar a la brevedad."; }
          else { msg.className = "form__msg error"; msg.textContent = r.error || "No pudimos enviar el mensaje. Probá de nuevo en unos minutos."; }
        })
        .catch(function () { msg.className = "form__msg error"; msg.textContent = "No pudimos enviar el mensaje. Probá de nuevo en unos minutos."; })
        .then(function () { b.disabled = false; });
    });
  });
})();

/* Agenda de turnos */
(function () {
  "use strict";
  var caja = document.querySelector("[data-agenda]");
  if (!caja) return;
  var DIAS = ["dom", "lun", "mar", "mie", "jue", "vie", "sab"];
  var hor = JSON.parse(document.getElementById("horarios").textContent || "{}");
  var paso = parseInt(caja.getAttribute("data-turno-min"), 10) || 30;
  var demo = caja.getAttribute("data-demo") === "si";
  var cD = caja.querySelector("[data-dias]"), cH = caja.querySelector("[data-horas]"), f = caja.querySelector("[data-reserva]");
  var msg = f.querySelector(".form__msg"), sel = { fecha: null, hora: null };
  var q = new URLSearchParams(location.search).get("tratamiento");
  if (q) f.tratamiento.value = q;
  function iso(d) { var x = new Date(d); x.setMinutes(x.getMinutes() - x.getTimezoneOffset()); return x.toISOString().slice(0, 10); }
  function min(t) { var p = t.split(":"); return +p[0] * 60 + +p[1]; }
  function hhmm(m) { return String(Math.floor(m / 60)).padStart(2, "0") + ":" + String(m % 60).padStart(2, "0"); }
  function largo(fe) { return new Date(fe + "T12:00:00").toLocaleDateString("es-AR", { weekday: "long", day: "numeric", month: "long" }); }
  var dias = [], hoy = new Date();
  for (var i = 0; dias.length < 12 && i < 40; i++) { var x = new Date(hoy.getFullYear(), hoy.getMonth(), hoy.getDate() + i); if (hor[DIAS[x.getDay()]]) dias.push(x); }
  cD.innerHTML = dias.map(function (x) { return '<button type="button" class="dia" data-f="' + iso(x) + '"><small>' + x.toLocaleDateString("es-AR", { weekday: "short" }) + "</small><b>" + x.getDate() + "</b><small>" + x.toLocaleDateString("es-AR", { month: "short" }) + "</small></button>"; }).join("");
  function actualizar() {
    f.querySelector("[data-elegido]").textContent = sel.fecha && sel.hora ? "Turno: " + largo(sel.fecha) + " a las " + sel.hora + " h." : "Elegí un horario.";
    f.querySelector("button[type=submit]").disabled = !(sel.fecha && sel.hora);
  }
  function elegir(fe) {
    sel.fecha = fe; sel.hora = null; actualizar();
    Array.prototype.forEach.call(cD.children, function (b) { b.classList.toggle("on", b.getAttribute("data-f") === fe); });
    var r = hor[DIAS[new Date(fe + "T12:00:00").getDay()]], ini = min(r[0]), fin = min(r[1]);
    var ahora = new Date(), esHoy = fe === iso(ahora), mAhora = ahora.getHours() * 60 + ahora.getMinutes() + 60, html = "";
    for (var m = ini, k = 0; m + paso <= fin; m += paso, k++) {
      var ocupado = demo ? ((Number(fe.slice(8)) * 7 + k * 3) % 5 === 0) : false;
      html += '<button type="button" class="hora" data-h="' + hhmm(m) + '"' + (ocupado || (esHoy && m < mAhora) ? " disabled" : "") + ">" + hhmm(m) + "</button>";
    }
    cH.innerHTML = html;
  }
  cD.addEventListener("click", function (e) { var b = e.target.closest("[data-f]"); if (b) elegir(b.getAttribute("data-f")); });
  cH.addEventListener("click", function (e) {
    var b = e.target.closest("[data-h]"); if (!b || b.disabled) return;
    sel.hora = b.getAttribute("data-h");
    Array.prototype.forEach.call(cH.children, function (x) { x.classList.toggle("on", x === b); });
    actualizar();
  });
  f.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!f.reportValidity()) return;
    var nombre = f.nombre.value.trim().split(" ")[0];
    if (demo) {
      f.innerHTML = "<h2>¡Listo, " + nombre.replace(/[<>&"]/g, "") + "!</h2><p>Así ve el paciente la confirmación: turno el " + largo(sel.fecha) + " a las " + sel.hora + " h.</p><p class=\"nota\">Este es un sitio de ejemplo: el turno no se registró.</p>";
      return;
    }
    var fd = new FormData(f); fd.append("tipo", "turno"); fd.append("fecha", sel.fecha); fd.append("hora", sel.hora); fd.append("acepto", "1"); fd.append("consulta", f.tratamiento.value);
    msg.className = "form__msg"; msg.textContent = "Enviando…";
    fetch("/ecosistema-digital/demo/odontologia/enviar.php", { method: "POST", body: fd }).then(function (r) { return r.json(); }).then(function (r) {
      if (r.ok) { f.innerHTML = "<h2>¡Gracias, " + nombre.replace(/[<>&"]/g, "") + "!</h2><p>Recibimos tu pedido de turno para el " + largo(sel.fecha) + " a las " + sel.hora + " h. Te confirmamos a la brevedad.</p>"; }
      else { msg.className = "form__msg error"; msg.textContent = r.error || "No pudimos enviar el pedido."; }
    }).catch(function () { msg.className = "form__msg error"; msg.textContent = "No pudimos enviar el pedido."; });
  });
  if (dias.length) elegir(iso(dias[0]));
})();
