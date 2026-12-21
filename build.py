#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 schema.sql + seed.py 重建 econ_kb.db。"""
import json
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from seed import NODES as SEED_NODES, SOURCES as SEED_SOURCES, EDGES as SEED_EDGES  # noqa: E402
from knowledge_livestream import NODES as LIVE_NODES, SOURCES as LIVE_SOURCES, EDGES as LIVE_EDGES  # noqa: E402

SOURCES = {**SEED_SOURCES, **LIVE_SOURCES}
NODES = SEED_NODES + LIVE_NODES
EDGES = SEED_EDGES + LIVE_EDGES

DB_PATH = HERE / "econ_kb.db"
SCHEMA_PATH = HERE / "schema.sql"


def build(db_path: Path = DB_PATH) -> None:
    if db_path.exists():
        db_path.unlink()
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))

    # 出处
    source_ids = {}
    for key, s in SOURCES.items():
        cur = conn.execute(
            """INSERT INTO sources (key, kind, title, author, year, publisher, url, license, note)
               VALUES (?,?,?,?,?,?,?,?,?)""",
            (key, s["kind"], s["title"], s.get("author", ""), s.get("year"),
             s.get("publisher", ""), s.get("url"), s.get("license", "unknown"),
             s.get("note", "")),
        )
        source_ids[key] = cur.lastrowid

    # 节点 + 别名 + 标签 + 引用
    node_ids = {}
    for n in NODES:
        cur = conn.execute(
            """INSERT INTO nodes (slug, type, title, statement, body, assumptions,
                                  boundary, extra, status, importance)
               VALUES (?,?,?,?,?,?,?,?,?,?)""",
            (n["slug"], n["type"], n["title"], n["statement"], n.get("body", ""),
             json.dumps(n.get("assumptions", []), ensure_ascii=False),
             n.get("boundary", ""),
             json.dumps(n.get("extra", {}), ensure_ascii=False),
             n.get("status", "published"),
             n.get("importance", 3)),
        )
        node_ids[n["slug"]] = cur.lastrowid
        for alias in n.get("aliases", []):
            conn.execute("INSERT OR IGNORE INTO aliases (node_id, alias) VALUES (?,?)",
                         (cur.lastrowid, alias))
        for tag in n.get("tags", []):
            conn.execute("INSERT OR IGNORE INTO tags (name) VALUES (?)", (tag,))
            conn.execute(
                "INSERT OR IGNORE INTO node_tags (node_id, tag_id) SELECT ?, id FROM tags WHERE name = ?",
                (cur.lastrowid, tag),
            )
        for src_key, locator in n.get("citations", []):
            if src_key not in source_ids:
                raise SystemExit(f"未知出处 {src_key}（节点 {n['slug']}）")
            conn.execute(
                "INSERT OR IGNORE INTO citations (node_id, source_id, locator) VALUES (?,?,?)",
                (cur.lastrowid, source_ids[src_key], locator),
            )

    # 关系边
    for src, dst, rel, note in EDGES:
        if src not in node_ids:
            raise SystemExit(f"边引用了不存在的节点: {src}")
        if dst not in node_ids:
            raise SystemExit(f"边引用了不存在的节点: {dst}")
        conn.execute(
            "INSERT OR IGNORE INTO edges (src_id, dst_id, rel, note) VALUES (?,?,?,?)",
            (node_ids[src], node_ids[dst], rel, note),
        )

    node_count = conn.execute("SELECT COUNT(*) FROM nodes").fetchone()[0]
    edge_count = conn.execute("SELECT COUNT(*) FROM edges").fetchone()[0]

    # 元信息
    meta = {
        "schema_version": "1",
        "built_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "node_count": str(node_count),
        "edge_count": str(edge_count),
    }
    conn.executemany("INSERT OR REPLACE INTO meta (key, value) VALUES (?,?)", meta.items())
    conn.commit()

    # FTS 校验
    try:
        conn.execute("INSERT INTO nodes_fts(nodes_fts) VALUES('integrity-check')")
    except sqlite3.DatabaseError:
        conn.execute("INSERT INTO nodes_fts(nodes_fts) VALUES('rebuild')")
    conn.commit()

    print(f"已生成 {db_path}")
    print(f"  节点 {node_count} · 关系 {edge_count} · 出处 {len(SOURCES)}")
    skipped = len(EDGES) - edge_count
    if skipped:
        print(f"  注意: {skipped} 条重复/自环关系被忽略")
    conn.close()


if __name__ == "__main__":
    build()
