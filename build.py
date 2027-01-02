#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 schema.sql + knowledge_livestream.py + topics.py 重建 econ_kb.db。"""
import json
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from knowledge_livestream import NODES as LIVE_NODES, SOURCES as LIVE_SOURCES, EDGES as LIVE_EDGES  # noqa: E402
from knowledge_notes import NODES as NOTE_NODES, SOURCES as NOTE_SOURCES, EDGES as NOTE_EDGES  # noqa: E402
from knowledge_notes2 import NODES as NOTE2_NODES, SOURCES as NOTE2_SOURCES, EDGES as NOTE2_EDGES  # noqa: E402
from knowledge_news import NODES as NEWS_NODES, SOURCES as NEWS_SOURCES, EDGES as NEWS_EDGES  # noqa: E402
from knowledge_audio0002 import NODES as AUDIO2_NODES, SOURCES as AUDIO2_SOURCES, EDGES as AUDIO2_EDGES  # noqa: E402
from topics import TOPICS  # noqa: E402
from kb_ingest import ingest_articles  # noqa: E402

SOURCES = {**LIVE_SOURCES, **NOTE_SOURCES, **NOTE2_SOURCES, **NEWS_SOURCES, **AUDIO2_SOURCES}
NODES = LIVE_NODES + NOTE_NODES + NOTE2_NODES + NEWS_NODES + AUDIO2_NODES
EDGES = LIVE_EDGES + NOTE_EDGES + NOTE2_EDGES + NEWS_EDGES + AUDIO2_EDGES

DB_PATH = HERE / "econ_kb.db"
SCHEMA_PATH = HERE / "schema.sql"

# 不归属任何专题章节的全局实体：主播身份与四场直播总览保留在知识索引与图谱中。
GLOBAL_NODE_SLUGS = {"person-yuan-tiangang", "livestream-worldview"}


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

    # 主题 → 章节 → 卡片
    assigned = {}
    topic_count = 0
    section_count = 0
    for t_order, t in enumerate(TOPICS, 1):
        cur = conn.execute(
            """INSERT INTO topics (slug, title, subtitle, description, logic, sort_order)
               VALUES (?,?,?,?,?,?)""",
            (t["slug"], t["title"], t.get("subtitle", ""), t.get("description", ""),
             t.get("logic", ""), t_order),
        )
        topic_id = cur.lastrowid
        topic_count += 1
        for s_order, sec in enumerate(t["sections"], 1):
            cur = conn.execute(
                "INSERT INTO sections (topic_id, title, summary, position) VALUES (?,?,?,?)",
                (topic_id, sec["title"], sec.get("summary", ""), s_order),
            )
            section_id = cur.lastrowid
            section_count += 1
            for c_order, slug in enumerate(sec["cards"], 1):
                if slug not in node_ids:
                    raise SystemExit(f"主题 {t['slug']} 引用了不存在的卡片: {slug}")
                if slug in assigned:
                    raise SystemExit(f"卡片 {slug} 被重复归入: {assigned[slug]} / {sec['title']}")
                assigned[slug] = f"{t['slug']} / {sec['title']}"
                conn.execute(
                    "INSERT INTO node_topics (node_id, section_id, position) VALUES (?,?,?)",
                    (node_ids[slug], section_id, c_order),
                )
    missing = [slug for slug in node_ids if slug not in assigned and slug not in GLOBAL_NODE_SLUGS]
    if missing:
        raise SystemExit("以下卡片尚未归入任何主题: " + ", ".join(missing))

    # v3：文章、结构化段落、文章实体、文章出处与跨专题主归属。
    article_stats = ingest_articles(conn)

    node_count = conn.execute("SELECT COUNT(*) FROM nodes").fetchone()[0]
    edge_count = conn.execute("SELECT COUNT(*) FROM edges").fetchone()[0]

    # 元信息
    meta = {
        "schema_version": "3",
        "built_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "node_count": str(node_count),
        "edge_count": str(edge_count),
        "topic_count": str(topic_count),
        "section_count": str(section_count),
        "article_count": str(article_stats["articles"]),
        "article_block_count": str(article_stats["blocks"]),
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
    print(f"  节点 {node_count} · 关系 {edge_count} · 出处 {len(SOURCES)} · 主题 {topic_count} · 章节 {section_count} · 文章 {article_stats['articles']}")
    skipped = len(EDGES) - edge_count
    if skipped:
        print(f"  注意: {skipped} 条重复/自环关系被忽略")
    conn.close()


if __name__ == "__main__":
    build()
