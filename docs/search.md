# 検索

掲載している全リンク（タイトル・注釈）および概念ページの「押さえどころ」を横断検索できます。

<style>
#search-box {
  width: 100%;
  padding: 12px 16px;
  font-size: 16px;
  border: 1px solid #d0d7de;
  border-radius: 8px;
  box-sizing: border-box;
  margin-bottom: 10px;
}
#search-box:focus {
  outline: none;
  border-color: #0969da;
  box-shadow: 0 0 0 3px rgba(9, 105, 218, 0.15);
}
#search-cats {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 10px;
}
#search-cats button {
  font: inherit;
  font-size: 13px;
  color: #57606a;
  background: #fff;
  border: 1px solid #d0d7de;
  border-radius: 999px;
  padding: 4px 12px;
  cursor: pointer;
}
#search-cats button[aria-pressed="true"] {
  background: #0969da;
  border-color: #0969da;
  color: #fff;
  font-weight: 600;
}
#search-count { color: #57606a; font-size: 13px; margin-bottom: 16px; }
.search-hit { padding: 12px 0; border-bottom: 1px solid #eee; }
.search-hit .hit-title { font-weight: bold; }
.search-hit .hit-badge {
  display: inline-block;
  font-size: 11px;
  font-weight: 600;
  color: #0969da;
  background: #ddf4ff;
  border-radius: 999px;
  padding: 1px 8px;
  margin-right: 6px;
  vertical-align: middle;
}
.search-hit .hit-note { font-size: 14px; margin: 4px 0 0; color: #1f2328; line-height: 1.6; }
.search-hit .hit-meta { font-size: 12px; color: #57606a; margin-top: 4px; }
.search-hit mark {
  background: #fff8c5;
  color: inherit;
  padding: 0 2px;
  border-radius: 2px;
}
</style>

<input type="search" id="search-box" placeholder="キーワードを入力（例: Polars、リーク、焼きなまし）" autofocus>
<div id="search-cats" role="group" aria-label="検索対象の絞り込み">
  <button type="button" data-cat="" aria-pressed="true">すべて</button>
  <button type="button" data-cat="concept" aria-pressed="false">概念ページ</button>
  <button type="button" data-cat="solution" aria-pressed="false">コンペ解法</button>
  <button type="button" data-cat="other" aria-pressed="false">書籍・イベント・その他</button>
</div>
<div id="search-count">索引を読み込み中…</div>
<div id="search-results"></div>

<script>
(function () {
  var box = document.getElementById('search-box');
  var catsEl = document.getElementById('search-cats');
  var count = document.getElementById('search-count');
  var results = document.getElementById('search-results');
  var index = null;
  var currentCat = '';

  var params = new URLSearchParams(location.search);
  if (params.get('q')) box.value = params.get('q');
  if (params.get('cat')) currentCat = params.get('cat');

  function syncCatButtons(counts) {
    catsEl.querySelectorAll('button').forEach(function (btn) {
      var c = btn.getAttribute('data-cat');
      btn.setAttribute('aria-pressed', String(c === currentCat));
      var base = btn.getAttribute('data-label') || btn.textContent;
      btn.setAttribute('data-label', base);
      if (counts) {
        var n = c ? (counts[c] || 0) : counts.all;
        btn.textContent = base + '（' + n + '）';
      }
    });
  }
  syncCatButtons(null);

  function load() {
    if (index) return Promise.resolve(index);
    return fetch('search.json').then(function (r) { return r.json(); })
      .then(function (data) { index = data; return index; });
  }

  function esc(s) {
    return (s || '').replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  function escRegExp(s) {
    return s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  }

  function highlight(text, terms) {
    if (!text) return '';
    if (!terms || !terms.length) return esc(text);
    var sorted = terms.slice().filter(Boolean).sort(function (a, b) { return b.length - a.length; });
    if (!sorted.length) return esc(text);
    var re = new RegExp('(' + sorted.map(escRegExp).join('|') + ')', 'gi');
    var parts = text.split(re);
    return parts.map(function (part, idx) {
      return idx % 2 === 1 ? '<mark>' + esc(part) + '</mark>' : esc(part);
    }).join('');
  }

  function kindOf(e) {
    if (e.k) return e.k;
    if (e.p && e.p.indexOf('wiki/concepts/') === 0) return 'concept';
    if (e.p === 'solutions.html') return 'solution';
    return 'other';
  }

  function syncUrl(q, cat) {
    var p = new URLSearchParams();
    if (q) p.set('q', q);
    if (cat) p.set('cat', cat);
    var qs = p.toString();
    history.replaceState(null, '', location.pathname + (qs ? '?' + qs : ''));
  }

  function runSearch() {
    var rawQ = box.value.trim();
    var q = rawQ.toLowerCase();
    syncUrl(rawQ, currentCat);
    load().then(function (idx) {
      if (!q) {
        var totals = { all: idx.length, concept: 0, solution: 0, other: 0 };
        idx.forEach(function (e) { totals[kindOf(e)] = (totals[kindOf(e)] || 0) + 1; });
        syncCatButtons(totals);
        count.textContent = '全 ' + idx.length + ' 件の資料・概念解説から検索できます（スペース区切りで AND 検索）';
        results.innerHTML = '';
        return;
      }
      var terms = q.split(/\s+/).filter(Boolean);
      var matchedAll = idx.filter(function (e) {
        var hay = (e.t + ' ' + e.a + ' ' + e.pt + ' ' + e.s).toLowerCase();
        return terms.every(function (t) { return hay.indexOf(t) !== -1; });
      });
      var counts = { all: matchedAll.length, concept: 0, solution: 0, other: 0 };
      matchedAll.forEach(function (e) { counts[kindOf(e)] = (counts[kindOf(e)] || 0) + 1; });
      syncCatButtons(counts);

      var hits = currentCat ? matchedAll.filter(function (e) { return kindOf(e) === currentCat; }) : matchedAll;
      hits.sort(function (a, b) {
        var aSynth = a.u === a.p ? 1 : 0, bSynth = b.u === b.p ? 1 : 0;
        if (aSynth !== bSynth) return bSynth - aSynth;
        var aTitle = terms.every(function (t) { return a.t.toLowerCase().indexOf(t) !== -1; }) ? 1 : 0;
        var bTitle = terms.every(function (t) { return b.t.toLowerCase().indexOf(t) !== -1; }) ? 1 : 0;
        return bTitle - aTitle;
      });
      render(hits.slice(0, 100), hits.length, terms);
    }).catch(function () {
      count.textContent = '検索索引の読み込みに失敗しました。';
    });
  }

  function render(hits, total, terms) {
    count.textContent = total + ' 件ヒット' + (total > 100 ? '（先頭 100 件を表示）' : '');
    results.innerHTML = hits.map(function (e) {
      var isOverview = e.u === e.p;
      var noteText = e.a || '';
      if (isOverview && noteText.length > 220) {
        noteText = noteText.slice(0, 220) + '…';
      }
      var meta = esc(e.pt) + (e.s ? ' › ' + esc(e.s) : '');
      return '<div class="search-hit">' +
        '<div class="hit-title">' +
        (isOverview ? '<span class="hit-badge">概念解説</span>' : '') +
        '<a href="' + esc(e.u) + '">' + highlight(e.t, terms) + '</a></div>' +
        (noteText ? '<div class="hit-note">' + highlight(noteText, terms) + '</div>' : '') +
        '<div class="hit-meta">掲載: <a href="' + esc(e.p) + '">' + meta + '</a></div>' +
        '</div>';
    }).join('');
  }

  var timer = null;
  box.addEventListener('input', function () {
    clearTimeout(timer);
    timer = setTimeout(runSearch, 120);
  });

  catsEl.addEventListener('click', function (ev) {
    var btn = ev.target.closest('button[data-cat]');
    if (!btn) return;
    currentCat = btn.getAttribute('data-cat');
    runSearch();
  });

  runSearch();
})();
</script>
