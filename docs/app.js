(() => {
  'use strict';

  const TYPE_ORDER = [
    'concept', 'proposition', 'model', 'case', 'counterexample', 'person', 'school', 'dispute',
    'claim', 'prediction', 'practice', 'term', 'service'
  ];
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

  const state = { q: '', type: '', status: '', tag: '' };
  let DATA = null;
  const bySlug = new Map();
  const outMap = new Map();
  const inMap = new Map();

  const $ = (sel, root = document) => root.querySelector(sel);
  const els = {
    searchInput: $('#searchInput'),
    statusFilter: $('#statusFilter'),
    tagFilter: $('#tagFilter'),
    typeChips: $('#typeChips'),
    clearBtn: $('#clearBtn'),
    resultCount: $('#resultCount'),
    cardGrid: $('#cardGrid'),
    emptyState: $('#emptyState'),
    stats: $('#stats'),
    footerCount: $('#footerCount'),
    detail: $('#detail'),
    detailPanel: $('#detailPanel'),
    randomBtn: $('#randomBtn'),
    themeBtn: $('#themeBtn')
  };

  const esc = (value) => String(value ?? '').replace(/[&<>"']/g, (c) => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
  }[c]));

  const stars = (n) => '★'.repeat(Math.max(0, Math.min(5, Number(n) || 0)));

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
  }

  function renderStats() {
    const m = DATA.meta;
    const items = [
      [m.node_count, '张知识卡片'],
      [m.edge_count, '条关联关系'],
      [m.source_count, '个出处'],
      [m.draft_count, '张草稿待审']
    ];
    els.stats.innerHTML = items.map(([value, label]) =>
      `<div class="stat"><b>${esc(value)}</b><span>${esc(label)}</span></div>`).join('');
    els.footerCount.textContent = m.node_count;
  }

  function typeCounts() {
    const counts = { all: DATA.nodes.length };
    for (const n of DATA.nodes) counts[n.type] = (counts[n.type] || 0) + 1;
    return counts;
  }

  function renderTypeChips() {
    const counts = typeCounts();
    const chips = [{ type: '', label: '全部', count: counts.all }];
    for (const type of TYPE_ORDER) {
      if (counts[type]) chips.push({ type, label: TYPE_LABEL[type] || type, count: counts[type] });
    }
    els.typeChips.innerHTML = chips.map((c) => `
      <button class="chip${state.type === c.type ? ' active' : ''}" type="button"
              role="tab" aria-selected="${state.type === c.type}" data-type="${esc(c.type)}">
        ${esc(c.label)}<span class="n">${c.count}</span>
      </button>`).join('');
  }

  function renderTagOptions() {
    const counts = new Map();
    for (const n of DATA.nodes) {
      for (const tag of n.tags) counts.set(tag, (counts.get(tag) || 0) + 1);
    }
    const tags = [...counts.entries()].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0], 'zh'));
    els.tagFilter.innerHTML = '<option value="">全部标签</option>' +
      tags.map(([tag, count]) => `<option value="${esc(tag)}">${esc(tag)}（${count}）</option>`).join('');
  }

  function filteredNodes() {
    const terms = state.q.trim().toLowerCase().split(/\s+/).filter(Boolean);
    return DATA.nodes.filter((n) => {
      if (state.type && n.type !== state.type) return false;
      if (state.status && n.status !== state.status) return false;
      if (state.tag && !n.tags.includes(state.tag)) return false;
      if (terms.length && !terms.every((t) => n._search.includes(t))) return false;
      return true;
    });
  }

  function cardHTML(n) {
    const statusBadge = n.status && n.status !== 'published'
      ? `<span class="status ${esc(n.status)}">${esc(STATUS_LABEL[n.status] || n.status)}</span>`
      : '';
    const tags = n.tags.slice(0, 4).map((t) => `<span class="tag">${esc(t)}</span>`).join('');
    return `
      <a class="card t-${esc(n.type)}" href="#/card/${encodeURIComponent(n.slug)}">
        <div class="card-top">
          <span class="pill t-${esc(n.type)}">${esc(TYPE_LABEL[n.type] || n.type)}</span>
          ${statusBadge}
          <span class="stars" aria-label="重要度 ${n.importance}">${stars(n.importance)}</span>
        </div>
        <h3 class="card-title">${esc(n.title)}</h3>
        <p class="card-statement">${esc(n.statement)}</p>
        ${tags ? `<div class="card-foot">${tags}</div>` : ''}
      </a>`;
  }

  function renderList() {
    const list = filteredNodes();
    els.cardGrid.innerHTML = list.map(cardHTML).join('');
    els.emptyState.hidden = list.length > 0;
    els.resultCount.textContent = `显示 ${list.length} / ${DATA.nodes.length} 张`;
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
    if (document.title !== '经济人知识库') document.title = '经济人知识库';
  }

  function route() {
    const match = location.hash.match(/^#\/card\/(.+)$/);
    if (match) openDetail(decodeURIComponent(match[1]));
    else closeDetail();
  }

  function bindEvents() {
    els.searchInput.addEventListener('input', () => {
      state.q = els.searchInput.value;
      renderList();
    });
    els.statusFilter.addEventListener('change', () => {
      state.status = els.statusFilter.value;
      renderList();
    });
    els.tagFilter.addEventListener('change', () => {
      state.tag = els.tagFilter.value;
      renderList();
    });
    els.typeChips.addEventListener('click', (ev) => {
      const btn = ev.target.closest('.chip');
      if (!btn) return;
      state.type = btn.dataset.type || '';
      renderTypeChips();
      renderList();
    });
    els.clearBtn.addEventListener('click', () => {
      state.q = ''; state.type = ''; state.status = ''; state.tag = '';
      els.searchInput.value = '';
      els.statusFilter.value = '';
      els.tagFilter.value = '';
      renderTypeChips();
      renderList();
    });
    els.randomBtn.addEventListener('click', () => {
      let pool = filteredNodes();
      if (!pool.length) pool = DATA.nodes;
      if (!pool.length) return;
      const pick = pool[Math.floor(Math.random() * pool.length)];
      location.hash = `#/card/${encodeURIComponent(pick.slug)}`;
    });
    els.detail.addEventListener('click', (ev) => {
      if (ev.target.closest('[data-close]')) location.hash = '#/';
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
        location.hash = '#/';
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
      els.cardGrid.innerHTML = `<p class="empty">数据加载失败：${esc(err.message)}<br>请通过 HTTP 访问本站点（GitHub Pages 或本地 python3 -m http.server）。</p>`;
      return;
    }
    indexData();
    renderStats();
    renderTypeChips();
    renderTagOptions();
    bindEvents();
    renderList();
    route();
  }

  init();
})();
