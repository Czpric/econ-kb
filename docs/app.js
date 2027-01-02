(() => {
  'use strict';

  const TYPE_LABEL = {
    concept: '概念', proposition: '命题', model: '模型', theory: '理论', case: '案例',
    counterexample: '反例', person: '人物', school: '学派', dispute: '争议',
    claim: '观点', prediction: '预测', practice: '做法', term: '术语', service: '服务'
  };
  const REL_LABEL = {
    derives: '推导出', supports: '支持', refutes: '反驳', depends: '依赖于',
    applies_to: '适用于', illustrates: '例证', critiques: '批评', proposes: '提出',
    asserts: '主张', predicts: '预测', offers: '提供', contradicts: '矛盾',
    part_of: '属于', related: '相关', contains: '包含', causes: '导致',
    promotes: '促进', inhibits: '抑制', prerequisite: '前提', contrasts: '对比'
  };
  const STATUS_LABEL = { draft: '草稿', published: '已发布', reviewed: '已审核', archived: '归档' };
  const EXTRA_LABEL = {
    price: '价格', refund: '退款', target: '对象', horizon: '时间范围', status: '状态',
    start: '开始', true_start: '真正开始', employment_share: '就业占比',
    debt_total: '债务总额', consumer_debt: '四大板块债务', money_total: '货币总量',
    example_revenue: '计税示例', wes_cost: '认证费用', product: '产品', dose: '剂量',
    clearance_days: '清关周期', meaning: '含义', paid_users: '付费人数',
    surcharge: '加价', shipping: '交付方式', quota: '名额', min_degree: '最低学历',
    evidence: '证据等级', audio: '来源音频', report_id: '报告编号'
  };

  const state = { q: '', appendixPart: '', appendixChapter: '' };
  const API_MODE = !!document.querySelector('meta[name="kb-api"]');
  const DATA_PATHS = API_MODE
    ? {
        index: './api/index',
        library: './api/library',
        search: './api/search-index',
        chapter: (slug) => `./api/chapters/${encodeURIComponent(slug)}`
      }
    : {
        index: './data/index.json',
        library: './data/library.json',
        search: './data/search-index.json',
        chapter: (slug) => `./data/chapters/${encodeURIComponent(slug)}.json`
      };
  let DATA = { meta: null, book: null, nodes: [], edges: [] };
  let lastListHash = '#/';
  let routeSeq = 0;
  let searchRequestId = 0;
  let libraryLoaded = false;
  let libraryPromise = null;
  let searchIndexLoaded = false;
  let searchIndexPromise = null;
  const chapterBodyCache = new Map();
  const chapterBodyPromises = new Map();

  const bySlug = new Map();
  const outMap = new Map();
  const inMap = new Map();
  const partBySlug = new Map();
  const chapterBySlug = new Map();
  const nodeChapterMap = new Map();
  const nodeOrder = new Map();
  const flatChapters = [];

  const $ = (sel, root = document) => root.querySelector(sel);
  const els = {
    searchInput: $('#searchInput'),
    clearSearch: $('#clearSearch'),
    homeView: $('#homeView'),
    partView: $('#partView'),
    chapterView: $('#chapterView'),
    appendixView: $('#appendixView'),
    searchView: $('#searchView'),
    stats: $('#stats'),
    toc: $('#toc'),
    footerCount: $('#footerCount'),
    detail: $('#detail'),
    detailPanel: $('#detailPanel'),
    searchSummary: $('#searchSummary'),
    searchResults: $('#searchResults'),
    emptyState: $('#emptyState'),
    randomBtn: $('#randomBtn'),
    themeBtn: $('#themeBtn'),
    sidebar: $('#siteSidebar'),
    sidebarNav: $('#sidebarNav'),
    menuBtn: $('#menuBtn'),
    sidebarClose: $('#sidebarClose'),
    sidebarOverlay: $('#sidebarOverlay'),
    fontMinus: $('#fontMinus'),
    fontPlus: $('#fontPlus')
  };

  const esc = (value) => String(value ?? '').replace(/[&<>"']/g, (c) => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
  }[c]));

  const stars = (n) => '★'.repeat(Math.max(0, Math.min(5, Number(n) || 0)));
  const pad2 = (n) => String(n).padStart(2, '0');

  function resetScroll() {
    if (window.scrollY) window.scrollTo(0, 0);
  }

  async function fetchJSON(url) {
    const res = await fetch(url, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return res.json();
  }

  function ensureLibrary() {
    if (libraryLoaded) return Promise.resolve();
    if (!libraryPromise) {
      libraryPromise = fetchJSON(DATA_PATHS.library).then((data) => {
        DATA.nodes = data.nodes || [];
        DATA.edges = data.edges || [];
        indexLibrary();
        libraryLoaded = true;
      }).catch((err) => {
        libraryPromise = null;
        throw err;
      });
    }
    return libraryPromise;
  }

  function ensureSearchIndex() {
    if (searchIndexLoaded) return Promise.resolve();
    if (!searchIndexPromise) {
      searchIndexPromise = fetchJSON(DATA_PATHS.search).then((data) => {
        for (const entry of data.chapters || []) {
          const info = chapterBySlug.get(entry.slug);
          if (info) info.chapter._search = String(entry.text || '').toLowerCase();
        }
        searchIndexLoaded = true;
      }).catch((err) => {
        searchIndexPromise = null;
        throw err;
      });
    }
    return searchIndexPromise;
  }

  function loadChapterBody(slug) {
    if (chapterBodyCache.has(slug)) return Promise.resolve(chapterBodyCache.get(slug));
    if (chapterBodyPromises.has(slug)) return chapterBodyPromises.get(slug);
    const promise = fetchJSON(DATA_PATHS.chapter(slug))
      .then((data) => {
        const body = data.body_html || '';
        chapterBodyCache.set(slug, body);
        chapterBodyPromises.delete(slug);
        return body;
      })
      .catch((err) => {
        chapterBodyPromises.delete(slug);
        throw err;
      });
    chapterBodyPromises.set(slug, promise);
    return promise;
  }

  function prefetchChapter(slug) {
    if (!slug || chapterBodyCache.has(slug)) return;
    loadChapterBody(slug).catch(() => {});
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

  const FONT_SIZES = ['sm', 'md', 'lg', 'xl'];
  const SIDEBAR_COLLAPSED_KEY = 'econ-kb-sidebar-collapsed';
  const SIDEBAR_TOPICS_KEY = 'econ-kb-sidebar-collapsed-topics';
  const isMobileSidebar = () => (window.matchMedia
    ? window.matchMedia('(max-width: 980px)').matches
    : window.innerWidth <= 980);

  function setupFontSize() {
    const saved = localStorage.getItem('econ-kb-font-size');
    const current = FONT_SIZES.includes(saved) ? saved : 'md';
    document.documentElement.setAttribute('data-reading-size', current);
    const step = (direction) => {
      const now = FONT_SIZES.indexOf(document.documentElement.getAttribute('data-reading-size') || 'md');
      const next = Math.max(0, Math.min(FONT_SIZES.length - 1, now + direction));
      const value = FONT_SIZES[next];
      document.documentElement.setAttribute('data-reading-size', value);
      localStorage.setItem('econ-kb-font-size', value);
    };
    if (els.fontMinus) els.fontMinus.addEventListener('click', () => step(-1));
    if (els.fontPlus) els.fontPlus.addEventListener('click', () => step(1));
  }

  function renderSidebar() {
    if (!els.sidebarNav || !DATA.book) return;
    const collapsed = getCollapsedTopics();
    const parts = DATA.book.parts.map((part) => {
      const isCollapsed = collapsed.has(part.slug);
      return `
      <section class="sidebar-part${isCollapsed ? ' collapsed' : ''}" data-section-topic="${esc(part.slug)}">
        <div class="sidebar-part-row">
          <button class="sidebar-disclosure" type="button" data-toggle-topic="${esc(part.slug)}" aria-expanded="${!isCollapsed}" aria-label="展开或收起 ${esc(part.title)}">
            <svg viewBox="0 0 12 12" width="12" height="12" aria-hidden="true"><path d="M2.5 4.25 6 7.75l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>
          </button>
          <a class="sidebar-part-link" href="#/part/${encodeURIComponent(part.slug)}" data-topic-slug="${esc(part.slug)}">第 ${part.order} 篇 · ${esc(part.title)}</a>
        </div>
        <ol class="sidebar-chapters">
          ${part.chapters.map((c) => `
            <li><a class="sidebar-chapter-link" href="#/chapter/${encodeURIComponent(c.slug)}" data-chapter-slug="${esc(c.slug)}">
              <span class="sidebar-chapter-num">${pad2(c.number)}</span><span>${esc(c.title)}</span>
            </a></li>`).join('')}
        </ol>
      </section>`;
    }).join('');
    els.sidebarNav.innerHTML = `
      <a class="sidebar-link" href="#/" data-sidebar="home">首页</a>
      <a class="sidebar-link" href="#/appendix" data-sidebar="appendix">知识索引</a>
      <div class="sidebar-heading-row">
        <span class="sidebar-heading">知识专题</span>
        <button class="sidebar-collapse-all" id="sidebarCollapseAll" type="button">收起</button>
      </div>
      ${parts}`;
    updateSidebarCollapseAllLabel();
  }

  function getCollapsedTopics() {
    try {
      return new Set(JSON.parse(localStorage.getItem(SIDEBAR_TOPICS_KEY) || '[]'));
    } catch (err) {
      return new Set();
    }
  }

  function saveCollapsedTopics(set) {
    try {
      localStorage.setItem(SIDEBAR_TOPICS_KEY, JSON.stringify([...set]));
    } catch (err) {}
  }

  function updateSidebarCollapseAllLabel() {
    if (!els.sidebarNav) return;
    const button = $('#sidebarCollapseAll', els.sidebarNav);
    if (!button) return;
    const sections = [...els.sidebarNav.querySelectorAll('.sidebar-part')];
    const allCollapsed = sections.length > 0 && sections.every((section) => section.classList.contains('collapsed'));
    button.textContent = allCollapsed ? '展开' : '收起';
    button.setAttribute('aria-label', allCollapsed ? '展开全部专题' : '收起全部专题');
  }

  function getTopicSection(slug) {
    if (!els.sidebarNav) return null;
    return [...els.sidebarNav.querySelectorAll('.sidebar-part')]
      .find((section) => section.dataset.sectionTopic === slug) || null;
  }

  function setTopicCollapsed(slug, collapsed) {
    const section = getTopicSection(slug);
    if (!section) return;
    section.classList.toggle('collapsed', collapsed);
    const button = section.querySelector('[data-toggle-topic]');
    if (button) button.setAttribute('aria-expanded', String(!collapsed));
    const states = getCollapsedTopics();
    if (collapsed) states.add(slug); else states.delete(slug);
    saveCollapsedTopics(states);
    updateSidebarCollapseAllLabel();
  }

  function toggleTopic(slug) {
    const section = getTopicSection(slug);
    if (!section) return;
    setTopicCollapsed(slug, !section.classList.contains('collapsed'));
  }

  function toggleAllTopics() {
    if (!els.sidebarNav) return;
    const sections = [...els.sidebarNav.querySelectorAll('.sidebar-part')];
    if (!sections.length) return;
    const allCollapsed = sections.every((section) => section.classList.contains('collapsed'));
    const states = getCollapsedTopics();
    for (const section of sections) {
      const slug = section.dataset.sectionTopic;
      const shouldCollapse = !allCollapsed;
      section.classList.toggle('collapsed', shouldCollapse);
      const button = section.querySelector('[data-toggle-topic]');
      if (button) button.setAttribute('aria-expanded', String(!shouldCollapse));
      if (shouldCollapse) states.add(slug); else states.delete(slug);
    }
    saveCollapsedTopics(states);
    updateSidebarCollapseAllLabel();
  }

  function updateSidebarActive() {
    if (!els.sidebarNav) return;
    els.sidebarNav.querySelectorAll('.active').forEach((el) => el.classList.remove('active'));
    if (state.q.trim()) return;
    const hash = location.hash || '#/';
    const mark = (selector) => {
      const el = els.sidebarNav.querySelector(selector);
      if (el) el.classList.add('active');
    };
    if (!hash || hash === '#/') { mark('[data-sidebar="home"]'); return; }
    if (hash === '#/appendix') { mark('[data-sidebar="appendix"]'); return; }
    const chapterMatch = hash.match(/^#\/(?:chapter|article)\/(.+)$/);
    if (chapterMatch) {
      const slug = decodeURIComponent(chapterMatch[1]);
      mark(`[data-chapter-slug="${slug}"]`);
      const info = chapterBySlug.get(slug);
      if (info) {
        mark(`[data-topic-slug="${info.part.slug}"]`);
        setTopicCollapsed(info.part.slug, false);
      }
      return;
    }
    const partMatch = hash.match(/^#\/(?:part|topic)\/(.+)$/);
    if (partMatch) {
      const slug = decodeURIComponent(partMatch[1]);
      mark(`[data-topic-slug="${slug}"]`);
      setTopicCollapsed(slug, false);
    }
  }

  function updateSidebarMenuButton() {
    if (!els.menuBtn) return;
    const mobile = isMobileSidebar();
    const collapsed = !mobile && document.body.classList.contains('sidebar-collapsed');
    const expanded = mobile ? document.body.classList.contains('sidebar-open') : !collapsed;
    els.menuBtn.setAttribute('aria-expanded', String(expanded));
    const label = mobile ? (expanded ? '关闭导航' : '打开导航') : (collapsed ? '显示目录' : '隐藏目录');
    els.menuBtn.setAttribute('aria-label', label);
    els.menuBtn.setAttribute('title', label);
  }

  function openSidebar() {
    document.body.classList.add('sidebar-open');
    if (els.sidebarOverlay) els.sidebarOverlay.hidden = false;
    updateSidebarMenuButton();
  }

  function closeSidebar() {
    document.body.classList.remove('sidebar-open');
    if (els.sidebarOverlay) els.sidebarOverlay.hidden = true;
    updateSidebarMenuButton();
  }

  function toggleSidebar() {
    if (isMobileSidebar()) {
      if (document.body.classList.contains('sidebar-open')) closeSidebar();
      else openSidebar();
      return;
    }
    const collapsed = document.body.classList.toggle('sidebar-collapsed');
    try {
      localStorage.setItem(SIDEBAR_COLLAPSED_KEY, collapsed ? '1' : '0');
    } catch (err) {}
    updateSidebarMenuButton();
  }

  function setupSidebarCollapsed() {
    try {
      if (!isMobileSidebar() && localStorage.getItem(SIDEBAR_COLLAPSED_KEY) === '1') {
        document.body.classList.add('sidebar-collapsed');
      }
    } catch (err) {}
    updateSidebarMenuButton();
    if (window.matchMedia) {
      const mq = window.matchMedia('(max-width: 980px)');
      const onChange = () => {
        closeSidebar();
        updateSidebarMenuButton();
      };
      if (mq.addEventListener) mq.addEventListener('change', onChange);
      else if (mq.addListener) mq.addListener(onChange);
    }
  }

  function indexBook() {
    let order = 0;
    for (const part of DATA.book.parts) {
      const uniqueCards = new Set();
      partBySlug.set(part.slug, part);
      for (const chapter of part.chapters) {
        chapter._search = '';
        chapter._part = part;
        chapterBySlug.set(chapter.slug, { chapter, part });
        flatChapters.push({ part, chapter });
        for (const cardSlug of chapter.cards || []) {
          uniqueCards.add(cardSlug);
          if (!nodeOrder.has(cardSlug)) nodeOrder.set(cardSlug, order++);
          nodeChapterMap.set(cardSlug, { part, chapter });
        }
      }
      part._cardCount = uniqueCards.size;
    }
  }

  function indexLibrary() {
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
  }

  function renderStats() {
    const m = DATA.meta;
    const items = [
      [m.topic_count, '专题'],
      [m.chapter_count, '文章'],
      [m.node_count, '知识记录'],
      [m.source_count, '个出处']
    ];
    els.stats.innerHTML = items.map(([value, label]) =>
      `<div class="stat"><b>${esc(value)}</b><span>${esc(label)}</span></div>`).join('');
    els.footerCount.textContent = m.node_count;
  }

  function renderToc() {
    els.toc.innerHTML = DATA.book.parts.map((part) => {
      const count = part.chapters.length;
      return `
        <section class="toc-part">
          <div class="toc-part-head">
            <span class="toc-part-num">第 ${part.order} 篇</span>
            <div class="toc-part-info">
              <a class="toc-part-title" href="#/part/${encodeURIComponent(part.slug)}">${esc(part.title)}</a>
              <p class="toc-part-sub">${esc(part.subtitle)}</p>
            </div>
            <span class="toc-part-count">${count} 章 · ${part._cardCount} 张卡片</span>
          </div>
          <p class="toc-part-desc">${esc(part.description)}</p>
          <div class="toc-logic">${esc(part.logic)}</div>
          <ol class="toc-chapters">
            ${part.chapters.map((c, i) => `
              <li><a href="#/chapter/${encodeURIComponent(c.slug)}">
                <span class="toc-ch-num">${pad2(i + 1)}</span>
                <span class="toc-ch-body">
                  <span class="toc-ch-title">${esc(c.title)}</span>
                  <span class="toc-ch-thesis">${esc(c.thesis)}</span>
                </span>
              </a></li>`).join('')}
          </ol>
        </section>`;
    }).join('');
  }

  function showHome() {
    els.homeView.hidden = false;
    els.partView.hidden = true;
    els.chapterView.hidden = true;
    els.appendixView.hidden = true;
    els.searchView.hidden = true;
    renderToc();
    lastListHash = '#/';
    document.title = 'KairoTrek · 开悟';
    updateSidebarActive();
  }

  function showPart(slug) {
    const part = partBySlug.get(slug);
    if (!part) { showHome(); return; }
    els.partView.innerHTML = `
      <a class="back-link" href="#/">← 目录</a>
      <p class="eyebrow">第 ${part.order} 篇</p>
      <h1 class="page-title">${esc(part.title)}</h1>
      <p class="part-sub">${esc(part.subtitle)}</p>
      <p class="page-desc">${esc(part.description)}</p>
      <div class="logic-chain">
        <span class="logic-label">本篇线索</span>
        <span class="logic-text">${esc(part.logic)}</span>
      </div>
      <div class="chapter-cards">
        ${part.chapters.map((c) => `
          <a class="chapter-card" href="#/chapter/${encodeURIComponent(c.slug)}">
            <span class="chapter-card-num">${pad2(c.number)}</span>
            <div class="chapter-card-body">
              <span class="chapter-card-title">${esc(c.title)}</span>
              <p class="chapter-card-thesis">${esc(c.thesis)}</p>
              ${(c.key_points && c.key_points.length) ? `<ul class="chapter-card-points">${c.key_points.slice(0, 3).map((k) => `<li>${esc(k)}</li>`).join('')}</ul>` : ''}
            </div>
          </a>`).join('')}
      </div>
      <a class="part-appendix-link" href="#/appendix">查看知识索引 →</a>`;
    els.homeView.hidden = true;
    els.partView.hidden = false;
    els.chapterView.hidden = true;
    els.appendixView.hidden = true;
    els.searchView.hidden = true;
    lastListHash = `#/part/${part.slug}`;
    document.title = `${part.title} · KairoTrek`;
    resetScroll();
    updateSidebarActive();
  }

  function chapterShellHTML(entry, prev, next, bodyHtml) {
    const { chapter, part } = entry;
    return `
      <a class="back-link" href="#/part/${encodeURIComponent(part.slug)}">← 第 ${part.order} 篇 · ${esc(part.title)}</a>
      <p class="chapter-kicker">第 ${part.order} 篇 · 第 ${chapter.number} 章</p>
      <h1 class="chapter-title">${esc(chapter.title)}</h1>
      <div class="chapter-rule"></div>
      <article class="book-body">${bodyHtml}</article>
      <nav class="chapter-nav" aria-label="章节导航">
        ${prev ? `<a class="prev" href="#/chapter/${encodeURIComponent(prev.chapter.slug)}">
          <span class="nav-label">上一章</span>
          <span class="nav-title">${esc(prev.chapter.title)}</span>
        </a>` : '<span class="nav-empty"></span>'}
        ${next ? `<a class="next" href="#/chapter/${encodeURIComponent(next.chapter.slug)}">
          <span class="nav-label">下一章</span>
          <span class="nav-title">${esc(next.chapter.title)}</span>
        </a>` : '<span class="nav-empty"></span>'}
      </nav>`;
  }

  async function showChapter(slug, seq) {
    const entry = chapterBySlug.get(slug);
    if (!entry) { showHome(); return; }
    const { chapter, part } = entry;
    const index = flatChapters.findIndex((x) => x.chapter.slug === slug);
    const prev = index > 0 ? flatChapters[index - 1] : null;
    const next = index >= 0 && index < flatChapters.length - 1 ? flatChapters[index + 1] : null;
    els.chapterView.innerHTML = chapterShellHTML(entry, prev, next, '<p class="empty">正在加载章节…</p>');
    els.homeView.hidden = true;
    els.partView.hidden = true;
    els.chapterView.hidden = false;
    els.appendixView.hidden = true;
    els.searchView.hidden = true;
    lastListHash = `#/chapter/${chapter.slug}`;
    document.title = `${chapter.title} · KairoTrek`;
    resetScroll();
    updateSidebarActive();
    let body;
    try {
      body = await loadChapterBody(slug);
    } catch (err) {
      if (seq !== undefined && seq !== routeSeq) return;
      const bodyEl = $('.book-body', els.chapterView);
      if (bodyEl) bodyEl.innerHTML = `<p class="empty">章节加载失败：${esc(err.message)}</p>`;
      return;
    }
    if (seq !== undefined && seq !== routeSeq) return;
    const bodyEl = $('.book-body', els.chapterView);
    if (bodyEl) bodyEl.innerHTML = body;
    if (prev) prefetchChapter(prev.chapter.slug);
    if (next) prefetchChapter(next.chapter.slug);
  }

  function outlineCardHTML(n, numberLabel, showChapter) {
    if (!n) return '';
    const statusBadge = n.status && n.status !== 'published'
      ? `<span class="status ${esc(n.status)}">${esc(STATUS_LABEL[n.status] || n.status)}</span>`
      : '';
    const info = nodeChapterMap.get(n.slug);
    const where = showChapter && info
      ? `<span class="tag">第 ${info.part.order} 篇 · ${esc(info.chapter.title)}</span>`
      : '';
    const tags = n.tags.slice(0, showChapter ? 2 : 4).map((t) => `<span class="tag">${esc(t)}</span>`).join('');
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
          ${(where || tags) ? `<span class="outline-tags">${where}${tags}</span>` : ''}
        </span>
      </a>`;
  }

  function chapterResultHTML(item) {
    const { part, chapter } = item;
    return `
      <a class="chapter-result" href="#/chapter/${encodeURIComponent(chapter.slug)}">
        <span class="chapter-result-num">${part.order}.${chapter.number}</span>
        <span class="chapter-result-body">
          <span class="chapter-result-part">第 ${part.order} 篇 · ${esc(part.title)}</span>
          <span class="chapter-result-title">${esc(chapter.title)}</span>
          <span class="chapter-result-thesis">${esc(chapter.thesis)}</span>
        </span>
      </a>`;
  }

  function renderAppendix() {
    const part = state.appendixPart ? partBySlug.get(state.appendixPart) : null;
    const chapterOptions = (part ? part.chapters : flatChapters.map((x) => x.chapter))
      .map((c) => ({
        slug: c.slug,
        title: part ? `第 ${c.number} 章 ${c.title}` : `第 ${(chapterBySlug.get(c.slug) || {}).part ? chapterBySlug.get(c.slug).part.order : ''} 篇 · ${c.title}`
      }));
    if (state.appendixChapter && !chapterOptions.some((o) => o.slug === state.appendixChapter)) {
      state.appendixChapter = '';
    }
    let list = DATA.nodes.filter((n) => {
      if (state.appendixChapter) {
        const info = nodeChapterMap.get(n.slug);
        return info && info.chapter.slug === state.appendixChapter;
      }
      if (state.appendixPart) return n.topic_slug === state.appendixPart;
      return true;
    });
    list = list.slice().sort((a, b) => (nodeOrder.get(a.slug) ?? 9999) - (nodeOrder.get(b.slug) ?? 9999));
    const chips = [{ slug: '', title: '全部' }, ...DATA.book.parts.map((p) => ({ slug: p.slug, title: p.title }))];
    els.appendixView.innerHTML = `
      <div class="appendix-head">
        <a class="back-link" href="#/">← 目录</a>
        <h1 class="appendix-title">知识索引</h1>
        <p class="appendix-desc">${DATA.meta.node_count} 条知识记录，按四篇与章节整理。文章页负责完整解释，这里保留原始记录与出处。</p>
      </div>
      <div class="appendix-controls">
        <div class="appendix-chips">
          ${chips.map((c) => `<button class="chip${state.appendixPart === c.slug ? ' active' : ''}" type="button" data-part="${esc(c.slug)}">${esc(c.title)}</button>`).join('')}
        </div>
        <select id="appendixChapter" class="appendix-select" aria-label="按章节筛选">
          <option value="">全部章节</option>
          ${chapterOptions.map((o) => `<option value="${esc(o.slug)}"${state.appendixChapter === o.slug ? ' selected' : ''}>${esc(o.title)}</option>`).join('')}
        </select>
        <span class="appendix-count">共 ${list.length} 条</span>
      </div>
      <div class="appendix-list">${list.map((n, i) => outlineCardHTML(n, pad2(i + 1), true)).join('')}</div>
      <p class="empty"${list.length ? ' hidden' : ''}>没有匹配的卡片。</p>`;
    els.homeView.hidden = true;
    els.partView.hidden = true;
    els.chapterView.hidden = true;
    els.appendixView.hidden = false;
    els.searchView.hidden = true;
    lastListHash = '#/appendix';
    document.title = '知识索引 · KairoTrek';
    resetScroll();
    updateSidebarActive();
  }

  function showAppendixLoading() {
    els.appendixView.innerHTML = `
      <div class="appendix-head">
        <a class="back-link" href="#/">← 目录</a>
        <h1 class="appendix-title">知识索引</h1>
        <p class="appendix-desc">正在加载知识索引…</p>
      </div>`;
    els.homeView.hidden = true;
    els.partView.hidden = true;
    els.chapterView.hidden = true;
    els.appendixView.hidden = false;
    els.searchView.hidden = true;
    lastListHash = '#/appendix';
    document.title = '知识索引 · KairoTrek';
    resetScroll();
  }

  async function showAppendix(seq) {
    if (libraryLoaded) { renderAppendix(); return; }
    showAppendixLoading();
    try {
      await ensureLibrary();
    } catch (err) {
      if (seq !== undefined && seq !== routeSeq) return;
      els.appendixView.innerHTML = `
        <div class="appendix-head">
          <a class="back-link" href="#/">← 目录</a>
          <h1 class="appendix-title">知识索引</h1>
          <p class="empty">知识索引加载失败：${esc(err.message)}</p>
        </div>`;
      return;
    }
    if (seq !== undefined && seq !== routeSeq) return;
    renderAppendix();
  }

  function searchAll(q) {
    const terms = q.toLowerCase().split(/\s+/).filter(Boolean);
    const chapters = flatChapters.filter((x) => terms.every((t) => x.chapter._search.includes(t)));
    const cards = DATA.nodes
      .filter((n) => terms.every((t) => n._search.includes(t)))
      .sort((a, b) => (nodeOrder.get(a.slug) ?? 9999) - (nodeOrder.get(b.slug) ?? 9999));
    return { chapters, cards };
  }

  async function showSearch() {
    const id = ++searchRequestId;
    const q = state.q.trim();
    if (!q) return;
    els.searchSummary.innerHTML = `
      <p class="eyebrow">SEARCH</p>
      <h1 class="search-title">搜索「${esc(q)}」</h1>
      <p class="search-meta">正在加载搜索索引…</p>`;
    els.searchResults.innerHTML = '';
    els.emptyState.hidden = true;
    els.homeView.hidden = true;
    els.partView.hidden = true;
    els.chapterView.hidden = true;
    els.appendixView.hidden = true;
    els.searchView.hidden = false;
    document.title = `搜索：${q} · KairoTrek`;
    updateSidebarActive();
    try {
      await Promise.all([ensureLibrary(), ensureSearchIndex()]);
    } catch (err) {
      if (id !== searchRequestId) return;
      els.searchSummary.innerHTML = `
        <p class="eyebrow">SEARCH</p>
        <h1 class="search-title">搜索「${esc(q)}」</h1>
        <p class="empty">搜索数据加载失败：${esc(err.message)}</p>`;
      return;
    }
    if (id !== searchRequestId || state.q.trim() !== q) return;
    const { chapters, cards } = searchAll(q);
    els.searchSummary.innerHTML = `
      <p class="eyebrow">SEARCH</p>
      <h1 class="search-title">搜索「${esc(q)}」</h1>
      <p class="search-meta">文章 ${chapters.length} 篇 · 知识记录 ${cards.length} 条</p>`;
    let html = '';
    if (chapters.length) {
      html += `<div class="result-group">
        <h2 class="result-heading">文章 · ${chapters.length} 篇</h2>
        <div class="outline-list">${chapters.map(chapterResultHTML).join('')}</div>
      </div>`;
    }
    if (cards.length) {
      html += `<div class="result-group">
        <h2 class="result-heading">知识记录 · ${cards.length} 条</h2>
        <div class="appendix-list">${cards.map((n, i) => outlineCardHTML(n, pad2(i + 1), true)).join('')}</div>
      </div>`;
    }
    els.searchResults.innerHTML = html;
    els.emptyState.hidden = chapters.length + cards.length > 0;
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
    const info = nodeChapterMap.get(n.slug);
    const topicLink = info
      ? `<div class="detail-topic">
          <a href="#/chapter/${encodeURIComponent(info.chapter.slug)}">第 ${info.part.order} 篇 · ${esc(info.part.title)}</a>
          <span>·</span><span>${esc(info.chapter.title)}</span>
        </div>`
      : (n.topic_title ? `<div class="detail-topic"><span>${esc(n.topic_title)}</span><span>·</span><span>${esc(n.section_title || '')}</span></div>` : '');

    return `
      <div class="detail-top">
        <span class="detail-top-label">知识记录</span>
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
      document.title = `${n.title} · KairoTrek`;
    } else {
      els.detailPanel.innerHTML = `
        <div class="detail-top">
          <span class="detail-top-label">知识记录</span>
          <button class="detail-close" type="button" data-close aria-label="关闭详情">×</button>
        </div>
        <div class="detail-body"><p class="empty">未找到知识记录：${esc(slug)}</p></div>`;
      document.title = '未找到知识记录 · KairoTrek';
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

  async function route() {
    const seq = ++routeSeq;
    closeSidebar();
    const cardMatch = location.hash.match(/^#\/card\/(.+)$/);
    if (cardMatch) {
      const slug = decodeURIComponent(cardMatch[1]);
      await ensureLibrary().catch(() => {});
      if (seq !== routeSeq) return;
      openDetail(slug);
      return;
    }
    closeDetail();
    if (state.q.trim()) { showSearch(); return; }
    const chapterMatch = location.hash.match(/^#\/(?:chapter|article)\/(.+)$/);
    if (chapterMatch) {
      await showChapter(decodeURIComponent(chapterMatch[1]), seq);
      return;
    }
    const partMatch = location.hash.match(/^#\/(?:part|topic)\/(.+)$/);
    if (partMatch) {
      showPart(decodeURIComponent(partMatch[1]));
      return;
    }
    if (location.hash === '#/appendix') {
      await showAppendix(seq);
      return;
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
      closeSidebar();
      renderView();
    });
    els.clearSearch.addEventListener('click', () => {
      clearSearchState();
      renderView();
    });
    els.randomBtn.addEventListener('click', () => {
      if (!flatChapters.length) return;
      if (state.q) clearSearchState();
      const pick = flatChapters[Math.floor(Math.random() * flatChapters.length)];
      location.hash = `#/chapter/${encodeURIComponent(pick.chapter.slug)}`;
    });
    if (els.menuBtn) els.menuBtn.addEventListener('click', toggleSidebar);
    if (els.sidebarClose) els.sidebarClose.addEventListener('click', closeSidebar);
    if (els.sidebarOverlay) els.sidebarOverlay.addEventListener('click', closeSidebar);
    if (els.sidebarNav) {
      els.sidebarNav.addEventListener('click', (ev) => {
        const allToggle = ev.target.closest('#sidebarCollapseAll');
        if (allToggle) {
          toggleAllTopics();
          return;
        }
        const topicToggle = ev.target.closest('[data-toggle-topic]');
        if (topicToggle) {
          toggleTopic(topicToggle.dataset.toggleTopic);
          return;
        }
        if (ev.target.closest('a')) {
          if (state.q) clearSearchState();
          closeSidebar();
        }
      });
    }
    els.detail.addEventListener('click', (ev) => {
      if (ev.target.closest('[data-close]')) goBackFromDetail();
    });
    els.detailPanel.addEventListener('click', (ev) => {
      if (ev.target.closest('a[href^="#/chapter/"]')) clearSearchState();
    });
    els.searchView.addEventListener('click', (ev) => {
      if (ev.target.closest('a[href^="#/chapter/"]')) clearSearchState();
    });
    els.appendixView.addEventListener('click', (ev) => {
      const chip = ev.target.closest('.chip[data-part]');
      if (!chip) return;
      state.appendixPart = chip.dataset.part || '';
      state.appendixChapter = '';
      renderAppendix();
    });
    els.appendixView.addEventListener('change', (ev) => {
      if (ev.target && ev.target.id === 'appendixChapter') {
        state.appendixChapter = ev.target.value;
        renderAppendix();
      }
    });
    document.querySelectorAll('a[href="#/"], a[href="#/appendix"], .brand').forEach((a) => {
      a.addEventListener('click', () => {
        if (!state.q) return;
        clearSearchState();
        const href = a.getAttribute('href');
        if (location.hash === href) renderView();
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
      } else if (ev.key === 'Escape' && document.body.classList.contains('sidebar-open')) {
        closeSidebar();
      }
    });
    window.addEventListener('hashchange', route);
  }

  async function init() {
    setupTheme();
    setupFontSize();
    try {
      DATA = await fetchJSON(DATA_PATHS.index);
    } catch (err) {
      els.homeView.hidden = false;
      els.toc.innerHTML = `<p class="empty">数据加载失败：${esc(err.message)}<br>请通过 HTTP 访问本站点（本地 python3 -m http.server）。</p>`;
      return;
    }
    indexBook();
    renderStats();
    renderToc();
    renderSidebar();
    setupSidebarCollapsed();
    bindEvents();
    route();
  }

  init();
})();
