/* Blog da UiLook: copiar link do artigo e destacar a seção atual no índice. */
(function () {
  'use strict';
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  // copiar link
  $$('[data-copy]').forEach(function (b) {
    b.addEventListener('click', function () {
      var url = b.getAttribute('data-copy');
      var out = b.parentNode.querySelector('.copied');
      var done = function (ok) {
        if (!out) return;
        out.textContent = ok ? 'Link copiado' : url;
        clearTimeout(b._t);
        b._t = setTimeout(function () { out.textContent = ''; }, 2400);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url).then(function () { done(true); }, function () { done(false); });
      } else { done(false); }
    });
  });

  // índice: marca a seção que está na tela
  var links = $$('.toc a');
  if (!links.length) return;
  var map = {};
  links.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
  var heads = Object.keys(map).map(function (id) { return document.getElementById(id); }).filter(Boolean);
  var current = null, ticking = false;
  var update = function () {
    ticking = false;
    var pick = heads[0] && heads[0].id;
    heads.forEach(function (h) { if (h.getBoundingClientRect().top <= 140) pick = h.id; });
    if (pick === current) return;
    current = pick;
    links.forEach(function (a) { a.classList.toggle('is-on', a === map[pick]); });
  };
  window.addEventListener('scroll', function () {
    if (!ticking) { ticking = true; requestAnimationFrame(update); }
  }, { passive: true });
  update();
})();
