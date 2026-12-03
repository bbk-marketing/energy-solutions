/* Decoración navideña de BBK Energy.
   - Se activa sola del 1 de diciembre al 6 de enero (Día de Reyes), hora de La Habana.
   - Para quitarla antes: borra la línea <script src="navidad.js"> de index.html (o este archivo).
   - Pruebas: ?navidad=1 la fuerza, ?navidad=0 la apaga, ?bbk_now=2026-12-24T12:00:00Z simula una fecha.
   - Respeta "reducir movimiento": sin nieve ni parpadeo de luces. El visitante puede apagar la nieve. */
(function () {
  var START = Date.parse("2026-12-01T05:00:00Z"); // 1 dic 00:00 HAV
  var END = Date.parse("2027-01-07T05:00:00Z");   // 6 ene 23:59 HAV
  var q = new URLSearchParams(location.search), force = q.get("navidad");
  var now = Date.now(), qn = q.get("bbk_now");
  if (qn && !isNaN(Date.parse(qn))) now = Date.parse(qn);
  if (force === "0" || (force !== "1" && (now < START || now >= END))) return;

  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var KEY = "bbk-nieve";
  function snowPref() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function setSnowPref(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }

  var css = document.createElement("style");
  css.textContent =
    /* gorro de Papá Noel sobre la primera B del logo */
    "a.logo{position:relative}" +
    ".xmas-hat{position:absolute;left:-10%;top:-38%;width:34%;pointer-events:none;transform:rotate(-16deg);transform-origin:50% 100%;filter:drop-shadow(0 2px 3px rgba(0,0,0,.45))}" +
    ".xmas-hat svg{display:block;width:100%;height:auto}" +
    /* guirnalda de luces bajo la barra de navegación */
    ".xmas-lights{position:absolute;left:0;right:0;bottom:-11px;height:18px;pointer-events:none;overflow:hidden;z-index:1}" +
    ".xmas-lights svg{display:block;width:100%;height:18px}" +
    ".xmas-lights .b{animation:xmas-tw 2.4s ease-in-out infinite}" +
    ".xmas-lights .b:nth-child(3n){animation-delay:.8s}.xmas-lights .b:nth-child(3n+1){animation-delay:1.6s}" +
    "@keyframes xmas-tw{50%{opacity:.35}}header.nav.open .xmas-lights{display:none}" +
    /* saludo en la portada */
    ".xmas-greet{display:inline-flex;align-items:center;gap:8px;margin:0 0 12px;padding:6px 12px;border-radius:999px;border:1px solid rgba(255,90,90,.45);background:linear-gradient(120deg,rgba(214,40,57,.22),rgba(91,227,163,.12));font:500 13px/1.2 var(--f-body,system-ui);color:#FFE3E3}" +
    ".xmas-greet b{color:#fff;font-weight:600}" +
    /* nieve */
    "#xmas-snow{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:15}" +
    ".xmas-snow-btn{background:none;border:1px solid var(--line,rgba(150,185,215,.16));border-radius:999px;color:var(--muted,#93A2B1);font:500 12px var(--f-body,system-ui);padding:4px 10px;cursor:pointer}" +
    ".xmas-snow-btn:hover{color:var(--text,#E8EEF4)}" +
    ".xmas-snow-menu{display:none}" +
    "@media (max-width:1020px){.ribbon .xmas-snow-btn{display:none}header.nav.open .xmas-snow-menu{display:block;margin-top:12px;width:100%;padding:12px;font-size:15px}}" +
    "@media (prefers-reduced-motion:reduce){.xmas-lights .b{animation:none}}";
  document.head.appendChild(css);
  document.documentElement.classList.add("xmas");

  // Gorro
  var HAT = '<svg viewBox="0 0 64 56" aria-hidden="true"><path d="M6 44C14 22 30 6 50 8c-6 6-7 14-4 22l4 14z" fill="#D62839"/>' +
    '<path d="M50 8c-6 6-7 14-4 22l4 14h-6l-3-13c-2-9 2-18 9-23z" fill="#A61B2B"/>' +
    '<circle cx="52" cy="9" r="7" fill="#fff"/><rect x="2" y="40" width="54" height="13" rx="6.5" fill="#fff"/>' +
    '<rect x="2" y="47" width="54" height="6" rx="3" fill="#E4EAF0"/></svg>';
  document.querySelectorAll("a.logo").forEach(function (a) {
    var s = document.createElement("span"); s.className = "xmas-hat"; s.innerHTML = HAT; a.appendChild(s);
  });

  // Luces
  var nav = document.querySelector("header.nav");
  if (nav) {
    var cols = ["#FF4D5E", "#FFB547", "#5BE3A3", "#7FE3FF", "#FFFFFF"], n = 48, w = 1200, g = "";
    g += '<path d="M0 4 ' + Array.apply(null, Array(n)).map(function (_, i) { var x = (i + 0.5) * w / n; return "Q" + (x - w / n / 2 + w / n / 4) + " 9 " + x + " 7"; }).join(" ") + '" fill="none" stroke="rgba(150,185,215,.35)" stroke-width="1"/>';
    for (var i = 0; i < n; i++) {
      var x = (i + 0.5) * w / n, c = cols[i % cols.length];
      g += '<g class="b"><rect x="' + (x - 1.5) + '" y="5" width="3" height="3" fill="#3A4652"/><ellipse cx="' + x + '" cy="12" rx="3" ry="4.2" fill="' + c + '"/></g>';
    }
    var L = document.createElement("div"); L.className = "xmas-lights"; L.setAttribute("aria-hidden", "true");
    L.innerHTML = '<svg viewBox="0 0 ' + w + ' 18" preserveAspectRatio="none">' + g + "</svg>";
    nav.appendChild(L);
  }

  // Saludo
  var eb = document.querySelector(".hero .eyebrow");
  if (eb) {
    var gr = document.createElement("div"); gr.className = "xmas-greet";
    gr.innerHTML = '<span aria-hidden="true">🎄</span><span><b>¡Feliz Navidad!</b> Que estas fiestas no se vaya la luz en casa.</span>';
    eb.parentNode.insertBefore(gr, eb); eb.style.display = "block";
  }

  // Nieve (ligera: pocos copos, se pausa con la pestaña oculta)
  if (reduce) return;
  var cv = null, ctx = null, flakes = [], raf = 0, W = 0, H = 0, dpr = 1;
  function size() {
    dpr = Math.min(window.devicePixelRatio || 1, 2); W = innerWidth; H = innerHeight;
    cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  function mk(top) {
    return { x: Math.random() * W, y: top ? -10 : Math.random() * H, r: 1 + Math.random() * 2.4, v: 0.3 + Math.random() * 0.8, a: Math.random() * 6.28, o: 0.35 + Math.random() * 0.5 };
  }
  function tick() {
    ctx.clearRect(0, 0, W, H);
    for (var i = 0; i < flakes.length; i++) {
      var f = flakes[i]; f.y += f.v; f.a += 0.01; f.x += Math.sin(f.a) * 0.35;
      if (f.y > H + 5) flakes[i] = mk(true);
      ctx.globalAlpha = f.o; ctx.beginPath(); ctx.arc(f.x, f.y, f.r, 0, 6.283); ctx.fill();
    }
    raf = requestAnimationFrame(tick);
  }
  function start() {
    if (cv) return;
    cv = document.createElement("canvas"); cv.id = "xmas-snow"; cv.setAttribute("aria-hidden", "true");
    document.body.appendChild(cv); ctx = cv.getContext("2d"); size(); ctx.fillStyle = "#fff";
    var count = W < 640 ? 22 : 45; flakes = []; for (var i = 0; i < count; i++) flakes.push(mk(false));
    raf = requestAnimationFrame(tick);
  }
  function stop() { cancelAnimationFrame(raf); if (cv) cv.remove(); cv = null; }
  window.addEventListener("resize", function () { if (cv) { size(); ctx.fillStyle = "#fff"; } });
  document.addEventListener("visibilitychange", function () {
    if (!cv) return; if (document.hidden) cancelAnimationFrame(raf); else raf = requestAnimationFrame(tick);
  });

  // Botón para apagar/encender la nieve: en la franja superior y, en móvil, dentro del menú
  var on = snowPref() !== "off", btns = [];
  function label() {
    var t = on ? "Quitar nieve" : "Poner nieve";
    btns.forEach(function (b) {
      b.innerHTML = '<span aria-hidden="true">❄</span> ' + t;
      b.setAttribute("aria-pressed", on ? "true" : "false");
    });
  }
  function addBtn(parent, before, cls) {
    if (!parent) return;
    var b = document.createElement("button"); b.type = "button"; b.className = cls;
    b.addEventListener("click", function () { on = !on; setSnowPref(on ? "on" : "off"); on ? start() : stop(); label(); });
    parent.insertBefore(b, before || null); btns.push(b);
  }
  var rib = document.querySelector(".ribbon .wrap");
  addBtn(rib, rib && rib.querySelector(".ribbon-tel"), "xmas-snow-btn");
  addBtn(document.getElementById("nav-links"), null, "xmas-snow-btn xmas-snow-menu");
  label();
  if (on) start();
})();
