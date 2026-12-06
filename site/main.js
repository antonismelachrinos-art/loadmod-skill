(function () {
  var announce = document.getElementById('announce');

  // Copy buttons are icons. On success the icon becomes a tick and a small label says "Copied" for 2 s.
  // If the clipboard is blocked, the command is selected and the label says which keys copy it.
  document.querySelectorAll('[data-copy]').forEach(function (button) {
    var timer;
    var tip;
    var show = function (state, label, message, ms) {
      clearTimeout(timer);
      if (!tip) { tip = document.createElement('span'); tip.className = 'copy-tip'; }
      tip.textContent = label;
      button.parentNode.appendChild(tip);
      button.setAttribute('data-state', state);
      announce.textContent = message;
      timer = setTimeout(function () {
        button.removeAttribute('data-state');
        if (tip.parentNode) { tip.parentNode.removeChild(tip); }
        announce.textContent = '';
      }, ms);
    };
    button.addEventListener('click', function () {
      var source = document.getElementById(button.getAttribute('data-copy'));
      var text = source.textContent.trim();
      var failed = function () {
        var range = document.createRange();
        range.selectNodeContents(source);
        var selection = window.getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
        show('failed', /Mac|iPhone|iPad/.test(navigator.platform) ? 'Press ⌘C' : 'Press Ctrl+C', 'Copy blocked. The command is selected: press Ctrl+C or Command+C.', 6000);
      };
      if (!navigator.clipboard) { failed(); return; }
      navigator.clipboard.writeText(text).then(function () {
        show('copied', 'Copied', 'Install command copied', 2000);
      }, failed);
    });
  });

  // Install tabs, with arrow-key movement between them.
  var tabs = Array.prototype.slice.call(document.querySelectorAll('[role="tab"]'));
  var select = function (tab) {
    tabs.forEach(function (t) {
      var on = t === tab;
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
    });
  };
  tabs.forEach(function (tab, i) {
    tab.addEventListener('click', function () { select(tab); });
    tab.addEventListener('keydown', function (e) {
      if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
      var next = tabs[(i + (e.key === 'ArrowRight' ? 1 : tabs.length - 1)) % tabs.length];
      select(next);
      next.focus();
      e.preventDefault();
    });
  });
  // Fade sections in as they scroll into view. Content stays visible if motion is reduced,
  // if IntersectionObserver is missing, or if this script fails before this point.
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!reduce && 'IntersectionObserver' in window) {
    var items = Array.prototype.slice.call(document.querySelectorAll('.section .wrap > *, .install .wrap > *, .site-footer'));
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add('is-in'); observer.unobserve(entry.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    items.forEach(function (el) {
      var box = el.getBoundingClientRect();
      el.classList.add('reveal');
      if (box.top < window.innerHeight) el.classList.add('is-in'); else observer.observe(el);
    });
    document.documentElement.classList.add('js-reveal');
    // Anything reached by a jump (find in page, a link to #install) shows at once.
    window.addEventListener('hashchange', function () { items.forEach(function (el) { el.classList.add('is-in'); }); });
  }
})();
