(() => {
  'use strict';

  const TYPE_LABEL = {
    concept: '概念', proposition: '命题', model: '模型', case: '案例',
    counterexample: '反例', person: '人物', school: '学派', dispute: '争议',
    claim: '观点', prediction: '预测', practice: '做法', term: '术语', service: '服务'
  };
  const REL_LABEL = {
    derives: '推导出', supports: '支持', refutes: '反驳', depends: '依赖于',
    applies_to: '适用于', illustrates: '例证', critiques: '批评', proposes: '提出',
    asserts: '主张', predicts: '预测', offers: '提供', contradicts: '矛盾',
    part_of: '属于', related: '相关'
  };
  const STATUS_LABEL = { draft: '草稿', published: '已发布', reviewed: '已审核', archived: '归档' };
  const EXTRA_LABEL = {
    price: '价格', refund: '退款', target: '对象', horizon: '时间范围', status: '状态',
    start: '开始', true_start: '真正开始', employment_share: '就业占比',
    debt_total: '债务总额', consumer_debt: '四大板块债务', money_total: '货币总量',
    example_revenue: '计税示例', wes_cost: '认证费用', product: '产品', dose: '剂量',
    clearance_days: '清关周期', meaning: '含义', paid_users: '付费人数',
    surcharge: '加价', shipping: '交付方式', '樱花': '樱花', '鹰酱': '鹰酱'
  };

  const state = { q: '' };
  let DATA = null;
  let lastListHash = '#/';
  const bySlug = new Map();
  const outMap = new Map();
  const inMap = new Map();
  const topicBySlug = new Map();
  const orderMap = new Map();

  const $ = (sel, root = document) => root.querySelector(sel);
  const els = {
    searchInput: $('#searchInput'),
    clearSearch: $('#clearSearch'),
    homeView: $('#homeView'),
    topicView: $('#topicView'),
    searchView: $('#searchView'),
    stats: $('#stats'),
    topicGrid: $('#topicGrid'),
    footerCount: $('#footerCount'),
    detail: $('#detail'),
    detailPanel: $('#detailPanel'),
    searchSummary: $('#searchSummary'),
    searchResults: $('#searchResults'),
    emptyState: $('#emptyState'),
    randomBtn: $('#randomBtn'),
    themeBtn: $('#themeBtn')
  };

  const esc = (value) => String(value ?? '').replace(/[&<>"']/g, (c) => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
  }[c]));

  const stars = (n) => '★'.repeat(Math.max(0, Math.min(5, Number(n) || 0)));
  const pad2 = (n) => String(n).padStart(2, '0');

  function resetScroll() {
    if (window.scrollY) window.scrollTo(0, 0);
  }

  function setupTheme() {
    const saved = localStorage.getItem('econ-kb-theme');
    const prefersDark = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
    document.documentElement.setAttribute('data-theme', saved || (prefersDark ? 'dark' : 'light'));
    els.themeBtn.addEventListener('click', () => {
      const next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', next);
      localStorage.setItem('econ-kb-theme', next);
    });
  }

  function indexData() {
    for (const n of DATA.nodes) {
      n.aliases = n.aliases || [];
      n.tags = n.tags || [];
      n.citations = n.citations || [];
      n.assumptions = n.assumptions || [];
      n.extra = n.extra || {};
      n._search = [
        n.title, n.statement, n.body, n.boundary, n.slug,
        n.topic_title || '', n.section_title || '',
        ...n.aliases, ...n.tags, TYPE_LABEL[n.type] || ''
      ].join('\n').toLowerCase();
      bySlug.set(n.slug, n);
    }
    for (const e of DATA.edges) {
      if (!outMap.has(e.src)) outMap.set(e.src, []);
      if (!inMap.has(e.dst)) inMap.set(e.dst, []);
      outMap.get(e.src).push(e);
      inMap.get(e.dst).push(e);
    }
    DATA.topics.forEach((t, ti) => {
      const topic = Object.assign({}, t, { index: ti });
      topicBySlug.set(t.slug, topic);
      t.sections.forEach((sec, si) => {
        sec.cards.forEach((slug, ci) => {
          orderMap.set(slug, ti * 10000 + si * 100 + ci);
        });
      });
    });
  }

  function renderStats() {
    const m = DATA.meta;
    const items = [
      [m.topic_count, '个主题'],
      [m.node_count, '张知识卡片'],
      [m.edge_count, '条关联关系'],
      [m.source_count, '个出处']
    ];
    els.stats.innerHTML = items.map(([value, label]) =>
      `<div class="stat"><b>${esc(value)}</b><span>${esc(label)}</span></div>`).join('');
    els.footerCount.textContent = m.node_count;
  }

  function renderTopicGrid() {
    els.topicGrid.innerHTML = DATA.topics.map((t, i) => `
      <a class="topic-card topic-${esc(t.slug)}" href="#/topic/${encodeURIComponent(t.slug)}">
        <div class="topic-top">
          <span class="topic-num">TOPIC ${pad2(i + 1)}</span>
          <span class="topic-count">${t.count} 张卡片 · ${t.sections.length} 章</span>
        </div>
        <h2>${esc(t.title)}</h2>
        <p class="topic-sub">${esc(t.subtitle)}</p>
        <p class="topic-desc">${esc(t.description)}</p>
        <div class="topic-logic">${esc(t.logic)}</div>
        <div class="topic-sections">
          ${t.sections.map((s, si) => `<span class="topic-section-chip"><b>${si + 1}</b>${esc(s.title)}</span>`).join('')}
        </div>
        <span class="topic-enter">进入主题 →</span>
      </a>`).join('');
  }

  function outlineCardHTML(n, numberLabel, showTopic) {
    if (!n) return '';
    const statusBadge = n.status && n.status !== 'published'
      ? `<span class="status ${esc(n.status)}">${esc(STATUS_LABEL[n.status] || n.status)}</span>`
      : '';
    const tags = n.tags.slice(0, 4).map((t) => `<span class="tag">${esc(t)}</span>`).join('');
    const topicTag = showTopic && n.topic_title
      ? `<span class="tag">${esc(n.topic_title)}</span>`
      : '';
    return `
      <a class="outline-card t-${esc(n.type)}" href="#/card/${encodeURIComponent(n.slug)}">
        <span class="outline-num">${esc(numberLabel)}</span>
        <span class="outline-body">
          <span class="card-top">
            <span class="pill t-${esc(n.type)}">${esc(TYPE_LABEL[n.type] || n.type)}</span>
            ${statusBadge}
            <span class="stars" aria-label="重要度 ${n.importance}">${stars(n.importance)}</span>
          </span>
          <span class="outline-title">${esc(n.title)}</span>
          <span class="outline-statement">${esc(n.statement)}</span>
          ${(tags || topicTag) ? `<span class="outline-tags">${topicTag}${tags}</span>` : ''}
        </span>
      </a>`;
  }

  function showHome() {
    els.homeView.hidden = false;
    els.topicView.hidden = true;
    els.searchView.hidden = true;
    renderTopicGrid();
    lastListHash = '#/';
    document.title = '经济人知识库';
  }

  function showTopic(slug) {
    const topic = topicBySlug.get(slug);
    if (!topic) { showHome(); return; }
    let html = `
      <div class="topic-page topic-${esc(topic.slug)}">
        <a class="back-link" href="#/">← 全部主题</a>
        <p class="eyebrow">TOPIC ${pad2(topic.index + 1)} · ${topic.count} 张卡片</p>
        <h1 class="topic-title">${esc(topic.title)}</h1>
        <p class="topic-sub">${esc(topic.subtitle)}</p>
        <p class="topic-desc">${esc(topic.description)}</p>
        <div class="logic-chain">
          <span class="logic-label">阅读逻辑</span>
          <span class="logic-text">${esc(topic.logic)}</span>
        </div>
        <div class="chapter-list">`;
    topic.sections.forEach((sec, si) => {
      html += `
          <section class="chapter">
            <div class="chapter-head">
              <span class="chapter-num">${pad2(si + 1)}</span>
              <div class="chapter-head-text">
                <h2>${esc(sec.title)}</h2>
                <p>${esc(sec.summary)}</p>
              </div>
            </div>
            <div class="outline-list">
              ${sec.cards.map((s, ci) => outlineCardHTML(bySlug.get(s), `${si + 1}.${ci + 1}`, false)).join('')}
            </div>
          </section>`;
    });
    html += `
        </div>
      </div>`;
    els.topicView.innerHTML = html;
    els.homeView.hidden = true;
    els.topicView.hidden = false;
    els.searchView.hidden = true;
    lastListHash = `#/topic/${topic.slug}`;
    document.title = `${topic.title} · 经济人知识库`;
    resetScroll();
  }

  function searchNodes(q) {
    const terms = q.toLowerCase().split(/\s+/).filter(Boolean);
    return DATA.nodes
      .filter((n) => terms.every((t) => n._search.includes(t)))
      .sort((a, b) => (orderMap.get(a.slug) ?? 999999) - (orderMap.get(b.slug) ?? 999999));
  }

  function showSearch() {
    const q = state.q.trim();
    const list = searchNodes(q);
    els.searchSummary.innerHTML = `
      <p class="eyebrow">SEARCH</p>
      <h1 class="search-title">搜索「${esc(q)}」</h1>
      <p class="search-meta">找到 ${list.length} 张卡片（共 ${DATA.nodes.length} 张）</p>`;
    els.searchResults.innerHTML = list.map((n, i) => outlineCardHTML(n, pad2(i + 1), true)).join('');
    els.emptyState.hidden = list.length > 0;
    els.homeView.hidden = true;
    els.topicView.hidden = true;
    els.searchView.hidden = false;
    document.title = `搜索：${q} · 经济人知识库`;
    resetScroll();
  }

  function renderView() {
    const q = state.q.trim();
    els.clearSearch.hidden = !q;
    if (q) { showSearch(); return; }
    route();
  }

  function extraRows(extra) {
    return Object.entries(extra).map(([key, value]) => {
      const shown = typeof value === 'object' && value !== null ? JSON.stringify(value) : String(value);
      return `<dt>${esc(EXTRA_LABEL[key] || key)}</dt><dd>${esc(shown)}</dd>`;
    }).join('');
  }

  function citationHTML(c) {
    const meta = [c.author, c.year, c.publisher, c.locator].filter(Boolean).join(' · ');
    const quote = c.quote ? `<span class="cite-meta">引文：${esc(c.quote)}</span>` : '';
    return `<li class="cite-item">
      <span class="cite-title">${esc(c.source_title)}</span>
      <span class="cite-meta">${esc(meta)}</span>${quote}
    </li>`;
  }

  function relationList(edges, direction) {
    if (!edges.length) return '';
    const items = edges.map((e) => {
      const otherSlug = direction === 'out' ? e.dst : e.src;
      const other = bySlug.get(otherSlug);
      if (!other) return '';
      const note = e.note ? `<span class="rel-note">${esc(e.note)}</span>` : '';
      return `<li class="rel-item">
        <a href="#/card/${encodeURIComponent(other.slug)}">
          <span class="rel-tag">${esc(REL_LABEL[e.rel] || e.rel)}</span>
          <span><span class="rel-title">${esc(other.title)}</span>${note}</span>
        </a>
      </li>`;
    }).join('');
    if (!items) return '';
    const heading = direction === 'out' ? '本卡 → 他卡' : '他卡 → 本卡';
    return `<p class="rel-heading">${heading}</p><ul class="rel-list">${items}</ul>`;
  }

  function detailHTML(n) {
    const out = (outMap.get(n.slug) || []).slice().sort((a, b) =>
      ((bySlug.get(a.dst) || {}).title || '').localeCompare((bySlug.get(b.dst) || {}).title || '', 'zh'));
    const inc = (inMap.get(n.slug) || []).slice().sort((a, b) =>
      ((bySlug.get(a.src) || {}).title || '').localeCompare((bySlug.get(b.src) || {}).title || '', 'zh'));

    const sections = [];
    if (n.assumptions.length) {
      sections.push(`<section class="detail-section"><h3>前提假设</h3>
        <ul>${n.assumptions.map((a) => `<li>${esc(a)}</li>`).join('')}</ul></section>`);
    }
    if (n.boundary) {
      sections.push(`<section class="detail-section"><h3>适用边界 / 反例</h3>
        <div class="boundary-box">${esc(n.boundary)}</div></section>`);
    }
    if (Object.keys(n.extra).length) {
      sections.push(`<section class="detail-section"><h3>附加字段</h3>
        <dl class="kv">${extraRows(n.extra)}</dl></section>`);
    }
    if (n.aliases.length || n.tags.length) {
      const pills = [
        ...n.tags.map((t) => `<span class="tag">${esc(t)}</span>`),
        ...n.aliases.map((a) => `<span class="tag">别名：${esc(a)}</span>`)
      ].join('');
      sections.push(`<section class="detail-section"><h3>标签与别名</h3>
        <div class="inline-tags">${pills}</div></section>`);
    }
    if (n.citations.length) {
      sections.push(`<section class="detail-section"><h3>出处</h3>
        <ul class="cite-list">${n.citations.map(citationHTML).join('')}</ul></section>`);
    }
    if (out.length || inc.length) {
      sections.push(`<section class="detail-section"><h3>关系</h3>
        ${relationList(out, 'out')}${relationList(inc, 'in')}</section>`);
    }

    const body = n.body
      ? `<section class="detail-section"><h3>正文</h3><p class="detail-body-text">${esc(n.body)}</p></section>`
      : '';
    const topicLink = n.topic_slug
      ? `<div class="detail-topic"><a href="#/topic/${encodeURIComponent(n.topic_slug)}">${esc(n.topic_title || '')}</a><span>·</span><span>${esc(n.section_title || '')}</span></div>`
      : '';

    return `
      <div class="detail-top">
        <span class="detail-top-label">CARD DETAIL</span>
        <button class="detail-close" type="button" data-close aria-label="关闭详情">×</button>
      </div>
      <div class="detail-body">
        <div class="detail-meta">
          <span class="pill t-${esc(n.type)}">${esc(TYPE_LABEL[n.type] || n.type)}</span>
          <span class="status ${esc(n.status)}">${esc(STATUS_LABEL[n.status] || n.status)}</span>
          <span class="stars" aria-label="重要度 ${n.importance}">${stars(n.importance)}</span>
        </div>
        <h2 class="detail-title">${esc(n.title)}</h2>
        ${topicLink}
        <p class="detail-statement">${esc(n.statement)}</p>
        ${body}
        ${sections.join('')}
      </div>`;
  }

  function openDetail(slug) {
    const n = bySlug.get(slug);
    if (n) {
      els.detailPanel.innerHTML = detailHTML(n);
      document.title = `${n.title} · 经济人知识库`;
    } else {
      els.detailPanel.innerHTML = `
        <div class="detail-top">
          <span class="detail-top-label">CARD DETAIL</span>
          <button class="detail-close" type="button" data-close aria-label="关闭详情">×</button>
        </div>
        <div class="detail-body"><p class="empty">未找到卡片：${esc(slug)}</p></div>`;
      document.title = '未找到卡片 · 经济人知识库';
    }
    els.detail.classList.add('open');
    els.detail.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
    els.detailPanel.scrollTop = 0;
    const closeBtn = $('.detail-close', els.detailPanel);
    if (closeBtn) closeBtn.focus({ preventScroll: true });
  }

  function closeDetail() {
    els.detail.classList.remove('open');
    els.detail.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
  }

  function goBackFromDetail() {
    if (location.hash.startsWith('#/card/')) {
      location.hash = lastListHash || '#/';
    } else {
      closeDetail();
    }
  }

  function route() {
    const cardMatch = location.hash.match(/^#\/card\/(.+)$/);
    if (cardMatch) {
      const slug = decodeURIComponent(cardMatch[1]);
      const n = bySlug.get(slug);
      if (n && lastListHash === '#/' && !state.q.trim()) {
        showTopic(n.topic_slug);
      }
      openDetail(slug);
      return;
    }
    closeDetail();
    if (state.q.trim()) { showSearch(); return; }
    const topicMatch = location.hash.match(/^#\/topic\/(.+)$/);
    if (topicMatch) {
      const slug = decodeURIComponent(topicMatch[1]);
      if (topicBySlug.has(slug)) { showTopic(slug); return; }
    }
    showHome();
  }

  function clearSearchState() {
    state.q = '';
    els.searchInput.value = '';
    els.clearSearch.hidden = true;
  }

  function bindEvents() {
    els.searchInput.addEventListener('input', () => {
      state.q = els.searchInput.value;
      renderView();
    });
    els.clearSearch.addEventListener('click', () => {
      clearSearchState();
      renderView();
    });
    els.randomBtn.addEventListener('click', () => {
      if (!DATA.nodes.length) return;
      const pick = DATA.nodes[Math.floor(Math.random() * DATA.nodes.length)];
      location.hash = `#/card/${encodeURIComponent(pick.slug)}`;
    });
    els.detail.addEventListener('click', (ev) => {
      if (ev.target.closest('[data-close]')) goBackFromDetail();
    });
    els.detailPanel.addEventListener('click', (ev) => {
      const topicLink = ev.target.closest('a[href^="#/topic/"]');
      if (topicLink) clearSearchState();
    });
    document.querySelectorAll('a[href="#/"]').forEach((a) => {
      a.addEventListener('click', () => {
        if (state.q) {
          clearSearchState();
          renderView();
        }
      });
    });
    document.addEventListener('keydown', (ev) => {
      const tag = (ev.target && ev.target.tagName) || '';
      const typing = tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT';
      if (ev.key === '/' && !typing && !els.detail.classList.contains('open')) {
        ev.preventDefault();
        els.searchInput.focus();
        els.searchInput.select();
      }
      if (ev.key === 'Escape' && els.detail.classList.contains('open')) {
        goBackFromDetail();
      }
    });
    window.addEventListener('hashchange', route);
  }

  async function init() {
    setupTheme();
    try {
      const res = await fetch('./data.json', { cache: 'no-store' });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      DATA = await res.json();
    } catch (err) {
      els.homeView.hidden = false;
      els.topicGrid.innerHTML = `<p class="empty">数据加载失败：${esc(err.message)}<br>请通过 HTTP 访问本站点（GitHub Pages 或本地 python3 -m http.server）。</p>`;
      return;
    }
    indexData();
    renderStats();
    renderTopicGrid();
    bindEvents();
    route();
  }

  init();
})();
