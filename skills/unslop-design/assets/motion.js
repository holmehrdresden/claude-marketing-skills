/* unslop-design · motion.js — tiny helpers for feedback animations. No dependencies. */
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Count numbers up once when visible: <b data-count="2140" data-suffix=" Einsätze">2.140 Einsätze</b>
  // The real value is in the HTML (works without JS and for crawlers); JS only animates.
  var fmt = new Intl.NumberFormat(document.documentElement.lang || 'de-DE');
  function countUp(el) {
    var to = parseFloat(el.dataset.count), dec = (el.dataset.count.split('.')[1] || '').length;
    var suf = el.dataset.suffix || '', t0 = null, dur = 900;
    if (reduce || !isFinite(to)) return;
    function step(t) {
      if (!t0) t0 = t;
      var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3);
      el.textContent = fmt.format(+(to * e).toFixed(dec)) + suf;
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { countUp(en.target); io.unobserve(en.target); } });
    }, { threshold: 0.6 });
    document.querySelectorAll('[data-count]').forEach(function (el) { io.observe(el); });
  }

  window.unslop = {
    shake: function (el) { el.classList.remove('m-shake'); void el.offsetWidth; el.classList.add('m-shake'); el.addEventListener('animationend', function () { el.classList.remove('m-shake'); }, { once: true }); },
    check: function (svg) { svg.classList.add('is-on'); },
    swap: function (btn, i) {
      var states = btn.dataset.swap.split('|'), span = btn.querySelector('span');
      if (!span || states[i] === undefined) return;
      span.classList.add('is-out');
      setTimeout(function () { span.textContent = states[i]; span.classList.remove('is-out'); }, reduce ? 0 : 140);
    },
    toast: function (text, ms) {
      var t = document.querySelector('.m-toast') || document.body.appendChild(Object.assign(document.createElement('div'), { className: 'm-toast', role: 'status' }));
      t.textContent = text; t.classList.add('is-on');
      clearTimeout(t._h); t._h = setTimeout(function () { t.classList.remove('is-on'); }, ms || 2600);
    }
  };
})();
