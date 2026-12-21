# 经济人知识库（econ-kb）

围绕「理性经济人」分析框架与直播语料的知识卡片库：概念、命题、模型、案例、反例、人物、学派、争议，以及观点、预测、做法、术语、服务。
当前为 **SQLite + FTS5** 单文件版，适合手机上直接跑；后续可平滑迁到 Postgres。

## 快速开始

```bash
cd /root/workspace/econ-kb
python3 build.py                 # 重建 econ_kb.db
python3 kb.py stats              # 统计
python3 kb.py search 激励        # 全文/别名/标签检索
python3 kb.py show homo-economicus
python3 kb.py neighbors coase
python3 kb.py list --type case
python3 kb.py list --tag 行为经济学
python3 kb.py tags

# 生成并预览网站
python3 export_site.py
cd docs && python3 -m http.server 8080
# 浏览器打开 http://127.0.0.1:8080
```

## 文件

| 文件 | 说明 |
|---|---|
| `schema.sql` | 表结构、约束、FTS5 触发器 |
| `seed.py` | 经济理论种子（71 张卡、106 条关系、18 个出处） |
| `knowledge_livestream.py` | 直播语料（64 张卡、134 条关系、3 个出处，全部 draft） |
| `build.py` | 删库重建并合并导入 |
| `kb.py` | 查询 CLI |
| `export_site.py` | 把数据库导出为 `docs/data.json` |
| `docs/` | GitHub Pages 静态站点（`index.html`、`style.css`、`app.js`、`data.json`） |
| `econ_kb.db` | 生成的数据库 |

## GitHub Pages 静态网站

站点在 `docs/`，纯静态、无后端、无外部 CDN，支持搜索、类型/状态/标签筛选、卡片详情、关系跳转和深浅色切换。

### 本地预览

```bash
cd /root/workspace/econ-kb
python3 export_site.py
cd docs && python3 -m http.server 8080
```

### 发布步骤

1. 在 GitHub 新建空仓库（例如 `econ-kb`），不要勾选初始化 README。
2. 在本机执行（把 `USER/REPO` 换成你的 GitHub 用户名和仓库名）：

```bash
cd /root/workspace/econ-kb
git init -b main
git add .
git commit -m "Knowledge base and GitHub Pages site"
git remote add origin https://github.com/USER/REPO.git
git push -u origin main
```

3. 打开仓库 **Settings → Pages**：
   - Source 选 **Deploy from a branch**
   - Branch 选 `main`，目录选 `/docs`
   - 点击 **Save**
4. 等 1–2 分钟，访问 `https://USER.github.io/REPO/`。

推送需要你的 GitHub 凭据（HTTPS 用 Personal Access Token 作密码，或改用 SSH remote）。本机目前没有配置 git 用户与 GitHub 登录，所以没有自动推送。

### 更新网站

改完数据库后执行：

```bash
python3 build.py
python3 export_site.py
git add -A && git commit -m "Update knowledge base" && git push
```

## 表结构

- `nodes` 知识卡片：`slug` 唯一标识、`type`（concept/proposition/model/case/counterexample/person/school/dispute/claim/prediction/practice/term/service）、`statement` 一句话主张、`body` 正文、`assumptions`（JSON 数组）、`boundary` 适用边界、`extra`（JSON 对象：价格/时限等）、`status`（draft/reviewed/published/archived）、`importance` 1–5
- `aliases` 别名（检索用）
- `tags` + `node_tags` 标签
- `edges` 关系：`derives/supports/refutes/depends/applies_to/illustrates/critiques/proposes/asserts/predicts/offers/contradicts/part_of/related`
- `sources` 出处；`citations` 卡片↔出处（`locator` 定位，`quote` 可选原文）
- `revisions` 修订快照（后续做编辑留痕）
- `nodes_fts` FTS5 trigram 全文索引（标题/陈述/正文/边界），由触发器自动同步
- `meta` 版本与构建信息

## 知识入库

### 方式 A：改数据文件后重建（推荐，便于版本管理）

往 `seed.py` 或 `knowledge_livestream.py` 的 `NODES` 追加一张卡：

```python
dict(
    slug="my-card", type="concept", title="卡片标题", importance=4,
    statement="一句话核心主张。",
    body="展开说明。",
    assumptions=["前提一", "前提二"],
    boundary="适用边界 / 反例条件。",
    extra={"price": "100元"},          # 可选
    status="draft",                    # 可选，默认 published（种子）/ draft（直播语料）
    aliases=["别名"], tags=["标签"],
    citations=[("source-key", "章节/页码")],
)
```

往 `EDGES` 追加关系：`("源slug", "目标slug", "关系", "备注")`。
往 `SOURCES` 追加出处。然后 `python3 build.py`。

### 方式 B：直接写数据库

```sql
INSERT INTO nodes (slug,type,title,statement,status) VALUES ('x','concept','标题','陈述','draft');
```

注意 `nodes_fts` 触发器会自动维护索引；改 `nodes` 后按需记录 `revisions`。

## 约定

- 每条知识写清 **前提假设** 与 **适用边界/反例**，避免做成单向宣传。
- 卡片是原子化的：一条主张一张卡，概念之间用 `edges` 连起来。
- 引用只写真实出处；未核实的内容 `status` 用 `draft`。
- FTS 检索：查询 ≥3 字符走 trigram 全文，短词/别名/标签走 LIKE。

## 直播语料（2026-11 导出）

三场直播的 AI 纪要与对应原始转写已入库，作为 `draft` 语料，含出处（section 级定位）：

- 黄老板直播谈经济常识与AI短剧创业 — `export_1795949301393.md` / 转写 `export_1795949278786.md`
- 主播直播谈债务本质与YouTube规划 — `export_1795949037993.md` / 转写 `export_1795948945810.md`
- 袁天罡直播谈时政预测与AI实体化 — `export_1795862569196.md` / 转写 `export_1795862326733.md`（`export_1795862521225.md` 为同内容副本）

入库 64 张卡：总览 1、人物 2、术语 6、观点 31、预测 6、做法 14、服务 4。
直播语料均为讲者观点/做法/预测，未核实；敏感与争议内容仅作语料记录，发布前需人工审核。

## 当前状态

- 理论种子卡为 `published`（示例/校准数据）；直播语料卡为 `draft`（64 张）。
- 尚未做：导入脚本、Web 界面、RAG 问答、编辑审核流。
