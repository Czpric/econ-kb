#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 econ_kb.db 导出为静态站点数据 docs/data/。

输出拆分：
- index.json：首屏目录（不含章节正文与卡片详情）
- chapters/<slug>.json：章节正文，按需加载
- library.json：资料卡片与关系，打开附录/卡片详情时加载
- search-index.json：书稿搜索文本，首次搜索时加载
"""
import html
import json
import re
import shutil
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB_PATH = HERE / "econ_kb.db"
DATA_DIR = HERE / "docs" / "data"
CHAPTERS_DIR = DATA_DIR / "chapters"
LEGACY_DATA_PATH = HERE / "docs" / "data.json"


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


def build_payloads(db_path: Path = DB_PATH):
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
    chapter_files = {}
    search_entries = []
    for t in topics:
        part_chapters = sorted(
            [c for c in chapters if c["part_slug"] == t["slug"]],
            key=lambda c: c["number"],
        )
        index_chapters = []
        for c in part_chapters:
            index_chapters.append({
                "slug": c["slug"],
                "number": c["number"],
                "title": c["title"],
                "thesis": c["thesis"],
                "key_points": c["key_points"],
                "cards": c["cards"],
            })
            chapter_files[c["slug"]] = {
                "slug": c["slug"],
                "number": c["number"],
                "title": c["title"],
                "body_html": c["body_html"],
            }
            search_entries.append({
                "slug": c["slug"],
                "text": c["search_text"],
            })
        book_parts.append({
            "slug": t["slug"],
            "title": t["title"],
            "subtitle": t["subtitle"],
            "description": t["description"],
            "logic": t["logic"],
            "order": len(book_parts) + 1,
            "chapters": index_chapters,
        })
    book = {"title": "开悟", "parts": book_parts}
    chapter_count = sum(len(p["chapters"]) for p in book_parts)

    meta = {
        "title": "KairoTrek",
        "exported_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "node_count": len(nodes),
        "edge_count": len(edges),
        "topic_count": len(topics),
        "chapter_count": chapter_count,
        "source_count": conn.execute("SELECT COUNT(*) FROM sources").fetchone()[0],
        "draft_count": conn.execute("SELECT COUNT(*) FROM nodes WHERE status = 'draft'").fetchone()[0],
        "published_count": conn.execute("SELECT COUNT(*) FROM nodes WHERE status = 'published'").fetchone()[0],
    }
    index_data = {"meta": meta, "book": book}
    library_data = {"nodes": nodes, "edges": edges}
    search_data = {"chapters": search_entries}

    return index_data, library_data, search_data, chapter_files, meta


def export(db_path: Path = DB_PATH, out_dir: Path = DATA_DIR) -> None:
    index_data, library_data, search_data, chapter_files, meta = build_payloads(db_path)

    def write_json(path: Path, payload) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    out_dir.mkdir(parents=True, exist_ok=True)
    chapters_dir = out_dir / "chapters"
    shutil.rmtree(chapters_dir, ignore_errors=True)
    chapters_dir.mkdir(parents=True, exist_ok=True)
    index_path = out_dir / "index.json"
    library_path = out_dir / "library.json"
    search_path = out_dir / "search-index.json"
    write_json(index_path, index_data)
    write_json(library_path, library_data)
    write_json(search_path, search_data)
    chapter_bytes = 0
    for slug, payload in chapter_files.items():
        path = chapters_dir / f"{slug}.json"
        write_json(path, payload)
        chapter_bytes += path.stat().st_size
    if LEGACY_DATA_PATH.exists():
        LEGACY_DATA_PATH.unlink()
    print(f"已导出 {out_dir}：索引 {index_path.stat().st_size / 1024:.1f} KB，"
          f"章节 {len(chapter_files)} 个 / {chapter_bytes / 1024:.1f} KB，"
          f"卡片 {library_path.stat().st_size / 1024:.1f} KB，"
          f"搜索 {search_path.stat().st_size / 1024:.1f} KB")
    print(f"  节点 {meta['node_count']} · 关系 {meta['edge_count']} · 出处 {meta['source_count']} · 主题 {meta['topic_count']} · 章节 {meta['chapter_count']}")


if __name__ == "__main__":
    export()
