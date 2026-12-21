#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 econ_kb.db 导出为静态站点数据 docs/data.json。"""
import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB_PATH = HERE / "econ_kb.db"
OUT_PATH = HERE / "docs" / "data.json"


def export(db_path: Path = DB_PATH, out_path: Path = OUT_PATH) -> None:
    if not db_path.exists():
        raise SystemExit(f"数据库不存在: {db_path}，先运行 python3 build.py")
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row

    nodes = []
    for r in conn.execute("SELECT * FROM nodes ORDER BY importance DESC, title"):
        nid = r["id"]
        tags = [x["name"] for x in conn.execute(
            "SELECT t.name FROM node_tags nt JOIN tags t ON t.id = nt.tag_id "
            "WHERE nt.node_id = ? ORDER BY t.name", (nid,))]
        aliases = [x["alias"] for x in conn.execute(
            "SELECT alias FROM aliases WHERE node_id = ? ORDER BY alias", (nid,))]
        cites = [{
            "source_title": x["title"],
            "author": x["author"],
            "year": x["year"],
            "publisher": x["publisher"],
            "kind": x["kind"],
            "locator": x["locator"],
            "quote": x["quote"],
        } for x in conn.execute(
            "SELECT s.title, s.author, s.year, s.publisher, s.kind, c.locator, c.quote "
            "FROM citations c JOIN sources s ON s.id = c.source_id "
            "WHERE c.node_id = ? ORDER BY s.year, s.title", (nid,))]
        nodes.append({
            "id": nid,
            "slug": r["slug"],
            "type": r["type"],
            "title": r["title"],
            "statement": r["statement"],
            "body": r["body"],
            "assumptions": json.loads(r["assumptions"] or "[]"),
            "boundary": r["boundary"],
            "extra": json.loads(r["extra"] or "{}"),
            "status": r["status"],
            "importance": r["importance"],
            "aliases": aliases,
            "tags": tags,
            "citations": cites,
        })

    edges = [{
        "src": x["src"], "dst": x["dst"], "rel": x["rel"], "note": x["note"],
    } for x in conn.execute(
        "SELECT e.rel, e.note, a.slug AS src, b.slug AS dst "
        "FROM edges e JOIN nodes a ON a.id = e.src_id JOIN nodes b ON b.id = e.dst_id")]

    # 主题 → 章节 → 卡片
    node_topic = {}
    topics = []
    for t in conn.execute("SELECT * FROM topics ORDER BY sort_order"):
        sections = []
        count = 0
        for s in conn.execute(
                "SELECT * FROM sections WHERE topic_id = ? ORDER BY position", (t["id"],)):
            cards = [x["slug"] for x in conn.execute(
                "SELECT n.slug FROM node_topics nt JOIN nodes n ON n.id = nt.node_id "
                "WHERE nt.section_id = ? ORDER BY nt.position", (s["id"],))]
            count += len(cards)
            for slug in cards:
                node_topic[slug] = {
                    "topic_slug": t["slug"],
                    "topic_title": t["title"],
                    "section_title": s["title"],
                }
            sections.append({
                "title": s["title"], "summary": s["summary"], "cards": cards,
            })
        topics.append({
            "slug": t["slug"], "title": t["title"], "subtitle": t["subtitle"],
            "description": t["description"], "logic": t["logic"], "count": count,
            "sections": sections,
        })
    for n in nodes:
        n.update(node_topic.get(n["slug"], {}))

    meta = {
        "title": "经济人知识库",
        "exported_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "node_count": len(nodes),
        "edge_count": len(edges),
        "topic_count": len(topics),
        "source_count": conn.execute("SELECT COUNT(*) FROM sources").fetchone()[0],
        "draft_count": conn.execute("SELECT COUNT(*) FROM nodes WHERE status = 'draft'").fetchone()[0],
        "published_count": conn.execute("SELECT COUNT(*) FROM nodes WHERE status = 'published'").fetchone()[0],
    }
    data = {"meta": meta, "topics": topics, "nodes": nodes, "edges": edges}
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"已导出 {out_path}（{out_path.stat().st_size / 1024:.1f} KB）")
    print(f"  节点 {meta['node_count']} · 关系 {meta['edge_count']} · 出处 {meta['source_count']} · 主题 {meta['topic_count']}")


if __name__ == "__main__":
    export()
