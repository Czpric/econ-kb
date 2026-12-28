#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v2 → v3 增量迁移。

只读源库，在目标副本上：
1. 创建 v3 新表；
2. 重建 nodes / edges 以扩展类型与关系枚举；
3. 从 book/ Markdown 导入 34 篇文章、段落、实体与出处；
4. 校验节点/关系内容不变、外键与 FTS 正常。

用法：
  python3 migrate_v3.py --source econ_kb.db --target /tmp/econ_kb_v3.db
"""
import argparse
import hashlib
import json
import shutil
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from kb_ingest import ingest_articles  # noqa: E402

DB_PATH = HERE / "econ_kb.db"
SCHEMA_PATH = HERE / "schema.sql"

NODES_V3_SQL = """
CREATE TABLE nodes_v3 (
  id          INTEGER PRIMARY KEY,
  slug        TEXT NOT NULL UNIQUE,
  type        TEXT NOT NULL CHECK (type IN
                ('concept','proposition','model','theory','case','counterexample','person','school','dispute',
                 'claim','prediction','practice','term','service')),
  title       TEXT NOT NULL,
  statement   TEXT NOT NULL,
  body        TEXT NOT NULL DEFAULT '',
  assumptions TEXT NOT NULL DEFAULT '[]',
  boundary    TEXT NOT NULL DEFAULT '',
  extra       TEXT NOT NULL DEFAULT '{}',
  status      TEXT NOT NULL DEFAULT 'draft'
                CHECK (status IN ('draft','reviewed','published','archived')),
  importance  INTEGER NOT NULL DEFAULT 3 CHECK (importance BETWEEN 1 AND 5),
  created_at  TEXT NOT NULL DEFAULT (datetime('now')),
  updated_at  TEXT NOT NULL DEFAULT (datetime('now'))
)
"""

EDGES_V3_SQL = """
CREATE TABLE edges_v3 (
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
)
"""

NODES_FTS_TRIGGERS = [
"""
CREATE TRIGGER IF NOT EXISTS nodes_fts_ai AFTER INSERT ON nodes BEGIN
  INSERT INTO nodes_fts(rowid, title, statement, body, boundary)
  VALUES (new.id, new.title, new.statement, new.body, new.boundary);
END;
""",
"""
CREATE TRIGGER IF NOT EXISTS nodes_fts_ad AFTER DELETE ON nodes BEGIN
  INSERT INTO nodes_fts(nodes_fts, rowid, title, statement, body, boundary)
  VALUES ('delete', old.id, old.title, old.statement, old.body, old.boundary);
END;
""",
"""
CREATE TRIGGER IF NOT EXISTS nodes_fts_au AFTER UPDATE ON nodes BEGIN
  INSERT INTO nodes_fts(nodes_fts, rowid, title, statement, body, boundary)
  VALUES ('delete', old.id, old.title, old.statement, old.body, old.boundary);
  INSERT INTO nodes_fts(rowid, title, statement, body, boundary)
  VALUES (new.id, new.title, new.statement, new.body, new.boundary);
END;
""",
]


def table_digest(conn, table, columns):
    h = hashlib.sha256()
    for row in conn.execute(f"SELECT {columns} FROM {table} ORDER BY id"):
        h.update(json.dumps(list(row), ensure_ascii=False, sort_keys=True).encode("utf-8"))
    return h.hexdigest()


def content_digest(conn):
    return {
        "nodes": table_digest(conn, "nodes",
                              "id,slug,type,title,statement,body,assumptions,boundary,extra,status,importance,created_at,updated_at"),
        "edges": table_digest(conn, "edges", "id,src_id,dst_id,rel,note"),
        "sources": table_digest(conn, "sources", "id,key,kind,title,author,year,publisher,url,license,note"),
        "citations": table_digest(conn, "citations", "id,node_id,source_id,locator,quote"),
    }


def rebuild_nodes(conn):
    conn.execute("DROP TRIGGER IF EXISTS nodes_fts_ai")
    conn.execute("DROP TRIGGER IF EXISTS nodes_fts_ad")
    conn.execute("DROP TRIGGER IF EXISTS nodes_fts_au")
    conn.execute(NODES_V3_SQL)
    conn.execute(
        """INSERT INTO nodes_v3
           (id,slug,type,title,statement,body,assumptions,boundary,extra,status,importance,created_at,updated_at)
           SELECT id,slug,type,title,statement,body,assumptions,boundary,extra,status,importance,created_at,updated_at
           FROM nodes"""
    )
    conn.execute("DROP TABLE nodes")
    conn.execute("ALTER TABLE nodes_v3 RENAME TO nodes")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_nodes_type ON nodes(type)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_nodes_status ON nodes(status)")
    for sql in NODES_FTS_TRIGGERS:
        conn.execute(sql)


def rebuild_edges(conn):
    conn.execute(EDGES_V3_SQL)
    conn.execute(
        "INSERT INTO edges_v3 (id,src_id,dst_id,rel,note) "
        "SELECT id,src_id,dst_id,rel,note FROM edges"
    )
    conn.execute("DROP TABLE edges")
    conn.execute("ALTER TABLE edges_v3 RENAME TO edges")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_edges_src ON edges(src_id)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_edges_dst ON edges(dst_id)")


def migrate(source: Path, target: Path, force: bool = False):
    if not source.exists():
        raise SystemExit(f"源数据库不存在: {source}")
    if source.resolve() == target.resolve():
        raise SystemExit("不允许原地覆盖；请指定新的 --target，校验后再替换。")
    if target.exists() and not force:
        raise SystemExit(f"目标已存在: {target}（加 --force 覆盖）")

    shutil.copy2(source, target)
    conn = sqlite3.connect(target)
    conn.row_factory = sqlite3.Row

    version = conn.execute("SELECT value FROM meta WHERE key='schema_version'").fetchone()
    if version and version["value"] != "2":
        raise SystemExit(f"源数据库不是 v2（当前 schema_version={version['value']}）")

    before = content_digest(conn)

    # 先用 v3 schema 建新表；已存在的 nodes/edges 不会被 IF NOT EXISTS 修改。
    conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))

    conn.execute("PRAGMA foreign_keys = OFF")
    conn.execute("BEGIN")
    try:
        rebuild_nodes(conn)
        rebuild_edges(conn)
        article_stats = ingest_articles(conn)
        conn.executemany(
            "INSERT OR REPLACE INTO meta (key, value) VALUES (?,?)",
            {
                "schema_version": "3",
                "migrated_from": "2",
                "migrated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "article_count": str(article_stats["articles"]),
                "article_block_count": str(article_stats["blocks"]),
            }.items(),
        )
        conn.execute("INSERT INTO nodes_fts(nodes_fts) VALUES('rebuild')")
        conn.commit()
    except Exception:
        conn.rollback()
        raise

    conn.execute("PRAGMA foreign_keys = ON")
    after = content_digest(conn)
    fk_errors = conn.execute("PRAGMA foreign_key_check").fetchall()
    conn.execute("INSERT INTO nodes_fts(nodes_fts) VALUES('integrity-check')")
    conn.close()

    if before != after:
        raise SystemExit("迁移校验失败：节点/关系/出处/引用内容发生变化")
    if fk_errors:
        raise SystemExit(f"迁移校验失败：外键错误 {len(fk_errors)} 条")

    print(f"迁移完成: {target}")
    print(f"  内容校验: 通过")
    print(f"  文章 {article_stats['articles']} · 段落 {article_stats['blocks']} · 文章实体 {article_stats['entities']} · 文章出处 {article_stats['sources']}")
    print(f"  未匹配出处: {article_stats['unresolved_sources']}")
    print(f"  外键错误: 0 · FTS integrity-check: 通过")
    return article_stats


def main():
    p = argparse.ArgumentParser(description="v2 → v3 增量迁移（只读源库）")
    p.add_argument("--source", type=Path, default=DB_PATH)
    p.add_argument("--target", type=Path, required=True)
    p.add_argument("--force", action="store_true")
    args = p.parse_args()
    migrate(args.source, args.target, args.force)


if __name__ == "__main__":
    main()
