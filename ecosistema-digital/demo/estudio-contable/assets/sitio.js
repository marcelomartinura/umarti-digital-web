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
