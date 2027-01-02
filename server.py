# -*- coding: utf-8 -*-
"""FastAPI 后端：用 SQLite 数据提供《开悟》站点与 API。

技术栈固定为 Python + FastAPI + SQLite，前端为原生 HTML/CSS/JS。
静态站（docs/）仍由 GitHub Pages 发布；本文件用于本地或服务器部署。
"""
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from export_site import build_payloads

HERE = Path(__file__).resolve().parent
DOCS_DIR = HERE / "docs"

INDEX_DATA, LIBRARY_DATA, SEARCH_DATA, CHAPTER_FILES, META = build_payloads()

app = FastAPI(
    title="KairoTrek",
    description="《开悟》个人知识库的 FastAPI 后端",
    version="1.0.0",
)


@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "nodes": META["node_count"],
        "edges": META["edge_count"],
        "chapters": META["chapter_count"],
        "sources": META["source_count"],
    }


@app.get("/api/index")
def api_index():
    return INDEX_DATA


@app.get("/api/library")
def api_library():
    return LIBRARY_DATA


@app.get("/api/search-index")
def api_search_index():
    return SEARCH_DATA


@app.get("/api/chapters/{slug}")
def api_chapter(slug: str):
    chapter = CHAPTER_FILES.get(slug)
    if chapter is None:
        raise HTTPException(status_code=404, detail="chapter not found")
    return chapter


@app.get("/", response_class=HTMLResponse)
def home():
    html = (DOCS_DIR / "index.html").read_text(encoding="utf-8")
    if 'name="kb-api"' not in html:
        html = html.replace("</head>", '  <meta name="kb-api" content="1">\n</head>', 1)
    return html


# 前端静态资源（style.css、app.js、data/ 等）由 FastAPI 同源提供。
app.mount("/", StaticFiles(directory=DOCS_DIR, html=False), name="static")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("server:app", host="127.0.0.1", port=8000)
