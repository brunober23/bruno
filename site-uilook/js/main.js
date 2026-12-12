/* UiLook — interações e animações
   Biblioteca: Lenis (rolagem suave) + GSAP/ScrollTrigger (revelações e scroll). O hero da home tem script próprio (home-hero.js).
   Sem JS, ou com prefers-reduced-motion, todo o conteúdo fica visível e estático. */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var hasGsap = !!(window.gsap && window.ScrollTrigger);
  var lenis = null;

  /* ---------- Lenis + ScrollTrigger ---------- */
  if (!reduce && window.Lenis) {
    lenis = new window.Lenis({ lerp: 0.1, wheelMultiplier: 0.7, gestureOrientation: 'vertical', smoothWheel: true });
    window.__lenis = lenis;
    if (hasGsap) {
      gsap.registerPlugin(ScrollTrigger);
      lenis.on('scroll', ScrollTrigger.update);
      gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
      gsap.ticker.lagSmoothing(0);
    } else {
      var raf = function (t) { lenis.raf(t); requestAnimationFrame(raf); };
      requestAnimationFrame(raf);
    }
  } else if (hasGsap) { gsap.registerPlugin(ScrollTrigger); }

  function goTo(el) {
    if (lenis) lenis.scrollTo(el, { offset: -72, duration: 1.3 });
    else el.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
  }

  /* ---------- Menu móvel ---------- */
  var menuBtn = $('#menu-btn'), panel = $('#menu-panel');
  function setMenu(open) {
    if (!menuBtn) return;
    menuBtn.setAttribute('aria-expanded', String(open));
    menuBtn.setAttribute('aria-label', open ? 'Fechar menu' : 'Abrir menu');
    panel.hidden = !open;
  }
  if (menuBtn) {
    menuBtn.addEventListener('click', function () { setMenu(menuBtn.getAttribute('aria-expanded') !== 'true'); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });
  }

  /* ---------- Links de âncora ---------- */
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#"]');
    if (!a) return;
    var id = a.getAttribute('href');
    if (id.length < 2) return;
    var t = document.getElementById(id.slice(1));
    if (!t) return;
    e.preventDefault(); setMenu(false); goTo(t);
    try { history.pushState(null, '', id); } catch (_) {}
  });

  /* ---------- Contadores ---------- */
  function count(el) {
    var to = +el.dataset.count, pre = el.dataset.prefix || '', suf = el.dataset.suffix || '';
    if (!hasGsap || reduce) return;
    var o = { v: 0 };
    gsap.to(o, { v: to, duration: 1.6, ease: 'power3.out', onUpdate: function () { el.textContent = pre + Math.round(o.v) + suf; } });
  }

  /* ---------- Animações (GSAP) ---------- */
  if (hasGsap && !reduce) {
    var EASE = 'power3.out';

    // abertura: badge, título, texto, formulário e prova sobem em sequência; a foto cresce; o cartão entra pela esquerda
    var intro = gsap.timeline({ defaults: { ease: EASE } });
    if ($('[data-intro]')) intro.from('[data-intro]', { y: 28, opacity: 0, duration: 1, stagger: 0.09 });
    if ($('[data-intro-media]')) intro.from('[data-intro-media]', { scale: 0.95, opacity: 0, duration: 1.2, ease: 'expo.out' }, 0.1);
    if ($('[data-intro-card]')) intro.from('[data-intro-card]', { x: -40, opacity: 0, duration: 0.9 }, 0.55);
    if ($('.hx-tabs')) intro.from('.hx-tabs', { y: 16, opacity: 0, duration: 0.8 }, 0.75);

    // títulos e textos sobem ao entrar
    $$('[data-up]').forEach(function (el) {
      gsap.from(el, { y: 32, opacity: 0, duration: 0.9, ease: EASE, scrollTrigger: { trigger: el, start: 'top 88%', once: true } });
    });

    // cartões de benefício: sobem 5rem em cascata (como na referência)
    $$('[data-stagger]').forEach(function (grp) {
      gsap.from(grp.children, { y: '5rem', opacity: 0, duration: 1, ease: EASE, stagger: 0.12, scrollTrigger: { trigger: grp, start: 'top 85%', once: true } });
    });

    // números contam quando aparecem
    $$('[data-count]').forEach(function (el) {
      ScrollTrigger.create({ trigger: el, start: 'top 90%', once: true, onEnter: function () { count(el); } });
    });

    // palcos de produto: deslizam de lados opostos, ligados à rolagem
    var mm = gsap.matchMedia();
    mm.add('(min-width: 992px)', function () {
      $$('[data-slide]').forEach(function (card) {
        gsap.fromTo(card, { xPercent: +card.dataset.slide }, { xPercent: 0, ease: 'none', scrollTrigger: { trigger: card, start: 'top bottom', end: 'top 45%', scrub: 0.6 } });
      });
    });
    mm.add('(max-width: 991px)', function () {
      $$('[data-slide]').forEach(function (card) {
        gsap.from(card, { y: 48, opacity: 0, duration: 0.9, ease: EASE, scrollTrigger: { trigger: card, start: 'top 90%', once: true } });
      });
    });

    // fragmentos de interface flutuam devagar
    $$('[data-float]').forEach(function (el, i) {
      gsap.to(el, { y: i % 2 ? 10 : -10, duration: 3.2 + (i % 3) * 0.5, ease: 'sine.inOut', yoyo: true, repeat: -1 });
    });
    // telefones sobem um pouco dentro do palco enquanto se rola
    $$('.stage .phone').forEach(function (ph) {
      gsap.fromTo(ph, { y: 60 }, { y: -20, ease: 'none', scrollTrigger: { trigger: ph.closest('.stage'), start: 'top bottom', end: 'bottom top', scrub: true } });
    });

    // formulário e dúvidas aparecem (opacidade)
    $$('[data-fade]').forEach(function (el) {
      gsap.from(el, { opacity: 0, y: 24, duration: 1.1, ease: EASE, scrollTrigger: { trigger: el, start: 'top 85%', once: true } });
    });

    // convite final: fotos soltas em parallax e entrada suave
    if ($('.closing')) $$('.tile').forEach(function (t) {
      var d = parseFloat(t.dataset.depth || 0.5);
      gsap.fromTo(t, { y: 120 * d }, { y: -120 * d, ease: 'none', scrollTrigger: { trigger: '.closing', start: 'top bottom', end: 'bottom top', scrub: true } });
      gsap.from(t, { opacity: 0, scale: 0.8, duration: 1, ease: EASE, scrollTrigger: { trigger: '.closing', start: 'top 75%', once: true } });
    });

    // navegação: link da seção ativa
    $$('.nav-links a').forEach(function (a) {
      var href = a.getAttribute('href') || '';
      if (href.charAt(0) !== '#' || href.length < 2) return;
      var sec = document.getElementById(href.slice(1));
      if (!sec) return;
      ScrollTrigger.create({ trigger: sec, start: 'top 50%', end: 'bottom 50%', onToggle: function (s) { a.classList.toggle('is-active', s.isActive); } });
    });

    window.addEventListener('load', function () { ScrollTrigger.refresh(); });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { ScrollTrigger.refresh(); });
  }

  /* ---------- Seletor Produto novo / Produto existente ---------- */
  var sw = $('.switch');
  if (sw) {
    var tabs = $$('.sw-btn', sw);
    var show = function (idx, focus) {
      tabs.forEach(function (t, i) {
        var on = i === idx;
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
        var p = document.getElementById(t.getAttribute('aria-controls'));
        p.hidden = !on;
        if (on && hasGsap && !reduce) {
          gsap.fromTo(p.children, { y: 40, opacity: 0 }, { y: 0, opacity: 1, duration: 0.8, ease: 'power3.out', stagger: 0.08, clearProps: 'opacity' });
        }
      });
      sw.setAttribute('data-active', String(idx));
      if (focus) tabs[idx].focus();
      if (hasGsap) ScrollTrigger.refresh();
      if (lenis && lenis.resize) lenis.resize();
    };
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { show(i); });
      t.addEventListener('keydown', function (e) {
        if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { e.preventDefault(); show(i === 0 ? 1 : 0, true); }
      });
    });
  }

  /* ---------- Dúvidas (acordeão) ---------- */
  var qs = $$('.q-btn');
  qs.forEach(function (b) {
    b.addEventListener('click', function () {
      var open = b.getAttribute('aria-expanded') === 'true';
      qs.forEach(function (o) { o.setAttribute('aria-expanded', 'false'); document.getElementById(o.getAttribute('aria-controls')).classList.remove('open'); });
      if (!open) { b.setAttribute('aria-expanded', 'true'); document.getElementById(b.getAttribute('aria-controls')).classList.add('open'); }
      setTimeout(function () { if (hasGsap) ScrollTrigger.refresh(); if (lenis && lenis.resize) lenis.resize(); }, 520);
    });
  });

  /* ---------- Formulários → WhatsApp ---------- */
  var emailRe = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  function check(input) {
    var v = (input.value || '').trim(), msg = '';
    if (input.type === 'radio' || input.closest('[hidden]')) return true;
    if (!v) msg = 'Preencha este campo.';
    else if (input.type === 'email' && !emailRe.test(v)) msg = 'Informe um e-mail válido, como nome@empresa.com.br.';
    else if (input.name === 'E-mail ou WhatsApp' && !emailRe.test(v) && v.replace(/\D/g, '').length < 10) msg = 'Informe um e-mail ou um WhatsApp com DDD.';
    var holder = input.closest('.field') || input.closest('form');
    var err = holder.querySelector('.err');
    if (err) err.textContent = msg;
    if (input.closest('.field')) { if (msg) input.closest('.field').setAttribute('data-invalid', ''); else input.closest('.field').removeAttribute('data-invalid'); }
    if (msg) input.setAttribute('aria-invalid', 'true'); else input.removeAttribute('aria-invalid');
    return !msg;
  }
  $$('form[data-wa-form]').forEach(function (form) {
    var inputs = $$('input,textarea', form);
    // opção "Outros": mostra o campo de texto só quando ela está marcada
    $$('[data-other]', form).forEach(function (box) {
      var radios = $$('input[type=radio]', box.closest('fieldset')), field = box.querySelector('input');
      var sync = function (focus) {
        var on = radios.some(function (r) { return r.checked && r.value === 'Outros'; });
        box.hidden = !on;
        if (!on) { box.removeAttribute('data-invalid'); field.removeAttribute('aria-invalid'); box.querySelector('.err').textContent = ''; }
        else if (focus) field.focus({ preventScroll: true });
        if (hasGsap) ScrollTrigger.refresh();
      };
      radios.forEach(function (r) { r.addEventListener('change', function () { sync(true); }); });
      sync(false);
    });
    inputs.forEach(function (i) { i.addEventListener('input', function () { if (i.hasAttribute('aria-invalid')) check(i); }); });
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var ok = true, first = null;
      inputs.forEach(function (i) { if (!check(i)) { ok = false; if (!first) first = i; } });
      if (!ok) { first.focus(); return; }
      // monta a mensagem com tudo o que a pessoa preencheu
      var lines = ['Olá! Vim pelo site da UiLook e gostaria de conversar.', ''];
      inputs.forEach(function (i) {
        if ((i.type === 'radio' && !i.checked) || i.closest('[hidden]') || i.closest('[data-other]')) return;
        var v = i.value.trim();
        if (i.type === 'radio') {
          var box = i.closest('fieldset') && i.closest('fieldset').querySelector('[data-other]');
          var extra = box && !box.hidden ? box.querySelector('input').value.trim() : '';
          if (extra) v = v + ' – ' + extra;
        }
        if (v) lines.push('*' + i.name + ':* ' + v);
      });
      var url = window.UILOOK_WA + '?text=' + encodeURIComponent(lines.join('\n'));
      var w = window.open(url, '_blank');
      if (w) { try { w.opener = null; } catch (e) {} } else { window.location.href = url; }
      var okEl = form.parentNode.querySelector('.form-ok');
      okEl.innerHTML = 'Recebemos! Abrimos o WhatsApp com a sua mensagem. <a href="' + url.replace(/"/g, '&quot;') + '" target="_blank" rel="noopener">Abrir de novo</a>';
      okEl.hidden = false; form.hidden = true;
      if (hasGsap) ScrollTrigger.refresh();
    });
  });
})();
