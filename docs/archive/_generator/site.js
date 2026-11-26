/* kristenyang.com — 小型互動：淡入、專長輪播、著作篩選。不需要任何外部套件。 */
(function () {
  document.documentElement.classList.add('js');

  // 1) 捲動淡入
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
    items.forEach(function (el) { io.observe(el); });
  } else { items.forEach(function (el) { el.classList.add('in'); }); }

  // 2) 專長輪播（左右鍵也可以切換）
  var slider = document.querySelector('[data-slider]');
  if (slider) {
    var slides = slider.querySelectorAll('.slide');
    var counter = slider.querySelector('.counter');
    var i = 0;
    var pad = function (n) { return (n < 10 ? '0' : '') + n; };
    var show = function (n) {
      i = (n + slides.length) % slides.length;
      slides.forEach(function (s, k) { s.classList.toggle('on', k === i); });
      counter.textContent = pad(i + 1) + ' / ' + pad(slides.length);
    };
    slider.querySelector('[data-prev]').addEventListener('click', function () { show(i - 1); });
    slider.querySelector('[data-next]').addEventListener('click', function () { show(i + 1); });
    slider.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') show(i - 1);
      if (e.key === 'ArrowRight') show(i + 1);
    });
    show(0);
  }

  // 3) 著作篩選
  var bar = document.querySelector('[data-filters]');
  if (bar) {
    var groups = document.querySelectorAll('[data-group]');
    var apply = function (key) {
      bar.querySelectorAll('button').forEach(function (b) { b.classList.toggle('on', b.dataset.key === key); });
      groups.forEach(function (g) { g.classList.toggle('hide', key !== 'all' && g.dataset.group !== key); });
      try { history.replaceState(null, '', key === 'all' ? location.pathname : '#' + key); } catch (e) {}
    };
    bar.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (b) apply(b.dataset.key);
    });
    var h = (location.hash || '').slice(1);
    apply(['articles', 'theses', 'prep', 'talks'].indexOf(h) >= 0 ? h : 'all');
  }
})();
