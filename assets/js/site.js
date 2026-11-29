/* Theme toggle. Saves the choice in localStorage; works without it. */
(function () {
  var root = document.documentElement;
  var btn = document.querySelector(".theme-btn");
  root.classList.add("js");
  if (!btn) return;
  var mq = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;
  function isDark() {
    var t = root.getAttribute("data-theme");
    if (t) return t === "dark";
    return !!(mq && mq.matches);
  }
  function label() {
    var d = isDark();
    btn.textContent = d ? "Light" : "Dark";
    btn.setAttribute("aria-label", d ? "Switch to light mode" : "Switch to dark mode");
  }
  label();
  btn.addEventListener("click", function () {
    var next = isDark() ? "light" : "dark";
    root.setAttribute("data-theme", next);
    try { localStorage.setItem("theme", next); } catch (e) {}
    label();
  });
  if (mq && mq.addEventListener) mq.addEventListener("change", label);
})();
