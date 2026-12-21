#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 econ_kb.db 导出为静态站点数据 docs/data.json。"""
import html
import json
import re
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB_PATH = HERE / "econ_kb.db"
OUT_PATH = HERE / "docs" / "data.json"


def parse_front_matter(text):
    """解析 book/*.md 的简单 front matter（标量 + 列表）。"""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text
    fm = {}
    key = None
    for i in range(1, len(lines)):
        line = lines[i]
        if line.strip() == "---":
            return fm, "\n".join(lines[i + 1:])
        if line.startswith("  - ") and key:
            fm.setdefault(key, []).append(line[4:].strip())
            continue
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\s*:\s*(.*)$", line)
        if m:
            key, val = m.group(1), m.group(2).strip()
            fm[key] = val if val else []
    return {}, text


def inline_md(text):
    s = html.escape(text)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return s


def md_to_html(md):
    """转换本书使用的 Markdown 子集：## 标题、段落、- 列表、**粗体**。"""
    out, para = [], []

    def flush():
        if para:
            out.append("<p>" + inline_md(" ".join(par.strip() for par in para)) + "</p>")
            para.clear()

    lines = md.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line.strip():
            flush()
            i += 1
            continue
        if line.startswith("## "):
            flush()
            out.append("<h2>" + inline_md(line[3:].strip()) + "</h2>")
            i += 1
            continue
        if line.startswith("- "):
            flush()
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append("<li>" + inline_md(lines[i][2:].strip()) + "</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue
        para.append(line)
        i += 1
    flush()
    return "\n".join(out)


def split_sections(md):
    sections, current, buf = {}, None, []
    for line in md.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            if current is not None:
                sections[current] = "\n".join(buf).strip()
            current, buf = m.group(1), []
        elif current is not None:
            buf.append(line)
    if current is not None:
        sections[current] = "\n".join(buf).strip()
    return sections


def strip_inline(text):
    return re.sub(r"\*\*(.+?)\*\*", r"\1", text).strip()


def load_book():
    """读取 book/<篇>/章节 Markdown，按 part_slug + chapter 排序。"""
    chapters = []
    book_root = HERE / "book"
    for path in sorted(book_root.glob("*/*.md")):
        if path.parts[-2].startswith("_"):
            continue
        fm, body = parse_front_matter(path.read_text(encoding="utf-8"))
        if not fm.get("chapter") or not fm.get("slug"):
            continue
        sections = split_sections(body)
        key_points = [
            strip_inline(line[2:].strip())
            for line in sections.get("核心要点", "").splitlines()
            if line.startswith("- ")
        ]
        all_text = " ".join(str(v) for v in sections.values())
        search_text = (fm.get("title", "") + " " + re.sub(r"\*\*", "", all_text)).lower()
        chapters.append({
            "path": path.relative_to(HERE).as_posix(),
            "part_slug": fm.get("part_slug", ""),
            "part": fm.get("part", ""),
            "part_order": int(fm.get("part_order", 0)),
            "number": int(fm.get("chapter", 0)),
            "slug": fm.get("slug", ""),
            "title": fm.get("title", ""),
            "cards": fm.get("cards", []),
            "sources": fm.get("sources", []),
            "thesis": strip_inline(sections.get("一句话主旨", "").splitlines()[0]) if sections.get("一句话主旨") else "",
            "key_points": key_points,
            "body_html": md_to_html(body),
            "search_text": search_text,
        })
    return chapters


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

    # 书稿：book/<篇>/章节 Markdown
    chapters = load_book()
    book_parts = []
    for t in topics:
        part_chapters = sorted(
            [c for c in chapters if c["part_slug"] == t["slug"]],
            key=lambda c: c["number"],
        )
        book_parts.append({
            "slug": t["slug"],
            "title": t["title"],
            "subtitle": t["subtitle"],
            "description": t["description"],
            "logic": t["logic"],
            "order": len(book_parts) + 1,
            "chapters": [{
                "slug": c["slug"],
                "number": c["number"],
                "title": c["title"],
                "thesis": c["thesis"],
                "key_points": c["key_points"],
                "body_html": c["body_html"],
                "search_text": c["search_text"],
                "cards": c["cards"],
                "sources": c["sources"],
            } for c in part_chapters],
        })
    book = {"title": "开悟", "parts": book_parts}
    chapter_count = sum(len(p["chapters"]) for p in book_parts)

    meta = {
        "title": "经济人知识库",
        "exported_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "node_count": len(nodes),
        "edge_count": len(edges),
        "topic_count": len(topics),
        "chapter_count": chapter_count,
        "source_count": conn.execute("SELECT COUNT(*) FROM sources").fetchone()[0],
        "draft_count": conn.execute("SELECT COUNT(*) FROM nodes WHERE status = 'draft'").fetchone()[0],
        "published_count": conn.execute("SELECT COUNT(*) FROM nodes WHERE status = 'published'").fetchone()[0],
    }
    data = {"meta": meta, "book": book, "topics": topics, "nodes": nodes, "edges": edges}
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"已导出 {out_path}（{out_path.stat().st_size / 1024:.1f} KB）")
    print(f"  节点 {meta['node_count']} · 关系 {meta['edge_count']} · 出处 {meta['source_count']} · 主题 {meta['topic_count']} · 章节 {chapter_count}")


if __name__ == "__main__":
    export()
