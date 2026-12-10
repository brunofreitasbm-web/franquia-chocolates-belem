(function () {
  'use strict';
  var body = document.body;
  var PRICE = { marambaia: 'por R$ 200.000', icoaraci: 'por R$ 158.000' };
  var OPP = { marambaia: 'Unidade Belém (Marambaia) - R$ 200.000', icoaraci: 'Unidade Belém (Icoaraci) - R$ 158.000' };

  /* ---- troca de loja no topo ---- */
  var tabs = [].slice.call(document.querySelectorAll('.tabs [role="tab"]'));
  function setUnit(unit, focus) {
    body.setAttribute('data-unit', unit);
    tabs.forEach(function (t) {
      var on = t.getAttribute('data-unit') === unit;
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.tabIndex = on ? 0 : -1;
      var p = document.getElementById(t.getAttribute('aria-controls'));
      if (p) p.hidden = !on;
      if (on && focus) t.focus();
    });
    var price = document.querySelector('[data-price]');
    if (price) price.textContent = PRICE[unit];
    var sel = document.getElementById('f-oportunidade');
    if (sel && sel.value !== 'Qualquer uma das duas') sel.value = OPP[unit];
  }
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () {
      var u = t.getAttribute('data-unit');
      setUnit(u);
      if (history.replaceState) history.replaceState(null, '', '#' + u);
    });
    t.addEventListener('keydown', function (e) {
      if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
      e.preventDefault();
      var n = tabs[(i + (e.key === 'ArrowRight' ? 1 : tabs.length - 1)) % tabs.length];
      setUnit(n.getAttribute('data-unit'), true);
    });
  });
  setUnit(location.hash === '#icoaraci' ? 'icoaraci' : 'marambaia');

  /* ---- galerias: miniaturas trocam a foto, sem autoplay ---- */
  [].forEach.call(document.querySelectorAll('[data-gallery]'), function (g) {
    var imgs = [].slice.call(g.querySelectorAll('.stage img'));
    var box = g.querySelector('.thumbs');
    if (imgs.length < 2 || !box) { if (box) box.hidden = true; return; }
    imgs.forEach(function (img, i) {
      var b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', 'Ver foto ' + (i + 1) + ' de ' + imgs.length);
      if (i === 0) b.setAttribute('aria-current', 'true');
      var t = document.createElement('img');
      t.src = img.getAttribute('src'); t.alt = ''; t.decoding = 'async';
      b.appendChild(t);
      b.addEventListener('click', function () {
        imgs.forEach(function (m, j) { m.classList.toggle('on', j === i); });
        [].forEach.call(box.children, function (c, j) { if (j === i) c.setAttribute('aria-current', 'true'); else c.removeAttribute('aria-current'); });
      });
      box.appendChild(b);
    });
  });

  /* ---- formulário (Netlify Forms) ---- */
  var form = document.getElementById('repasse-lead-form');
  if (!form) return;
  var msg = document.getElementById('f-msg');
  var btn = document.getElementById('repasse-lead-submit');
  function val(n) { var el = form.elements[n]; return el ? String(el.value || '').trim() : ''; }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    msg.textContent = '';
    if (!form.checkValidity()) { form.reportValidity(); msg.textContent = 'Preencha os campos obrigatórios (*) antes de enviar.'; return; }
    btn.disabled = true;
    var label = btn.textContent;
    btn.textContent = 'Enviando...';
    fetch('/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: new URLSearchParams(new FormData(form)).toString()
    }).then(function (r) {
      if (!r.ok) throw new Error('status ' + r.status);
      try { if (window.gtag) gtag('event', 'generate_lead', { form_name: 'repasse-cacau-show', investimento: val('investimento'), prazo: val('prazo'), currency: 'BRL' }); } catch (_) {}
      try { if (window.fbq) fbq('track', 'Lead'); } catch (_) {}
      var ok = document.createElement('div');
      ok.className = 'f-ok';
      ok.setAttribute('role', 'status');
      ok.innerHTML = '<h3>Cadastro recebido!</h3><p>Vou revisar suas respostas e retorno em breve com o próximo passo.</p>';
      form.replaceWith(ok);
    }).catch(function () {
      btn.disabled = false;
      btn.textContent = label;
      msg.textContent = 'Não foi possível enviar agora. Tente novamente em instantes ou recarregue a página.';
    });
  });
})();
