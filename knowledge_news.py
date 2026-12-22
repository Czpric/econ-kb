# -*- coding: utf-8 -*-
"""现实对照：2026-12-22 黄仁勋与英伟达相关新闻。

这一组卡片不是袁天罡K的原话，而是编者按他的『信用』框架做的现实案例分析。
来源为新浪财经 2026-12-22 的公开报道；新闻会变化，分析不等于投资建议。
"""

N1 = "news-sina-huang-letter-20261222"
N2 = "news-sina-huang-apology-20261222"
N3 = "news-sina-huang-ai-open-20261222"
N4 = "news-sina-huang-huggingface-20261222"
N5 = "news-sina-ai-chip-financing-20261222"
N6 = "news-sina-burry-ai-bubble-20261222"

SOURCES = {
    N1: dict(kind="web", title="黄仁勋内部年终信：I’m all in（附全文）",
             author="市场资讯/财闻", year=2026, publisher="新浪财经",
             url="https://finance.sina.com.cn/stock/usstock/c/2026-12-22/doc-inkeyatx7323451.shtml",
             license="public", note="2026-12-22 07:41；援引 CNBC 获取的节日邮件"),
    N2: dict(kind="web", title="黄仁勋向英伟达员工致歉并打气 誓言全力以赴",
             author="环球市场播报", year=2026, publisher="新浪财经",
             url="https://finance.sina.com.cn/stock/usstock/c/2026-12-22/doc-inkexwnk0985715.shtml",
             license="public", note="2026-12-22 03:52"),
    N3: dict(kind="web", title="黄仁勋致员工信呼吁保持AI开放，英伟达股价连涨四日",
             author="微博财经-财道工作室", year=2026, publisher="新浪财经",
             url="https://finance.sina.com.cn/stock/wbstock/2026-12-22/doc-inkeypka0932333.shtml",
             license="public", note="2026-12-22 10:24；提及 12 月 16-21 日股价四连涨 18.64%"),
    N4: dict(kind="web", title="美参议员沃伦敦促司法部严格审查英伟达收购Hugging Face交易",
             author="环球市场播报", year=2026, publisher="新浪财经",
             url="https://finance.sina.com.cn/stock/usstock/c/2026-12-22/doc-inkeyaue2709284.shtml",
             license="public", note="2026-12-22 07:39；交易金额 129.3 亿美元"),
    N5: dict(kind="web", title="摩根大通称AI芯片融资或为2027年投资级债券市场最大挑战",
             author="环球市场播报", year=2026, publisher="新浪财经",
             url="https://finance.sina.com.cn/stock/usstock/c/2026-12-22/doc-inkeyauh1017636.shtml",
             license="public", note="2026-12-22 07:59；AI 相关投资级债券发行预测"),
    N6: dict(kind="web", title="“大空头”迈克尔·伯里再发警告：AI泡沫已破裂，2027年会真相大白",
             author="投资者内参", year=2026, publisher="新浪财经",
             url="https://cj.sina.com.cn/articles/view/7980967831/1dbb3e79700101jfr9",
             license="public", note="2026-12-22 09:53"),
}


def card(slug, type_, title, statement, *, body="", assumptions=None, boundary="",
         importance=3, aliases=None, tags=None, citations=None, extra=None):
    return dict(slug=slug, type=type_, title=title, statement=statement, body=body,
                assumptions=assumptions or [], boundary=boundary, importance=importance,
                status="draft", aliases=aliases or [], tags=tags or [],
                citations=citations or [], extra=extra or {})


NODES = [
    card("case-huang-return", "case", "黄仁勋复任 CEO 与个人风波",
         "2026年11月23日，英伟达董事会恢复黄仁勋的总裁、CEO和董事职务；12月21日，他发内部年终信，为个人过失道歉，称『我让你们失望了』，并承诺『全力以赴』。",
         body="新闻称此前数周英伟达经历高层丑闻与监管风波；黄仁勋复任 CEO 近一个月。英伟达股价自10月创纪录高点跌逾40%，但12月16日至21日连涨四个交易日，累计上涨18.64%。",
         boundary="现实新闻对照，不是袁天罡K原话；股价受多重因素影响，不能把跌幅或反弹全部归因于个人信用。",
         importance=4, aliases=["黄仁勋致歉", "黄仁勋复任"], tags=["现实对照", "黄仁勋", "英伟达", "股市"],
         citations=[(N1, "正文"), (N2, "正文"), (N3, "正文")]),

    card("claim-huang-credit-risk", "claim", "个人信用会被股市定价为关键人风险",
         "把黄仁勋的个人风波与英伟达股价放在一起看：当关键人物的信用受到质疑，市场会重新定价『关键人风险』；但40%的回撤也可能包含AI估值、监管与融资环境等更广泛因素。",
         body="2026年12月22日报道：英伟达股价自10月高点跌逾40%，12月16-21日四连涨18.64%；12月21日黄仁勋为个人过失道歉。同期市场还出现AI泡沫警告、反垄断审查与AI芯片融资压力。",
         boundary="编者分析，不是讲者原话；因果不能单一归因；不构成投资建议。",
         importance=4, aliases=["关键人风险", "个人信用"], tags=["现实对照", "个人信用", "关键人风险", "股市"],
         citations=[(N1, "正文"), (N3, "正文"), (N5, "正文"), (N6, "正文")]),

    card("claim-ai-capex-credit", "claim", "AI 资本开支正在变成信用市场问题",
         "摩根大通预计，2027年AI相关投资级债券发行额将从2026年的近3000亿美元增至4500亿美元，其中数据中心与GPU相关发行将从430亿美元升至2250亿美元；AI资本开支正在变成信用市场问题。",
         body="该行称，GPU使用寿命相对较短，相关融资预计集中在3-5年期限；2027年投资级债券发行总额预计达2.1万亿美元。其投资级融资全球联席主管John Servidea称，进入2027年最大的问题是市场承接能力。",
         boundary="投行预测，不是已发生事实；不构成投资建议。",
         importance=3, aliases=["AI芯片融资", "AI债券"], tags=["现实对照", "AI", "信用市场", "债券"],
         citations=[(N5, "正文")]),

    card("claim-huang-antitrust-risk", "claim", "英伟达收购 Hugging Face 面临反垄断审查",
         "2026年12月21日，美国参议员伊丽莎白·沃伦呼吁司法部严格审查英伟达以129.3亿美元收购Hugging Face的交易；该交易预计2027年上半年完成。",
         body="沃伦警告交易可能巩固英伟达在AI芯片市场的主导地位，使其更有能力操纵市场；Hugging Face CEO称英伟达已在SEC文件中承诺保持平台中立开放，交易已历经近四个月审查；今年10月有报道称司法部正在调查该收购是否使英伟达掌控关键AI分发平台。",
         boundary="监管审查尚在进行，未定论；不构成投资建议。",
         importance=3, aliases=["Hugging Face 收购", "英伟达反垄断"], tags=["现实对照", "英伟达", "监管", "反垄断"],
         citations=[(N4, "正文")]),

    card("claim-ai-bubble-counterpoint", "claim", "AI 泡沫警告：伯里清仓英伟达看涨期权",
         "与英伟达四日反弹同时，迈克尔·伯里警告AI泡沫实际上已经破裂，市场要到2027年才会普遍意识到；他称已卖出全部英伟达看涨期权，不再持有英伟达相关仓位。",
         body="伯里担心AI基础设施投资规模远超商业回报，超大规模云服务商未来两到三年将面临艰难抉择；他还称准备做空Anthropic，并担忧甲骨文对OpenAI的巨额押注。",
         boundary="做空者的个人观点，不是事实；不构成投资建议。",
         importance=3, aliases=["AI泡沫", "迈克尔·伯里"], tags=["现实对照", "AI", "股市", "反方观点"],
         citations=[(N6, "正文")]),

    card("claim-huang-ai-open", "claim", "黄仁勋年终信：AI 必须开放且安全",
         "黄仁勋在年终信中把AI开放与安全作为重点，称AI属于所有人，并列举开源模型与智能体安全技术OpenShell；同时宣布加强董事会监督及合规、安全、情报领导层。",
         body="信中列举面向智能体的Nemotron、物理AI的Cosmos、机器人的GR00T、自动驾驶的Alpamayo、气候的Earth-2与生物学的Proteina-Complexa；并提到Vera Rubin已全面投产、2027年的DSX POD与Kyber Galaxy。",
         boundary="公司自述与公关表述；未独立核实；不构成投资建议。",
         importance=3, aliases=["AI开放与安全", "黄仁勋年终信"], tags=["现实对照", "黄仁勋", "AI", "公司治理"],
         citations=[(N1, "正文"), (N3, "正文")]),
]

EDGES = [
    ("term-server", "claim-huang-credit-risk", "related", "服务器信誉的现实对照"),
    ("claim-risk-premium-credit", "claim-huang-credit-risk", "related", "风险溢价与信誉"),
    ("person-huang-renxun", "case-huang-return", "related", "黄仁勋现实案例"),
    ("case-huang-return", "claim-huang-credit-risk", "related", ""),
    ("claim-huang-credit-risk", "claim-ai-capex-credit", "related", ""),
    ("claim-huang-credit-risk", "claim-huang-antitrust-risk", "related", ""),
    ("claim-huang-credit-risk", "claim-ai-bubble-counterpoint", "related", ""),
    ("claim-huang-ai-open", "claim-huang-credit-risk", "related", ""),
]
