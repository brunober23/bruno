/* Landing page: reveal ao rolar, nav flutuante e acordeão do FAQ. */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return [].slice.call((c || document).querySelectorAll(s)); };

  /* reveal */
  var targets = $$('[data-reveal]');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
    }, { threshold: 0.15, rootMargin: '0px 0px -8% 0px' });
    targets.forEach(function (el) { io.observe(el); });
  } else {
    targets.forEach(function (el) { el.classList.add('is-in'); });
  }

  /* luz que segue o cursor (igual à do site principal) */
  var fine = window.matchMedia('(hover:hover) and (pointer:fine)').matches;
  if (fine && !reduce) {
    var glow = document.createElement('div');
    glow.className = 'cursor-light';
    glow.setAttribute('aria-hidden', 'true');
    document.body.appendChild(glow);
    var tx = window.innerWidth / 2, ty = window.innerHeight / 2, x = tx, y = ty, seen = false, raf = 0;
    var loop = function () {
      x += (tx - x) * 0.16; y += (ty - y) * 0.16;
      glow.style.transform = 'translate3d(' + x + 'px,' + y + 'px,0)';
      raf = (Math.abs(tx - x) + Math.abs(ty - y) > 0.3) ? requestAnimationFrame(loop) : 0;
    };
    window.addEventListener('pointermove', function (e) {
      tx = e.clientX; ty = e.clientY;
      if (!seen) { seen = true; x = tx; y = ty; glow.classList.add('is-on'); }
      if (!raf) raf = requestAnimationFrame(loop);
    }, { passive: true });
    document.documentElement.addEventListener('pointerleave', function () { glow.classList.remove('is-on'); });
    document.documentElement.addEventListener('pointerenter', function () { if (seen) glow.classList.add('is-on'); });
  }

  /* nav flutuante */
  var nav = $('#lpnav');
  if (nav) {
    var onScroll = function () { nav.classList.toggle('is-scrolled', (window.scrollY || window.pageYOffset) > 40); };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* FAQ acordeão */
  var items = $$('.lp-faq__item');
  items.forEach(function (it) {
    var q = $('.lp-faq__q', it);
    var a = $('.lp-faq__a', it);
    var open = q.getAttribute('aria-expanded') === 'true';
    it.classList.toggle('is-open', open);
    if (!open) a.setAttribute('inert', '');
    q.addEventListener('click', function () {
      var willOpen = !it.classList.contains('is-open');
      items.forEach(function (o) {
        var oa = $('.lp-faq__a', o), oq = $('.lp-faq__q', o);
        var on = (o === it) ? willOpen : false;
        o.classList.toggle('is-open', on);
        oq.setAttribute('aria-expanded', String(on));
        if (on) oa.removeAttribute('inert'); else oa.setAttribute('inert', '');
      });
    });
  });
})();
