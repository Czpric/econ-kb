# KairoTrek（econ-kb）

按 **五个专题** 组织（一个主书稿四篇 + 独立研究档案）：

直播主播：**袁天罡K**；『黄老板』指 **黄仁勋（Jensen Huang）**，不是主播。

1. **政治与经济关系** — 国家信用、税负就业、权力周期、个体应对、个人信用与 AI 股市
2. **认知与人生选择** — AI 与意识、认知教育、社会观察、海外发展与身份规划、身体管理
3. **经济商业** — 货币债务、投资资产、创业融资、搞钱实战、职业金融认知、付费服务定价
4. **传统文化** — 祈福敬神、运势时间、流年家宅、命理误区、AI 预测、冲喜现金、祭祀与墓地
5. **研究档案** — AUDIO-0002 研究卡片、证据等级、伦理与跨主题机制（独立于袁天罡K书稿）

全书整理为《开悟》，原有四个主题作为四篇，另设独立“研究档案”一篇，共 34 章；原始资料卡片退到独立附录。后端固定为 **Python + FastAPI + SQLite**，前端固定为原生 **HTML + CSS + JS**；GitHub Pages 保留静态镜像。

最近更新：2026-12-10 直播答疑，新增 34 张卡；2026-12-21 纠正人物身份（主播袁天罡K，黄老板=黄仁勋），加入袁天罡K手写笔记、帖文与截图两批；2026-12-22 新增黄仁勋与英伟达的现实对照章节；2027-01-02 按方案 B 归档 AUDIO-0002 研究报告、原始转写与 27 张研究卡片，并调整身份与总览结构。当前共 191 张卡、249 条关系、18 个出处、34 个章节。

## 技术栈（固定）

- 后端：Python + FastAPI + SQLite（SQLite + FTS5 单文件库）
- 前端：原生 HTML + CSS + JS
- 不引入 React / Vue / Next / Node 后端等其他框架
- GitHub Pages 只发布 `docs/` 静态镜像；本地或服务器由 FastAPI 同源提供前端与 `/api` 数据

## 快速开始

```bash
cd /root/workspace/econ-kb
python3 build.py                 # 重建 econ_kb.db
python3 kb.py stats              # 统计
python3 kb.py search 债务        # 全文/别名/标签检索
python3 kb.py show claim-money-is-debt
python3 kb.py neighbors claim-money-is-debt
python3 kb.py list --type prediction
python3 kb.py list --status draft

# 生成并预览网站
python3 export_site.py
cd docs && python3 -m http.server 8080
# 浏览器打开 http://127.0.0.1:8080

# 启动 FastAPI 后端（与同一份前端同源）
pip install -r requirements.txt
python3 build.py                 # 如数据库尚未生成
uvicorn server:app --host 127.0.0.1 --port 8000
# 浏览器打开 http://127.0.0.1:8000
```

## 文件

| 文件 | 说明 |
|---|---|
| `schema.sql` | v3 表结构、约束、FTS5 触发器 |
| `knowledge_livestream.py` | 直播语料（92 张卡、165 条关系、6 个出处） |
| `knowledge_notes.py` | 手写笔记卡片（39 张卡、1 个出处） |
| `knowledge_notes2.py` | 第二批手写笔记、帖文与截图卡片（27 张卡、3 个出处） |
| `knowledge_news.py` | 2026-12-22 黄仁勋与英伟达的现实对照卡片（6 张卡、6 个新闻出处） |
| `knowledge_audio0002.py` | AUDIO-0002 研究档案（27 张研究卡片、2 个出处、23 条卡片间关系） |
| `topics.py` | 五个专题的章节、导语、阅读逻辑与卡片顺序 |
| `build.py` | 删库重建并校验每张卡都归入主题 |
| `kb_ingest.py` | 把 `book/` Markdown 导入 v3 的文章、段落、实体与出处表 |
| `migrate_v3.py` | v2→v3 增量迁移脚本（只读源库、在副本上校验） |
| `kb.py` | 查询 CLI |
| `export_site.py` | 把数据库导出为 `docs/data/`（索引 / 章节 / 卡片 / 搜索索引） |
| `server.py` | FastAPI 后端：同源提供前端静态资源与 `/api` 接口 |
| `requirements.txt` | FastAPI / Uvicorn 依赖 |
| `book/` | 《开悟》书稿 Markdown（五篇 34 章 + 各篇导读） |
| `docs/` | GitHub Pages 静态站点；FastAPI 模式下作为前端静态资源 |
| `econ_kb.db` | 生成的数据库 |

## 表结构

- `nodes` 知识实体：`slug`、`type`（概念/观点/理论/模型/案例/反例/预测/做法/术语/人物/服务等）、`statement`、`body`、`assumptions`、`boundary`、`extra`（JSON，价格/时限等）、`status`、`importance`
- `topics` 主题：`slug`、`title`、`subtitle`、`description`、`logic`、`sort_order`
- `sections` 章节：属于某个主题，`title`、`summary`、`position`
- `node_topics` 卡片在主题中的位置：`node_id`、`section_id`、`position`（每张卡只归一个章节）
- `aliases` 别名；`tags` + `node_tags` 标签
- `edges` 关系：`derives/supports/refutes/depends/applies_to/illustrates/critiques/proposes/asserts/predicts/offers/contradicts/part_of/related/contains/causes/promotes/inhibits/prerequisite/contrasts`
- `sources` 出处（四场直播纪要与思维导图）；`citations` 卡片↔出处（小节级 `locator`）
- `revisions` 修订快照（预留）
- `nodes_fts` FTS5 trigram 全文索引（标题/陈述/正文/边界），触发器自动同步
- `meta` 版本与构建信息
- `articles` 文章元数据，当前 34 篇文章与 34 个 `sections` 一一对应
- `article_blocks` 文章结构化段落（标题、Markdown、HTML、位置）
- `article_entities` 文章 ↔ 知识实体多对多（支持同一概念被多篇文章引用）
- `entity_topics` 实体 ↔ 专题多对多（`node_topics` 保留为主归属）
- `article_sources` 文章 ↔ 出处（当前 85 条章节出处）
- `edge_evidence` 关系级证据（旧关系不自动补依据）
- `maps` 树状/因果思维导图（`tree` / `causal`）
- `bookmarks`、`reading_history`、`article_revisions` 个人阅读与修订扩展（预留）

迁移已有 v2 数据库：

```bash
python3 migrate_v3.py --source econ_kb.db --target /tmp/econ_kb_v3.db
# 校验通过后再替换 econ_kb.db；脚本不会原地覆盖源库
```

## 知识入库

1. 直播卡片追加到 `knowledge_livestream.py`；手写笔记卡片追加到 `knowledge_notes.py` 或 `knowledge_notes2.py`；关系追加到各自的 `EDGES`，出处追加到各自的 `SOURCES`。
2. 在 `topics.py` 中把卡片 slug 放进对应主题的章节 `cards` 列表（每张卡只能放一处）。
3. 书稿章节写在 `book/<篇>/` 下，按 `01-<slug>.md` 命名；front matter 要含 `part_slug`、`part`、`part_order`、`chapter`、`slug`、`title`、`cards`、`sources`。
4. 执行：

```bash
python3 build.py && python3 export_site.py
```

`build.py` 会检查：主题引用的卡片存在、没有重复归属、没有遗漏卡片。

## 约定

- 语料都是讲者观点/做法/预测，全部 `status=draft`，未核实；`boundary` 标注适用边界与风险。
- 引用只标真实出处与小节定位，不杜撰原文引文。
- 预测、时政、命理、医疗产品内容仅作语料记录，不构成事实或建议。
- 检索：≥3 字符走 trigram 全文，短词/别名/标签走 LIKE。

## 网站与 GitHub Pages

- 仓库：https://github.com/Czpric/econ-kb
- 网站：https://czpric.github.io/econ-kb/
- 部署：`main` 分支 `/docs` 目录（GitHub Pages → Deploy from a branch）

页面结构：

- **首页**：《开悟》封面 + 五篇目录（每篇列出章节与主旨）
- **篇页**：篇名、本篇线索、章节列表（含每章要点）
- **章节页**：按「一句话主旨 → 本章导读 → 核心要点 → 正文 → 关键术语 → 下一章衔接」呈现书稿，附上一章/下一章导航
- **资料卡片附录**：全书 191 条知识记录，可按篇、章节筛选
- **搜索**：同时搜索书稿章节与资料卡片

数据按需加载：

- 首屏只加载 `docs/data/index.json`（目录与章节元数据）
- 进入章节时加载 `docs/data/chapters/<slug>.json`
- 打开资料卡片附录、卡片详情或搜索时加载 `docs/data/library.json`
- 首次搜索时加载 `docs/data/search-index.json`

FastAPI 接口（与静态数据同结构）：

- `GET /api/health`
- `GET /api/index`
- `GET /api/library`
- `GET /api/search-index`
- `GET /api/chapters/{slug}`

更新线上网站：

```bash
python3 build.py && python3 export_site.py
git add -A && git commit -m "Update knowledge base" && git push
```

推送需要 GitHub 凭据。
