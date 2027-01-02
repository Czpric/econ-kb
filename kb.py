#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KairoTrek 查询 CLI。用法: python3 kb.py --help"""
import argparse
import json
import os
import sqlite3
import sys
from pathlib import Path

DB_PATH = Path(os.environ.get("ECON_KB_DB", str(Path(__file__).resolve().parent / "econ_kb.db")))

TYPE_CN = {
    "concept": "概念", "proposition": "命题", "model": "模型", "theory": "理论", "case": "案例",
    "counterexample": "反例", "person": "人物", "school": "学派", "dispute": "争议",
    "claim": "观点", "prediction": "预测", "practice": "做法", "term": "术语", "service": "服务",
}
REL_CN = {
    "derives": "推导出", "supports": "支持", "refutes": "反驳", "depends": "依赖于",
    "applies_to": "适用于", "illustrates": "例证", "critiques": "批评",
    "proposes": "提出", "asserts": "主张", "predicts": "预测", "offers": "提供",
    "contradicts": "矛盾", "part_of": "属于", "related": "相关",
    "contains": "包含", "causes": "导致", "promotes": "促进", "inhibits": "抑制",
    "prerequisite": "前提", "contrasts": "对比",
}


def connect():
    if not DB_PATH.exists():
        sys.exit(f"数据库不存在: {DB_PATH}\n先运行: python3 build.py")
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def fts_quote(q: str) -> str:
    return '"' + q.replace('"', '""') + '"'


def search(conn, q: str, limit: int = 20):
    """>=3 字符走 FTS5 trigram，短词和别名走 LIKE，合并去重。"""
    q = q.strip()
    if not q:
        return []
    seen, out = set(), []

    if len(q) >= 3:
        try:
            rows = conn.execute(
                """SELECT n.id, n.slug, n.type, n.title, n.statement, n.importance,
                          snippet(nodes_fts, -1, '【', '】', '…', 14) AS snip
                   FROM nodes_fts JOIN nodes n ON n.id = nodes_fts.rowid
                   WHERE nodes_fts MATCH ? AND n.status != 'archived'
                   ORDER BY bm25(nodes_fts), n.importance DESC LIMIT ?""",
                (fts_quote(q), limit),
            ).fetchall()
            for r in rows:
                seen.add(r["id"])
                out.append(r)
        except sqlite3.OperationalError:
            pass

    like = f"%{q}%"
    rows = conn.execute(
        """SELECT n.id, n.slug, n.type, n.title, n.statement, n.importance,
                  NULL AS snip
           FROM nodes n
           WHERE n.status != 'archived' AND (
               n.title LIKE ? OR n.statement LIKE ?
               OR EXISTS (SELECT 1 FROM aliases a WHERE a.node_id = n.id AND a.alias LIKE ?)
               OR EXISTS (SELECT 1 FROM node_tags nt JOIN tags t ON t.id = nt.tag_id
                          WHERE nt.node_id = n.id AND t.name LIKE ?))
           ORDER BY n.importance DESC, n.title LIMIT ?""",
        (like, like, like, like, limit),
    ).fetchall()
    for r in rows:
        if r["id"] not in seen:
            seen.add(r["id"])
            out.append(r)
    return out[:limit]


def get_node(conn, key: str):
    if key.isdigit():
        return conn.execute("SELECT * FROM nodes WHERE id = ?", (int(key),)).fetchone()
    row = conn.execute("SELECT * FROM nodes WHERE slug = ?", (key,)).fetchone()
    if row is None:
        row = conn.execute(
            "SELECT n.* FROM nodes n JOIN aliases a ON a.node_id = n.id WHERE a.alias = ?",
            (key,),
        ).fetchone()
    return row


def cmd_search(args):
    conn = connect()
    rows = search(conn, args.query, args.limit)
    if not rows:
        print("没有匹配的卡片。")
        return
    for i, r in enumerate(rows, 1):
        print(f"{i}. {r['title']}  ({TYPE_CN.get(r['type'], r['type'])})  [{r['slug']}]  ★{r['importance']}")
        text = r["snip"] or r["statement"]
        print("   " + text.replace("\n", " ")[:140])
    print(f"\n共 {len(rows)} 条。用 show <slug> 查看详情。")


def print_edges(conn, node_id):
    out = conn.execute(
        """SELECT e.rel, e.note, n.title, n.slug FROM edges e
           JOIN nodes n ON n.id = e.dst_id WHERE e.src_id = ? ORDER BY e.rel, n.title""",
        (node_id,),
    ).fetchall()
    inc = conn.execute(
        """SELECT e.rel, e.note, n.title, n.slug FROM edges e
           JOIN nodes n ON n.id = e.src_id WHERE e.dst_id = ? ORDER BY e.rel, n.title""",
        (node_id,),
    ).fetchall()
    if out:
        print("\n关系（本卡 → 他卡）:")
        for r in out:
            note = f" — {r['note']}" if r["note"] else ""
            print(f"  → {REL_CN.get(r['rel'], r['rel'])}  {r['title']} [{r['slug']}]{note}")
    if inc:
        print("关系（他卡 → 本卡）:")
        for r in inc:
            note = f" — {r['note']}" if r["note"] else ""
            print(f"  ← {r['title']} [{r['slug']}]  {REL_CN.get(r['rel'], r['rel'])}{note}")


def cmd_show(args):
    conn = connect()
    n = get_node(conn, args.key)
    if n is None:
        sys.exit(f"未找到节点: {args.key}")
    tags = [r["name"] for r in conn.execute(
        "SELECT t.name FROM node_tags nt JOIN tags t ON t.id = nt.tag_id WHERE nt.node_id = ? ORDER BY t.name",
        (n["id"],))]
    aliases = [r["alias"] for r in conn.execute(
        "SELECT alias FROM aliases WHERE node_id = ? ORDER BY alias", (n["id"],))]
    assumptions = json.loads(n["assumptions"] or "[]")
    extra = json.loads(n["extra"] or "{}")
    cites = conn.execute(
        """SELECT s.title, s.author, s.year, s.publisher, c.locator, c.quote
           FROM citations c JOIN sources s ON s.id = c.source_id
           WHERE c.node_id = ? ORDER BY s.year, s.title""",
        (n["id"],),
    ).fetchall()

    print(f"▶ {n['title']}  [{n['slug']}]")
    print(f"类型: {TYPE_CN.get(n['type'], n['type'])} · 状态: {n['status']} · 重要度: {'★' * n['importance']}")
    print(f"\n陈述:\n  {n['statement']}")
    if n["body"]:
        print(f"\n正文:\n  {n['body']}")
    if assumptions:
        print("\n前提假设:")
        for a in assumptions:
            print(f"  - {a}")
    if n["boundary"]:
        print(f"\n适用边界 / 反例:\n  {n['boundary']}")
    if extra:
        print("\n附加字段:")
        for k, v in extra.items():
            if isinstance(v, (dict, list)):
                v = json.dumps(v, ensure_ascii=False)
            print(f"  {k}: {v}")
    if aliases:
        print("\n别名: " + "、".join(aliases))
    if tags:
        print("标签: " + "、".join(tags))
    if cites:
        print("\n出处:")
        for c in cites:
            year = c["year"] or ""
            tail = f" · {c['locator']}" if c["locator"] else ""
            quote = f"\n      引文: {c['quote']}" if c["quote"] else ""
            print(f"  - {c['title']} — {c['author']} ({year}) {c['publisher']}{tail}{quote}")
    print_edges(conn, n["id"])


def cmd_list(args):
    conn = connect()
    sql = """SELECT DISTINCT n.slug, n.type, n.title, n.importance FROM nodes n
             LEFT JOIN node_tags nt ON nt.node_id = n.id
             LEFT JOIN tags t ON t.id = nt.tag_id WHERE 1=1"""
    params = []
    if args.type:
        sql += " AND n.type = ?"
        params.append(args.type)
    if args.status:
        sql += " AND n.status = ?"
        params.append(args.status)
    if args.tag:
        sql += " AND t.name = ?"
        params.append(args.tag)
    sql += " ORDER BY n.type, n.importance DESC, n.title LIMIT ?"
    params.append(args.limit)
    rows = conn.execute(sql, params).fetchall()
    for r in rows:
        print(f"[{TYPE_CN.get(r['type'], r['type'])}] {r['title']}  [{r['slug']}]  ★{r['importance']}")
    print(f"\n共 {len(rows)} 条")


def cmd_neighbors(args):
    conn = connect()
    n = get_node(conn, args.key)
    if n is None:
        sys.exit(f"未找到节点: {args.key}")
    print(f"▶ {n['title']} [{n['slug']}]")
    print_edges(conn, n["id"])


def cmd_tags(args):
    conn = connect()
    rows = conn.execute(
        """SELECT t.name, COUNT(nt.node_id) AS c FROM tags t
           LEFT JOIN node_tags nt ON nt.tag_id = t.id
           GROUP BY t.id ORDER BY c DESC, t.name""").fetchall()
    for r in rows:
        print(f"{r['name']}  ({r['c']})")


def cmd_stats(args):
    conn = connect()
    print(f"数据库: {DB_PATH}")
    print("节点类型:")
    for r in conn.execute("SELECT type, COUNT(*) c FROM nodes GROUP BY type ORDER BY c DESC"):
        print(f"  {TYPE_CN.get(r['type'], r['type']):4} {r['c']}")
    print("关系类型:")
    for r in conn.execute("SELECT rel, COUNT(*) c FROM edges GROUP BY rel ORDER BY c DESC"):
        print(f"  {r['rel']:12} {REL_CN.get(r['rel'], '')}  {r['c']}")
    print("其他:")
    for label, sql in [
        ("节点", "SELECT COUNT(*) FROM nodes"),
        ("关系", "SELECT COUNT(*) FROM edges"),
        ("别名", "SELECT COUNT(*) FROM aliases"),
        ("标签", "SELECT COUNT(*) FROM tags"),
        ("出处", "SELECT COUNT(*) FROM sources"),
        ("引用", "SELECT COUNT(*) FROM citations"),
        ("修订", "SELECT COUNT(*) FROM revisions"),
        ("文章", "SELECT COUNT(*) FROM articles"),
        ("文章段落", "SELECT COUNT(*) FROM article_blocks"),
    ]:
        print(f"  {label}: {conn.execute(sql).fetchone()[0]}")
    for r in conn.execute("SELECT key, value FROM meta ORDER BY key"):
        print(f"  meta.{r['key']} = {r['value']}")


def main():
    p = argparse.ArgumentParser(description="KairoTrek CLI")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("search", help="全文/别名/标签检索")
    s.add_argument("query")
    s.add_argument("--limit", type=int, default=20)
    s.set_defaults(func=cmd_search)

    s = sub.add_parser("show", help="查看一张卡片")
    s.add_argument("key", help="slug / 别名 / id")
    s.set_defaults(func=cmd_show)

    s = sub.add_parser("list", help="按类型/状态/标签列出")
    s.add_argument("--type", choices=TYPE_CN.keys())
    s.add_argument("--status", choices=["draft", "reviewed", "published", "archived"])
    s.add_argument("--tag")
    s.add_argument("--limit", type=int, default=100)
    s.set_defaults(func=cmd_list)

    s = sub.add_parser("neighbors", help="查看一张卡片的关系")
    s.add_argument("key")
    s.set_defaults(func=cmd_neighbors)

    s = sub.add_parser("tags", help="列出标签")
    s.set_defaults(func=cmd_tags)

    s = sub.add_parser("stats", help="统计信息")
    s.set_defaults(func=cmd_stats)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
