/* Landing page kit: multi-step funnel, sticky mobile bar, UTM capture, conversion events.
   No dependencies, no third-party requests. Configure the form with data attributes:
   <form class="funnel" data-endpoint="https://..." data-thanks="#danke"> */
(function () {
  var dl = (window.dataLayer = window.dataLayer || []);
  function track(name, data) { var e = { event: name }; for (var k in data || {}) e[k] = data[k]; dl.push(e); }

  // keep UTM / click ids so the lead can be matched to the ad later
  var params = new URLSearchParams(location.search);
  var keep = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'gclid', 'gbraid', 'wbraid', 'fbclid'];
  try { keep.forEach(function (k) { if (params.get(k)) sessionStorage.setItem('lp_' + k, params.get(k)); }); } catch (e) {}

  // phone / WhatsApp clicks count as conversions
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest('a[href^="tel:"],a[href*="wa.me/"]');
    if (a) track(a.href.indexOf('tel:') === 0 ? 'lead_call_click' : 'lead_whatsapp_click', { location: a.dataset.loc || '' });
    var o = ev.target.closest('[data-open-funnel]');
    if (o) {
      ev.preventDefault();
      var f = document.querySelector(o.getAttribute('data-open-funnel') || '.funnel');
      if (f) { f.scrollIntoView({ behavior: 'smooth', block: 'center' }); var v = o.getAttribute('data-value'); if (v) preselect(f, v); }
    }
  });

  function preselect(form, value) {
    var inp = form.querySelector('.fstep.is-on input[value="' + value.replace(/"/g, '') + '"]');
    if (inp) { inp.checked = true; inp.dispatchEvent(new Event('change', { bubbles: true })); }
  }

  document.querySelectorAll('form.funnel').forEach(function (form) {
    var steps = Array.prototype.slice.call(form.querySelectorAll('.fstep'));
    var bar = form.querySelector('.funnel__bar i');
    var meta = form.querySelector('[data-step-label]');
    var i = 0, started = false;
    keep.forEach(function (k) {
      var v = null; try { v = sessionStorage.getItem('lp_' + k); } catch (e) {}
      if (v) { var h = document.createElement('input'); h.type = 'hidden'; h.name = k; h.value = v; form.appendChild(h); }
    });
    var pg = document.createElement('input'); pg.type = 'hidden'; pg.name = 'page'; pg.value = location.pathname; form.appendChild(pg);
    // event_id: the same ID goes to the browser event (Pixel via GTM) and to the server/CRM (Conversions API) for deduplication
    var eid = document.createElement('input'); eid.type = 'hidden'; eid.name = 'event_id'; form.appendChild(eid);
    ['_fbp', '_fbc'].forEach(function (c) {
      var m = document.cookie.match(new RegExp('(?:^|; )' + c + '=([^;]*)'));
      if (m) { var h = document.createElement('input'); h.type = 'hidden'; h.name = c.slice(1); h.value = decodeURIComponent(m[1]); form.appendChild(h); }
    });

    function show(n) {
      steps.forEach(function (s, j) { s.classList.toggle('is-on', j === n); });
      i = n;
      var total = steps.length;
      if (bar) bar.style.width = Math.round(((n + 1) / total) * 100) + '%';
      if (meta) meta.textContent = 'Schritt ' + (n + 1) + ' von ' + total;
      var back = form.querySelector('.fback'); if (back) back.hidden = n === 0;
      var first = steps[n].querySelector('input:not([type=hidden]),textarea,select');
      if (first && n > 0 && first.type !== 'radio' && first.type !== 'checkbox') first.focus({ preventScroll: true });
    }
    function valid(step) {
      var ok = true;
      step.querySelectorAll('[required]').forEach(function (el) {
        var f = el.closest('.field');
        var good = el.type === 'radio' ? !!step.querySelector('input[name="' + el.name + '"]:checked') : el.type === 'checkbox' ? el.checked : el.value.trim() !== '' && (el.type !== 'email' || /.+@.+\..+/.test(el.value)) && (el.type !== 'tel' || el.value.replace(/\D/g, '').length >= 6);
        if (f) f.classList.toggle('is-bad', !good);
        if (!good) ok = false;
      });
      return ok;
    }
    form.addEventListener('change', function (ev) {
      if (!started) { started = true; track('lead_form_start', { form: form.id || 'funnel' }); }
      var t = ev.target;
      if (t.type === 'radio' && t.closest('.fstep') === steps[i] && !steps[i].querySelector('[data-next]')) {
        setTimeout(function () { if (i < steps.length - 1) show(i + 1); }, 180);
      }
    });
    form.addEventListener('click', function (ev) {
      if (ev.target.closest('[data-next]')) { ev.preventDefault(); if (valid(steps[i])) show(i + 1); }
      if (ev.target.closest('.fback')) { ev.preventDefault(); if (i > 0) show(i - 1); }
    });
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      if (!valid(steps[i])) return;
      if (form.querySelector('.hp input') && form.querySelector('.hp input').value) return; // bot trap
      var btn = form.querySelector('[type=submit]'); if (btn) { btn.disabled = true; btn.dataset.t = btn.textContent; btn.textContent = 'Wird gesendet …'; }
      eid.value = 'lead-' + Date.now() + '-' + Math.random().toString(36).slice(2, 8);
      var data = new FormData(form);
      var done = function () {
        track('lead_submit', { form: form.id || 'funnel', event_id: eid.value });
        var t = form.getAttribute('data-thanks');
        if (t && t.charAt(0) !== '#') { location.href = t; return; }
        form.querySelectorAll('.fstep,.fnav,.funnel__bar,.funnel__meta').forEach(function (e) { e.style.display = 'none'; });
        var d = form.querySelector('.fdone'); if (d) { d.hidden = false; d.focus && d.focus(); }
      };
      var ep = form.getAttribute('data-endpoint');
      if (!ep) { done(); return; } // preview mode
      fetch(ep, { method: 'POST', body: data, headers: { Accept: 'application/json' } })
        .then(function (r) { if (!r.ok) throw 0; done(); })
        .catch(function () {
          if (btn) { btn.disabled = false; btn.textContent = btn.dataset.t; }
          var m = form.querySelector('.ferr');
          if (!m) { m = document.createElement('p'); m.className = 'ferr consent'; m.setAttribute('role', 'alert'); (btn ? btn.parentNode : form).appendChild(m); }
          m.textContent = form.getAttribute('data-error') || 'Das hat leider nicht geklappt. Bitte versuchen Sie es noch einmal oder rufen Sie uns an.';
        });
    });
    if (steps.length) show(0);
  });

  // sticky mobile bar appears after the hero
  var mbar = document.querySelector('.mbar'), hero = document.querySelector('[data-hero]');
  if (mbar && hero && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (e) { mbar.classList.toggle('is-on', !e[0].isIntersecting); }, { threshold: 0 }).observe(hero);
  } else if (mbar) { mbar.classList.add('is-on'); }
})();
