(function () {
  var announce = document.getElementById('announce');

  // Copy buttons: "Copied ✓" for 2 s; if the clipboard is blocked, select the command and say how to copy it.
  document.querySelectorAll('[data-copy]').forEach(function (button) {
    var timer;
    button.addEventListener('click', function () {
      var source = document.getElementById(button.getAttribute('data-copy'));
      var text = source.textContent.trim();
      var reset = function (ms) {
        clearTimeout(timer);
        timer = setTimeout(function () { button.textContent = 'Copy'; announce.textContent = ''; }, ms);
      };
      var failed = function () {
        var range = document.createRange();
        range.selectNodeContents(source);
        var selection = window.getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
        button.textContent = /Mac|iPhone|iPad/.test(navigator.platform) ? 'Press ⌘C' : 'Press Ctrl+C';
        announce.textContent = 'Copy blocked. The command is selected: press Ctrl+C or Command+C.';
        reset(6000);
      };
      if (!navigator.clipboard) { failed(); return; }
      navigator.clipboard.writeText(text).then(function () {
        button.textContent = 'Copied ✓';
        announce.textContent = 'Install command copied';
        reset(2000);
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
})();
