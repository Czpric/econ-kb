-- KairoTrek schema v3 (SQLite 3, 含 FTS5 trigram 全文索引)
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS meta (
  key   TEXT PRIMARY KEY,
  value TEXT NOT NULL
);

-- 知识卡片：概念/命题/模型/案例/反例/人物/学派/争议
CREATE TABLE IF NOT EXISTS nodes (
  id          INTEGER PRIMARY KEY,
  slug        TEXT NOT NULL UNIQUE,
  type        TEXT NOT NULL CHECK (type IN
                ('concept','proposition','model','theory','case','counterexample','person','school','dispute',
                 'claim','prediction','practice','term','service')),
  title       TEXT NOT NULL,
  statement   TEXT NOT NULL,               -- 一句话核心主张
  body        TEXT NOT NULL DEFAULT '',    -- 展开说明（纯文本/Markdown）
  assumptions TEXT NOT NULL DEFAULT '[]',  -- JSON 数组：前提假设
  boundary    TEXT NOT NULL DEFAULT '',    -- 适用边界 / 反例条件
  extra       TEXT NOT NULL DEFAULT '{}',  -- JSON 对象：类型专属字段（价格/时限/状态等）
  status      TEXT NOT NULL DEFAULT 'draft'
                CHECK (status IN ('draft','reviewed','published','archived')),
  importance  INTEGER NOT NULL DEFAULT 3 CHECK (importance BETWEEN 1 AND 5),
  created_at  TEXT NOT NULL DEFAULT (datetime('now')),
  updated_at  TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE INDEX IF NOT EXISTS idx_nodes_type ON nodes(type);
CREATE INDEX IF NOT EXISTS idx_nodes_status ON nodes(status);

CREATE TABLE IF NOT EXISTS aliases (
  id      INTEGER PRIMARY KEY,
  node_id INTEGER NOT NULL REFERENCES nodes(id) ON DELETE CASCADE,
  alias   TEXT NOT NULL,
  UNIQUE(node_id, alias)
);
CREATE INDEX IF NOT EXISTS idx_aliases_alias ON aliases(alias);

CREATE TABLE IF NOT EXISTS tags (
  id   INTEGER PRIMARY KEY,
  name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS node_tags (
  node_id INTEGER NOT NULL REFERENCES nodes(id) ON DELETE CASCADE,
  tag_id  INTEGER NOT NULL REFERENCES tags(id) ON DELETE CASCADE,
  PRIMARY KEY (node_id, tag_id)
);

-- 主题 → 章节 → 卡片（点进主题后的逻辑阅读顺序）
CREATE TABLE IF NOT EXISTS topics (
  id          INTEGER PRIMARY KEY,
  slug        TEXT NOT NULL UNIQUE,
  title       TEXT NOT NULL,
  subtitle    TEXT NOT NULL DEFAULT '',
  description TEXT NOT NULL DEFAULT '',
  logic       TEXT NOT NULL DEFAULT '',
  sort_order  INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS sections (
  id        INTEGER PRIMARY KEY,
  topic_id  INTEGER NOT NULL REFERENCES topics(id) ON DELETE CASCADE,
  title     TEXT NOT NULL,
  summary   TEXT NOT NULL DEFAULT '',
  position  INTEGER NOT NULL DEFAULT 0,
  UNIQUE(topic_id, position)
);
CREATE INDEX IF NOT EXISTS idx_sections_topic ON sections(topic_id);

CREATE TABLE IF NOT EXISTS node_topics (
  node_id    INTEGER NOT NULL REFERENCES nodes(id) ON DELETE CASCADE,
  section_id INTEGER NOT NULL REFERENCES sections(id) ON DELETE CASCADE,
  position   INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (node_id, section_id),
  UNIQUE (node_id)
);
CREATE INDEX IF NOT EXISTS idx_node_topics_section ON node_topics(section_id);

-- 知识关系边
CREATE TABLE IF NOT EXISTS edges (
  id     INTEGER PRIMARY KEY,
  src_id INTEGER NOT NULL REFERENCES nodes(id) ON DELETE CASCADE,
  dst_id INTEGER NOT NULL REFERENCES nodes(id) ON DELETE CASCADE,
  rel    TEXT NOT NULL CHECK (rel IN
           ('derives','supports','refutes','depends','applies_to','illustrates','critiques','proposes',
            'asserts','predicts','offers','contradicts','part_of','related',
            'contains','causes','promotes','inhibits','prerequisite','contrasts')),
  note   TEXT NOT NULL DEFAULT '',
  UNIQUE(src_id, dst_id, rel),
  CHECK (src_id <> dst_id)
);
CREATE INDEX IF NOT EXISTS idx_edges_src ON edges(src_id);
CREATE INDEX IF NOT EXISTS idx_edges_dst ON edges(dst_id);

CREATE TABLE IF NOT EXISTS sources (
  id        INTEGER PRIMARY KEY,
  key       TEXT UNIQUE,
  kind      TEXT NOT NULL CHECK (kind IN ('book','paper','article','web','other','summary','transcript')),
  title     TEXT NOT NULL,
  author    TEXT NOT NULL DEFAULT '',
  year      INTEGER,
  publisher TEXT NOT NULL DEFAULT '',
  url       TEXT,
  license   TEXT NOT NULL DEFAULT 'unknown',
  note      TEXT NOT NULL DEFAULT ''
);

-- 卡片 ↔ 出处
CREATE TABLE IF NOT EXISTS citations (
  id        INTEGER PRIMARY KEY,
  node_id   INTEGER NOT NULL REFERENCES nodes(id) ON DELETE CASCADE,
  source_id INTEGER NOT NULL REFERENCES sources(id) ON DELETE CASCADE,
  locator   TEXT NOT NULL DEFAULT '',  -- 章节/页码
  quote     TEXT,                      -- 可选原文摘录
  UNIQUE(node_id, source_id, locator)
);

-- 修订快照（后续编辑留痕）
CREATE TABLE IF NOT EXISTS revisions (
  id         INTEGER PRIMARY KEY,
  node_id    INTEGER NOT NULL REFERENCES nodes(id) ON DELETE CASCADE,
  changed_at TEXT NOT NULL DEFAULT (datetime('now')),
  note       TEXT NOT NULL DEFAULT '',
  snapshot   TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_revisions_node ON revisions(node_id);

-- 文章：当前 34 篇文章与 34 个 sections 一一对应。
-- 正文仍以 book/ Markdown 为源文件；这里保存元数据与结构化段落。
CREATE TABLE IF NOT EXISTS articles (
  id          INTEGER PRIMARY KEY,
  slug        TEXT NOT NULL UNIQUE,
  topic_id    INTEGER NOT NULL REFERENCES topics(id) ON DELETE CASCADE,
  section_id  INTEGER UNIQUE REFERENCES sections(id) ON DELETE SET NULL,
  title       TEXT NOT NULL,
  summary     TEXT NOT NULL DEFAULT '',
  thesis      TEXT NOT NULL DEFAULT '',
  order_no    INTEGER NOT NULL DEFAULT 0,
  source_path TEXT NOT NULL DEFAULT '',
  status      TEXT NOT NULL DEFAULT 'draft'
                CHECK (status IN ('draft','reviewed','published','archived')),
  created_at  TEXT NOT NULL DEFAULT (datetime('now')),
  updated_at  TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE INDEX IF NOT EXISTS idx_articles_topic ON articles(topic_id);
CREATE INDEX IF NOT EXISTS idx_articles_section ON articles(section_id);

CREATE TABLE IF NOT EXISTS article_blocks (
  id           INTEGER PRIMARY KEY,
  article_id   INTEGER NOT NULL REFERENCES articles(id) ON DELETE CASCADE,
  kind         TEXT NOT NULL DEFAULT 'custom',
  heading      TEXT NOT NULL DEFAULT '',
  content_md   TEXT NOT NULL DEFAULT '',
  content_html TEXT NOT NULL DEFAULT '',
  position     INTEGER NOT NULL DEFAULT 0,
  UNIQUE(article_id, position)
);
CREATE INDEX IF NOT EXISTS idx_article_blocks_article ON article_blocks(article_id);

-- 文章 ↔ 知识实体；允许同一概念出现在多篇文章中。
CREATE TABLE IF NOT EXISTS article_entities (
  article_id INTEGER NOT NULL REFERENCES articles(id) ON DELETE CASCADE,
  node_id    INTEGER NOT NULL REFERENCES nodes(id) ON DELETE CASCADE,
  role       TEXT NOT NULL DEFAULT 'mentioned',
  context    TEXT NOT NULL DEFAULT '',
  position   INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (article_id, node_id, role)
);
CREATE INDEX IF NOT EXISTS idx_article_entities_node ON article_entities(node_id);

-- 实体 ↔ 专题；node_topics 保留为主归属，本表支持跨专题引用。
CREATE TABLE IF NOT EXISTS entity_topics (
  node_id  INTEGER NOT NULL REFERENCES nodes(id) ON DELETE CASCADE,
  topic_id INTEGER NOT NULL REFERENCES topics(id) ON DELETE CASCADE,
  role     TEXT NOT NULL DEFAULT 'related',
  context  TEXT NOT NULL DEFAULT '',
  position INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (node_id, topic_id, role)
);
CREATE INDEX IF NOT EXISTS idx_entity_topics_topic ON entity_topics(topic_id);

-- 文章 ↔ 出处；source_id 为空表示 frontmatter 文字尚未匹配到 sources。
CREATE TABLE IF NOT EXISTS article_sources (
  id        INTEGER PRIMARY KEY,
  article_id INTEGER NOT NULL REFERENCES articles(id) ON DELETE CASCADE,
  source_id INTEGER REFERENCES sources(id) ON DELETE SET NULL,
  raw_text  TEXT NOT NULL DEFAULT '',
  locator   TEXT NOT NULL DEFAULT '',
  position  INTEGER NOT NULL DEFAULT 0,
  UNIQUE(article_id, source_id, locator)
);
CREATE INDEX IF NOT EXISTS idx_article_sources_article ON article_sources(article_id);

-- 关系级证据；旧关系不自动补证据，新关系应从这里给出依据。
CREATE TABLE IF NOT EXISTS edge_evidence (
  id        INTEGER PRIMARY KEY,
  edge_id   INTEGER NOT NULL REFERENCES edges(id) ON DELETE CASCADE,
  source_id INTEGER REFERENCES sources(id) ON DELETE SET NULL,
  locator   TEXT NOT NULL DEFAULT '',
  quote     TEXT NOT NULL DEFAULT '',
  note      TEXT NOT NULL DEFAULT ''
);
CREATE INDEX IF NOT EXISTS idx_edge_evidence_edge ON edge_evidence(edge_id);

-- 树状/因果思维导图；data_json 只引用已存在的文章/实体 slug。
CREATE TABLE IF NOT EXISTS maps (
  id         INTEGER PRIMARY KEY,
  slug       TEXT NOT NULL UNIQUE,
  title      TEXT NOT NULL,
  type       TEXT NOT NULL CHECK (type IN ('tree','causal')),
  topic_id   INTEGER REFERENCES topics(id) ON DELETE SET NULL,
  article_id INTEGER REFERENCES articles(id) ON DELETE SET NULL,
  summary    TEXT NOT NULL DEFAULT '',
  data_json  TEXT NOT NULL DEFAULT '{}',
  status     TEXT NOT NULL DEFAULT 'draft'
               CHECK (status IN ('draft','reviewed','published','archived')),
  updated_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE INDEX IF NOT EXISTS idx_maps_topic ON maps(topic_id);
CREATE INDEX IF NOT EXISTS idx_maps_article ON maps(article_id);

-- 个人阅读状态：静态 GitHub Pages 先用 localStorage，FastAPI 模式可同步这里。
CREATE TABLE IF NOT EXISTS bookmarks (
  target_type TEXT NOT NULL,
  target_slug TEXT NOT NULL,
  created_at  TEXT NOT NULL DEFAULT (datetime('now')),
  PRIMARY KEY (target_type, target_slug)
);

CREATE TABLE IF NOT EXISTS reading_history (
  target_type    TEXT NOT NULL,
  target_slug    TEXT NOT NULL,
  last_viewed_at TEXT NOT NULL DEFAULT (datetime('now')),
  visit_count    INTEGER NOT NULL DEFAULT 1,
  PRIMARY KEY (target_type, target_slug)
);

CREATE TABLE IF NOT EXISTS article_revisions (
  id         INTEGER PRIMARY KEY,
  article_id INTEGER NOT NULL REFERENCES articles(id) ON DELETE CASCADE,
  changed_at TEXT NOT NULL DEFAULT (datetime('now')),
  note       TEXT NOT NULL DEFAULT '',
  snapshot   TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_article_revisions_article ON article_revisions(article_id);

-- 全文检索：标题/陈述/正文/边界（trigram 支持中文子串）
CREATE VIRTUAL TABLE IF NOT EXISTS nodes_fts USING fts5(
  title, statement, body, boundary,
  content='nodes', content_rowid='id',
  tokenize='trigram'
);

CREATE TRIGGER IF NOT EXISTS nodes_fts_ai AFTER INSERT ON nodes BEGIN
  INSERT INTO nodes_fts(rowid, title, statement, body, boundary)
  VALUES (new.id, new.title, new.statement, new.body, new.boundary);
END;

CREATE TRIGGER IF NOT EXISTS nodes_fts_ad AFTER DELETE ON nodes BEGIN
  INSERT INTO nodes_fts(nodes_fts, rowid, title, statement, body, boundary)
  VALUES ('delete', old.id, old.title, old.statement, old.body, old.boundary);
END;

CREATE TRIGGER IF NOT EXISTS nodes_fts_au AFTER UPDATE ON nodes BEGIN
  INSERT INTO nodes_fts(nodes_fts, rowid, title, statement, body, boundary)
  VALUES ('delete', old.id, old.title, old.statement, old.body, old.boundary);
  INSERT INTO nodes_fts(rowid, title, statement, body, boundary)
  VALUES (new.id, new.title, new.statement, new.body, new.boundary);
END;
