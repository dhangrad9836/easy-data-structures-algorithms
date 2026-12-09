/* Python Project Lab — shared page shell, syntax highlight, demo helpers */
(function () {
  'use strict';

  var PROJECTS = [
    { slug: 'stack',         file: 'stack_history.py',  title: 'Undo history',      topic: 'Stack',         mins: 30 },
    { slug: 'queue',         file: 'print_queue.py',    title: 'Job print queue',   topic: 'Queue',         mins: 30 },
    { slug: 'linked-list',   file: 'playlist.py',       title: 'Music playlist',    topic: 'Linked list',   mins: 45 },
    { slug: 'hash-map',      file: 'word_counter.py',   title: 'Word counter',      topic: 'Hash map',      mins: 40 },
    { slug: 'sorting',       file: 'leaderboard.py',    title: 'Leaderboard',       topic: 'Sorting',       mins: 50 },
    { slug: 'binary-search', file: 'binary_search.py',  title: 'Guess my number',   topic: 'Binary search', mins: 35 },
    { slug: 'trie',          file: 'autocomplete.py',   title: 'Autocomplete',      topic: 'Trie',          mins: 55 },
    { slug: 'maze',          file: 'maze_solver.py',    title: 'Maze solver',       topic: 'Breadth-first search', mins: 60 }
  ];

  var path = window.location.pathname;
  var inProjects = /\/projects\/[^/]*$/.test(path);
  var root = inProjects ? '../' : '';

  function el(tag, attrs, html) {
    var node = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) { node.setAttribute(k, attrs[k]); });
    if (html != null) node.innerHTML = html;
    return node;
  }

  /* ---------- header ---------- */

  function header() {
    var host = document.getElementById('nav');
    if (!host) return;
    var head = el('header', { 'class': 'site-header' });
    var wrap = el('div', { 'class': 'wrap' });
    var brand = el('a', { 'class': 'brand', href: root + 'index.html' },
      '<span class="mark">Py</span><span>Python Project Lab</span>');
    var nav = el('nav', { 'class': 'site-nav' });
    var links = [
      { href: root + 'index.html#projects', text: 'Projects' },
      { href: root + 'index.html#roadmap', text: 'Roadmap' },
      { href: root + 'index.html#setup', text: 'Setup' }
    ];
    links.forEach(function (l) {
      var a = el('a', { href: l.href }, l.text);
      if (inProjects && l.text === 'Projects') a.className = 'active';
      nav.appendChild(a);
    });
    wrap.appendChild(brand);
    wrap.appendChild(nav);
    head.appendChild(wrap);
    host.parentNode.replaceChild(head, host);
  }

  /* ---------- footer ---------- */

  function footer() {
    var host = document.getElementById('foot');
    if (!host) return;
    var body = document.body;
    var py = body.getAttribute('data-py');
    var slug = body.getAttribute('data-page');
    var current = PROJECTS.filter(function (p) { return p.slug === slug; })[0];

    var foot = el('footer', { 'class': 'site-footer' });
    var wrap = el('div', { 'class': 'wrap' });
    wrap.appendChild(el('div', null,
      'Python Project Lab &middot; small apps, full code, plain explanations.'));
    var right = el('div');
    if (py) {
      right.appendChild(el('a', { href: root + 'python/' + py, download: py }, 'Download ' + py));
      right.appendChild(document.createTextNode('  \u00b7  '));
    }
    right.appendChild(el('a', { href: root + 'index.html' }, 'All projects'));
    wrap.appendChild(right);
    foot.appendChild(wrap);
    host.parentNode.replaceChild(foot, host);
  }

  /* ---------- prev / next ---------- */

  function pager() {
    var main = document.querySelector('main.page');
    if (!main) return;
    var slug = document.body.getAttribute('data-page');
    var i = -1;
    PROJECTS.forEach(function (p, idx) { if (p.slug === slug) i = idx; });
    if (i < 0) return;

    var nav = el('nav', { 'class': 'pager' });
    if (i > 0) {
      var prev = PROJECTS[i - 1];
      nav.appendChild(el('a', { href: prev.slug + '.html', 'class': 'prev' },
        '<span>&larr; Project ' + (i) + '</span>' + prev.title));
    }
    if (i < PROJECTS.length - 1) {
      var next = PROJECTS[i + 1];
      nav.appendChild(el('a', { href: next.slug + '.html', 'class': 'next' },
        '<span>Project ' + (i + 2) + ' &rarr;</span>' + next.title));
    }
    if (!nav.children.length) return;
    main.appendChild(nav);
  }

  /* ---------- Python syntax highlight ---------- */

  var KEYWORDS = ('and as assert async await break class continue def del elif else except ' +
    'finally for from global if import in is lambda nonlocal not or pass raise return try ' +
    'while with yield match case').split(' ');

  var BUILTINS = ('abs all any dict enumerate filter float frozenset input int isinstance ' +
    'iter len list map max min open print range repr reversed set sorted str sum tuple ' +
    'zip super property staticmethod classmethod self True False None Exception ' +
    'ValueError TypeError KeyError IndexError StopIteration deque defaultdict Counter ' +
    'namedtuple heapq bisect collections sys os time random string typing Optional Dict ' +
    'List Tuple Set Any Callable dataclass field').split(' ');

  var KW = {}, BI = {};
  KEYWORDS.forEach(function (w) { KW[w] = 1; });
  BUILTINS.forEach(function (w) { BI[w] = 1; });

  var TOKEN = /#[^\n]*|"""[\s\S]*?"""|'''[\s\S]*?'''|"(?:\\[\s\S]|[^"\\\n])*"|'(?:\\[\s\S]|[^'\\\n])*'|\d[\d_]*(?:\.\d+)?|[A-Za-z_]\w*/g;

  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  }

  function highlightPython(src) {
    var out = '', last = 0, m, cls, t;
    TOKEN.lastIndex = 0;
    while ((m = TOKEN.exec(src)) !== null) {
      t = m[0];
      out += esc(src.slice(last, m.index));
      cls = null;
      if (t.charAt(0) === '#') cls = 'com';
      else if (t.charAt(0) === '"' || t.charAt(0) === "'") cls = 'str';
      else if (t.charAt(0) >= '0' && t.charAt(0) <= '9') cls = 'num';
      else if (KW[t]) cls = 'kw';
      else if (BI[t]) cls = 'bi';
      else if (/(?:^|\n)\s*(?:async\s+)?(?:def|class)\s+$/.test(src.slice(0, m.index))) cls = 'fn';
      out += cls ? '<span class="tok-' + cls + '">' + esc(t) + '</span>' : esc(t);
      last = m.index + t.length;
    }
    out += esc(src.slice(last));
    return out;
  }

  function decorateCode() {
    var blocks = document.querySelectorAll('pre.code');
    Array.prototype.forEach.call(blocks, function (pre) {
      var code = pre.querySelector('code');
      if (!code) return;
      var lang = pre.getAttribute('data-lang') || 'python';
      if (lang === 'python') {
        if (pre.getAttribute('data-plain') !== '1') code.innerHTML = highlightPython(code.textContent);
      }
      var btn = el('button', { 'class': 'copy-btn', type: 'button', 'aria-label': 'Copy code' }, 'Copy');
      btn.addEventListener('click', function () {
        var text = code.textContent;
        var done = function () {
          btn.textContent = 'Copied';
          setTimeout(function () { btn.textContent = 'Copy'; }, 1400);
        };
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).then(done, function () { fallback(text, done); });
        } else {
          fallback(text, done);
        }
      });
      pre.appendChild(btn);
    });
  }

  function fallback(text, done) {
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.style.position = 'fixed';
    ta.style.opacity = '0';
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand('copy'); } catch (e) { /* ignore */ }
    document.body.removeChild(ta);
    done();
  }

  /* ---------- tiny helpers for demos ---------- */

  function byId(id) { return document.getElementById(id); }

  function render(target, items, makeNode) {
    var node = typeof target === 'string' ? byId(target) : target;
    if (!node) return;
    node.innerHTML = '';
    items.forEach(function (item, i) {
      var child = makeNode(item, i);
      if (child) node.appendChild(child);
    });
  }

  function logTo(target, message, cls) {
    var node = typeof target === 'string' ? byId(target) : target;
    if (!node) return;
    var line = el('div', cls ? { 'class': cls } : null, message);
    node.appendChild(line);
    node.scrollTop = node.scrollHeight;
  }

  function clearLog(target) {
    var node = typeof target === 'string' ? byId(target) : target;
    if (node) node.innerHTML = '';
  }

  function tagged(tag, text) {
    return '<b>' + esc(tag) + '</b> ' + esc(text);
  }

  window.Lab = {
    projects: PROJECTS,
    root: root,
    el: el,
    esc: esc,
    byId: byId,
    render: render,
    log: logTo,
    clearLog: clearLog,
    tagged: tagged,
    highlightPython: highlightPython
  };

  function boot() {
    header();
    footer();
    pager();
    decorateCode();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
})();
