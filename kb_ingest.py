# -*- coding: utf-8 -*-
"""把 book/ Markdown 导入 v3 的文章、段落、实体与出处表。

只负责新增的 v3 表；不改动 nodes/edges/topics/sections 的既有内容。
build.py 与 migrate_v3.py 共用，避免两条迁移路径产生不同结果。
"""
from pathlib import Path
import sqlite3

from export_site import load_book, md_to_html, parse_front_matter, split_sections

HERE = Path(__file__).resolve().parent

# 现有 6 段 + 目标 9 段标题到文章段落类型的映射。
# 未识别的标题保留为 custom，不丢正文。
HEADING_KIND = {
    "一句话主旨": "thesis",
    "本章导读": "intro",
    "核心要点": "key_points",
    "核心观点": "key_points",
    "核心概念": "core_concepts",
    "正文": "body",
    "底层逻辑": "logic",
    "因果机制": "mechanism",
    "现实案例": "cases",
    "关键术语": "terms",
    "争议与局限": "disputes",
    "相关知识": "related",
    "下一章衔接": "transition",
    "原始出处": "sources",
}


def _source_parts(raw):
    """把 frontmatter 的『标题 · 定位』拆成标题与定位；没有分隔符时整条作为标题。"""
    raw = (raw or "").strip()
    if " · " in raw:
        title, locator = raw.split(" · ", 1)
        return title.strip(), locator.strip()
    # 部分 frontmatter 写成『（AI纪要）· 定位』，没有空格；不要误拆标题里的『·』。
    if "）·" in raw:
        title, locator = raw.split("）·", 1)
        return (title + "）").strip(), locator.strip()
    return raw, ""


def article_blocks_from_file(path: Path):
    """从章节 Markdown 读取二级标题段落，返回可插入 article_blocks 的列表。"""
    text = path.read_text(encoding="utf-8")
    _fm, body = parse_front_matter(text)
    sections = split_sections(body)
    blocks = []
    for position, (heading, content_md) in enumerate(sections.items(), 1):
        blocks.append({
            "kind": HEADING_KIND.get(heading, "custom"),
            "heading": heading,
            "content_md": content_md,
            "content_html": md_to_html(content_md),
            "position": position,
        })
    return blocks


def ingest_articles(conn):
    """向 articles / article_blocks / article_entities / article_sources / entity_topics 灌入当前书稿。

    返回统计字典；任何引用不存在时直接抛错，保证迁移不会静默丢数据。
    """
    conn.row_factory = sqlite3.Row
    chapters = load_book()
    topic_by_slug = {r["slug"]: r["id"] for r in conn.execute("SELECT id, slug FROM topics")}
    section_by_key = {
        (r["topic_slug"], r["title"]): (r["id"], r["summary"])
        for r in conn.execute(
            "SELECT s.id, s.title, s.summary, t.slug AS topic_slug "
            "FROM sections s JOIN topics t ON t.id = s.topic_id"
        )
    }
    node_by_slug = {r["slug"]: (r["id"], r["type"]) for r in conn.execute("SELECT id, slug, type FROM nodes")}
    source_by_title = {r["title"]: r["id"] for r in conn.execute("SELECT id, title FROM sources")}

    stats = {"articles": 0, "blocks": 0, "entities": 0, "sources": 0, "unresolved_sources": 0}
    for ch in chapters:
        topic_id = topic_by_slug.get(ch["part_slug"])
        if topic_id is None:
            raise SystemExit(f"文章 {ch['slug']} 的专题不存在: {ch['part_slug']}")
        sec_key = (ch["part_slug"], ch["title"])
        if sec_key not in section_by_key:
            raise SystemExit(f"文章 {ch['slug']} 找不到对应章节: {ch['title']}")
        section_id, section_summary = section_by_key[sec_key]

        cur = conn.execute(
            """INSERT INTO articles
               (slug, topic_id, section_id, title, summary, thesis, order_no, source_path, status)
               VALUES (?,?,?,?,?,?,?,?,?)""",
            (ch["slug"], topic_id, section_id, ch["title"], section_summary,
             ch["thesis"], ch["number"], ch["path"], "draft"),
        )
        article_id = cur.lastrowid
        stats["articles"] += 1

        for b in article_blocks_from_file(HERE / ch["path"]):
            conn.execute(
                """INSERT INTO article_blocks
                   (article_id, kind, heading, content_md, content_html, position)
                   VALUES (?,?,?,?,?,?)""",
                (article_id, b["kind"], b["heading"], b["content_md"], b["content_html"], b["position"]),
            )
            stats["blocks"] += 1

        for pos, slug in enumerate(ch["cards"], 1):
            node = node_by_slug.get(slug)
            if node is None:
                raise SystemExit(f"文章 {ch['slug']} 引用了不存在的卡片: {slug}")
            node_id, node_type = node
            conn.execute(
                """INSERT OR IGNORE INTO article_entities
                   (article_id, node_id, role, context, position)
                   VALUES (?,?,?,?,?)""",
                (article_id, node_id, node_type, "", pos),
            )
            stats["entities"] += 1

        for pos, raw in enumerate(ch["sources"], 1):
            title, locator = _source_parts(raw)
            source_id = source_by_title.get(title)
            if source_id is None:
                stats["unresolved_sources"] += 1
            conn.execute(
                """INSERT OR IGNORE INTO article_sources
                   (article_id, source_id, raw_text, locator, position)
                   VALUES (?,?,?,?,?)""",
                (article_id, source_id, raw, locator, pos),
            )
            stats["sources"] += 1

    # 现有 node_topics 作为主归属同步到多对多表；不删除旧表。
    conn.execute(
        """INSERT OR IGNORE INTO entity_topics (node_id, topic_id, role, context, position)
           SELECT nt.node_id, s.topic_id, 'primary', '', nt.position
           FROM node_topics nt JOIN sections s ON s.id = nt.section_id"""
    )
    return stats
