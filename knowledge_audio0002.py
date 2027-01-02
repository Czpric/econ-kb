# -*- coding: utf-8 -*-
"""AUDIO-0002 研究卡片：从深度研究报告抽取的 27 张研究卡片，已分散进原四篇。

这些卡片是研究判断/证据梳理，不是袁天罡K的直播原话。
来源：AUDIO-0002 原始 ASR 转写与 2027-01-02 深度研究报告。
"""

A2 = "audio-0002-transcript-20251213"
R2 = "audio-0002-research-report-20270102"

SOURCES = {
    A2: dict(
        kind="transcript",
        title="AUDIO-0002 直播 ASR 转写（2025.12.13）",
        author="匿名直播主播 / ASR",
        year=2025,
        publisher="用户上传",
        url=None,
        license="private",
        note="270 个发言段，00:01–02:11:06；无原始音频与讲者身份元数据",
    ),
    R2: dict(
        kind="article",
        title="AUDIO-0002《生态位、代偿心理与强者心态》深度研究报告",
        author="AI 研究整理（用户提供）",
        year=2027,
        publisher="用户上传",
        url=None,
        license="private",
        note="研究日期 2027-01-02；证据等级 E0–E3；含 27 张 KNOW 研究卡片",
    ),
}


def card(slug, type_, title, statement, *, body="", boundary="", importance=3,
         aliases=None, tags=None, citations=None, extra=None):
    return dict(
        slug=slug,
        type=type_,
        title=title,
        statement=statement,
        body=body,
        assumptions=[],
        boundary=boundary,
        importance=importance,
        status="draft",
        aliases=aliases or [],
        tags=tags or [],
        citations=citations or [],
        extra=extra or {},
    )


def research_card(num, slug, type_, title, statement, body, *, evidence, audio,
                  boundary, importance=3, aliases=None, tags=None):
    return card(
        slug, type_, title, statement,
        body=body,
        boundary=boundary + " 研究卡片，不是讲者原话；证据等级为报告判断，不构成投资、医疗、法律或心理建议。",
        importance=importance,
        aliases=aliases or [title],
        tags=["研究卡片", "AUDIO-0002", evidence] + (tags or []),
        citations=[(A2, audio), (R2, f"KNOW-0002-{num:03d}")],
        extra={"evidence": evidence, "audio": "AUDIO-0002", "report_id": f"KNOW-0002-{num:03d}"},
    )


NODES = [
    research_card(1, "know-0002-001-public-goods-government", "concept",
        "公共品与政府价值边界",
        "政府与公共部门通过公共品、产权、法治、稳定预期和再分配参与价值创造，不能等同于直接生产市场商品。",
        "公共品具有非排他/非竞争性，市场供给不足；制度降低交易成本；政府也会寻租、官僚膨胀和失灵。"
        "理论来源：Samuelson (1954)、Bator (1958)、Coase (1937)、North (1990)、公共选择。",
        evidence="E3", audio="00:52–01:32",
        boundary="具体政府项目效果需个案分析；公共品边界随技术与制度变化；“价值”定义多元。",
        importance=4, aliases=["公共品", "政府价值", "公共价值"], tags=["政治经济", "制度"]),

    research_card(2, "know-0002-002-soft-budget-soe", "concept",
        "软预算约束与国企效率",
        "国企、银行或地方政府因隐性担保与政策负担形成软预算约束，可能导致过度投资、低效与资源错配。",
        "政策性负担→亏损兜底→投资不敏感于回报；信贷偏向国企→民企融资难；垄断与准入租金。"
        "理论来源：Kornai (1986)、Hsieh & Klenow (2009)、Song et al. (2011)、Megginson & Netter (2001)。",
        evidence="E3", audio="00:01–02:20",
        boundary="国企也提供公共品、战略能力与应急功能；改革和竞争可改善；不能把“国企=罪魁”当作单因结论。",
        aliases=["软预算约束", "国企效率"], tags=["政治经济", "国企", "金融"]),

    research_card(3, "know-0002-003-medical-induced-demand", "claim",
        "医疗诱导需求与过度医疗",
        "在信息不对称、按项目付费或“以药养医”下，医生或医院可能增加检查、用药和手术，形成诱导需求。",
        "诱导需求、防御医疗、患者偏好、医院扩张与支付制度共同作用；不是所有医生或手术都如此。"
        "理论来源：Arrow (1963)、Evans (1974)、McGuire (2000)、Yip & Hsiao (2008)、Currie et al. (2011)。",
        evidence="E3", audio="09:07–11:41",
        boundary="过度医疗的定义与测量有争议；国外也存在；支付改革会改变行为；不能污名化医生群体。",
        tags=["医疗", "公共政策", "激励"]),

    research_card(4, "know-0002-004-skill-portability", "concept",
        "职业弹性与技能可携带性",
        "个人技能与资格在组织、行业和地域之间迁移的能力，核心区分通用技能与专用技能。",
        "医生执照/专业技能较强可携带；公务员或国企的行政、协调、写作技能部分可迁移，但受平台、制度、年龄和地域影响。"
        "理论来源：Becker (1964)、Kleiner (2006)、职业许可与劳动经济研究。",
        evidence="E2/E3", audio="09:07–09:50；05:04–06:44",
        boundary="平台、医保、职称与地域限制真实存在；并非所有医生都能独立执业；通用技能也需要网络与机会。",
        aliases=["技能弹性", "可携带技能"], tags=["职业", "人力资本", "体制"]),

    research_card(5, "know-0002-005-macro-micro-gap", "concept",
        "宏观—微观体感差距",
        "GDP 等总量增长与居民主观体感可能背离，因为分配、资产、就业、价格与预期不同。",
        "2024 年中国 GDP +5.0%，同时房地产投资 −10.6%、PPI −2.2%、青年失业 15.7%，可解释总量与体感反差；全球增长也在放缓与分化。"
        "理论来源：Kuznets、Sen (1999)、Easterlin (1974)、Case et al. (2005)、Robinson (1950)。",
        evidence="E3", audio="16:17–18:47",
        boundary="体感主观且难测量；GDP 仍有信息量；不能用“体感”否定统计，也不能用总量否定个体困难。",
        aliases=["宏观与体感", "总量与体感"], tags=["宏观", "分配", "统计"]),

    research_card(6, "know-0002-006-war-economy-net-loss", "claim",
        "战争经济的净损失",
        "战争或冲突通常造成死亡、流离失所、贸易、旅游、投资与基础设施损失；重建和国防支出只是部分、短期效应，净福利为负。",
        "2025 年泰柬冲突造成 20 万以上平民流离失所；缅甸 2024/25 负增长。"
        "理论来源：Bastiat (1850) 破窗谬误、Keynes 乘数、发展经济学与冲突经济学。",
        evidence="E3", audio="17:00–18:01",
        boundary="不同冲突与国家差异很大；短期特定行业可能有重建/国防需求；不能美化战争。",
        tags=["战争", "宏观经济", "发展"]),

    research_card(7, "know-0002-007-contempt-attack-loop", "model",
        "厌蠢—攻击正反馈闭环",
        "轻蔑/厌蠢→意图推断→反驳/争高低→红温/反刍→确认偏误→更强轻蔑的循环。",
        "情绪、认知、地位与网络环境共同作用；干预包括重新评价、暂停、设定边界、共情与制度约束。"
        "理论来源：Rozin et al. (1999)、Gottman、Lazarus、Gross、Nolen-Hoeksema、Kunda。",
        evidence="E2/E3", audio="41:23–45:21",
        boundary="不是所有冲突都是厌蠢；真实不公与利益冲突存在；合理愤怒可能有功能；因果关系可能双向。",
        aliases=["厌蠢闭环", "红温闭环"], tags=["情绪", "认知", "关系"]),

    research_card(8, "know-0002-008-contempt-relational-cost", "claim",
        "轻蔑的关系成本",
        "轻蔑是贬低他人的道德情绪，会降低共情与信任，预测亲密关系与长期关系恶化。",
        "表达轻蔑通常比愤怒或批评更伤关系；机制是地位贬低→去人化→沟通失效→防御/攻击→关系破裂。"
        "理论来源：Gottman & Levenson (1992)、Rozin et al. (1999)、Fischer & Roseman。",
        evidence="E3", audio="41:23–46:53",
        boundary="存在文化与语境差异；相关不等于“轻蔑必然导致破裂”；长期关系需综合判断。",
        tags=["关系", "情绪", "沟通"]),

    research_card(9, "know-0002-009-power-dependence-exchange", "concept",
        "权力依赖与社会交换",
        "权力来自他人对资源的依赖、替代选择的多少与互惠关系；关系可理解为交换与权力平衡。",
        "资源（金钱、职位、信息、关系、情感）→依赖→权力；互惠、退出与联盟改变权力；不平等会被制度与文化强化。"
        "理论来源：Emerson (1962)、Blau (1964)、Pfeffer & Salancik (1978)、Burt (1992)。",
        evidence="E3", audio="47:15–53:19",
        boundary="情感、文化与道德不能被还原为交换；权力是多维的；并非所有关系都是交易。",
        aliases=["权力依赖", "社会交换"], tags=["社会学", "组织", "权力"]),

    research_card(10, "know-0002-010-ecological-niche-misuse", "concept",
        "生态位隐喻的误用",
        "生态学中的 niche 指物种在环境中的位置与资源利用，不是社会等级；讲者将其改写为社会层级与话语权。",
        "社会“生态位”混合了资源、地位、声望与合法性，应拆成可测变量；高位者也会犯错，低位者也有价值。"
        "理论来源：Elton (1927)、Hutchinson (1957)、Hannan & Freeman (1977)、Ridgeway (2014)。",
        evidence="E2/E1", audio="47:15–51:37",
        boundary="作为隐喻或定位分析可用；不能当自然规律或为等级辩护；等级假设与测量都模糊。",
        aliases=["生态位", "社会生态位"], tags=["概念辨析", "社会分层", "生态学"]),

    research_card(11, "know-0002-011-compensation-inferiority", "concept",
        "代偿与自卑—优越",
        "自卑感可以驱动补偿、成就，也可能形成过度补偿、优越感与保护壳；并非所有行为都源于自卑。",
        "Adler 的补偿/生活风格、A. Freud 的防御机制可解释部分现象；讲者把“自卑且自负”当作保护框。",
        evidence="E2/E1", audio="01:00:57–01:04:04",
        boundary="心理概念难实证；不能据此诊断他人；将一切归因于自卑是过度归因。",
        aliases=["代偿", "过度补偿", "自卑—优越"], tags=["心理学", "家庭", "防御机制"]),

    research_card(12, "know-0002-012-family-power-gender-script", "counterexample",
        "家庭权力不决定性别脚本",
        "家庭权力与教养会影响孩子，但“父强母弱/母强父弱→妈宝、弱男、女慕强、出轨”是过度决定论。",
        "父亲参与、教养、冲突、经济、基因、同伴与媒体多因交互；90% 家庭二分类没有证据；单亲、同性、重组家庭构成反例。"
        "理论来源：Bandura、Bowlby、Minuchin、Sarkadi et al.、Turkheimer、Patterson。",
        evidence="E1–E3", audio="56:18–01:24:46",
        boundary="家庭影响存在但非决定；变量模糊且有污名化风险；不能推出“出轨”等个体结果。",
        aliases=["家庭代偿模型", "家庭权力"], tags=["家庭", "性别", "反例"]),

    research_card(13, "know-0002-013-role-model-social-learning", "theory",
        "角色模板与社会学习",
        "儿童通过观察、模仿与替代强化学习角色；父母是重要但非唯一的模板。",
        "父亲参与与儿童发展相关（效应中小）；母亲、教师、同伴与媒体也可提供模板；关系质量往往比“强弱”更重要。"
        "理论来源：Bandura (1977)、Sarkadi et al. (2008)、McLanahan & Sandefur (1994)。",
        evidence="E3", audio="57:17–01:00:56",
        boundary="不是决定论；父亲缺席存在混杂；单亲/同性家庭提供反例；受文化影响。",
        aliases=["角色模板", "社会学习", "榜样"], tags=["发展心理学", "家庭", "学习"]),

    research_card(14, "know-0002-014-dominance-prestige", "concept",
        "支配与声望：两种“强”",
        "支配（dominance，强制/威胁）与声望（prestige，能力/慷慨）是获得地位的两种路径，不能混为“强”。",
        "讲者把“强/慕强”混为一谈；女性或下属可能更偏好声望、能力与资源；支配短期有效但代价高。"
        "理论来源：Cheng et al. (2013)、Henrich & Gil-White (2001)、Ridgeway。",
        evidence="E3", audio="01:16:12–01:19:46",
        boundary="定义与测量有差异；性别与文化会调节；不是所有人都适用。",
        aliases=["支配", "声望", "慕强"], tags=["社会心理", "地位", "择偶"]),

    research_card(15, "know-0002-015-mate-preference-evidence", "claim",
        "择偶偏好的证据边界",
        "平均性别偏好差异存在（女性更重资源/地位，男性更重外貌），但效应中等、个体变异大，偏好不等于实际吸引。",
        "线上约会与快速约会显示外貌、收入、教育、性格都影响匹配；关系结果还取决于依恋、沟通与承诺；“慕强/黄毛”不是铁律。"
        "理论来源：Buss (1989)、Lippa (2007)、Eastwick et al. (2014)、Hitsch et al. (2010)、Eagly & Wood (1999)。",
        evidence="E3", audio="30:58–31:44；01:16–01:22",
        boundary="样本与文化限制；自我报告与短期/长期差异；不能据此预测个体或推出“出轨”。",
        tags=["择偶", "性别", "证据边界"]),

    research_card(16, "know-0002-016-career-priority-condition", "claim",
        "事业优先的条件性",
        "事业与自我提升可增加资源、自主和选择，但不保证爱情；事业与关系可能冲突，也可能互补。",
        "经济独立、技能与自信有益；过度工作、自恋或控制会伤害关系；情感求助不等于“没事业心”。"
        "理论来源：Becker (1981)、Rusbult (1980)、Addis & Mahalik (2003)、工作—家庭研究。",
        evidence="E2/E3", audio="29:18–31:44",
        boundary="个体与文化差异大；事业成功不等于关系成功；“优秀自然有对象”只是讲者判断。",
        tags=["职业", "情感", "选择"]),

    research_card(17, "know-0002-017-info-broker-org-politics", "concept",
        "组织政治中的信息中介",
        "在组织中汇总、解释与传递信息的人可占据中介位置，获得信息与影响收益，也可能被视为告密或操纵。",
        "D 的“客观说优点+支持”是向上影响、印象管理与信息中介；效果依赖老板信任与组织透明。"
        "理论来源：Burt (1992)、Pfeffer (1981)、Goffman (1959)、Ferris et al. (2005)、Kurland & Pelled (2000)。",
        evidence="E2/E3", audio="01:30:41–01:48:37",
        boundary="伦理与信任风险；透明组织中收益降低；D 也可能失败；ABCD 案例本身证据较弱。",
        aliases=["信息中介", "组织政治"], tags=["组织", "职场", "权力"]),

    research_card(18, "know-0002-018-abcd-model-risk", "claim",
        "ABCD 模型的规范风险",
        "ABCD 是讲者对职场角色的启发式分类，不是科学模型；“D 必胜”带有自证、不可证伪与伦理风险。",
        "A 认知高没能力、B 有能力没认知、C 吃瓜、D 强者；D 说好话、客观支持、向上汇报；A 被清除。"
        "理论来源：组织政治、政治技能研究；ABCD 为讲者归纳。",
        evidence="E1/E0", audio="01:27:18–01:53:30",
        boundary="标签化、操纵、忽视绩效与伦理；“A/C 自认 D”会压制质疑；不适合作为真实人事判断。",
        aliases=["ABCD", "ABCD 角色"], tags=["职场", "组织政治", "模型批判"]),

    research_card(19, "know-0002-019-career-transfer-metaphor", "claim",
        "转职隐喻与职业探索",
        "职业发展不是游戏转职；探索、技能积累、反馈与转换都可能发生，路径依赖存在但不是终身锁定。",
        "讲者说“直接到 D、不能先 A/B、转职卡一辈子”；实际上 A 的认知与 B 的能力是 D 的组成部分，再培训与跳槽常见。"
        "理论来源：Marcia (1966)、Savickas (2005)、Ericsson et al. (1993)、Arthur (1989)。",
        evidence="E2/E3", audio="01:52:00–01:53:30",
        boundary="机会、年龄、学历与家庭约束真实存在；不是所有人都能自由转换。",
        tags=["职业", "路径依赖", "学习"]),

    research_card(20, "know-0002-020-longwave-cycle-unfalsifiable", "counterexample",
        "长波/甲子周期不可证伪",
        "60 年、甲子、红羊、日月同辉作为预测缺乏可证伪指标；长波理论本身有争议，天象没有社会因果。",
        "讲者的“历史呼应”“自己对照”没有时间、概率或反驳条件，容易产生确认偏误、后见之明与巴纳姆效应。"
        "理论来源：Kondratiev、Popper、Tetlock、Fischhoff、Forer、Merton。",
        evidence="E0/E3", audio="24:31–27:15；33:05–34:10；02:07–02:10",
        boundary="可作为文化意义与不确定性管理研究；不能作事实、投资或医疗依据；尊重信仰不等于放弃证据标准。",
        aliases=["红羊", "六十甲子", "日月同辉"], tags=["周期", "命理", "可证伪性"]),

    research_card(21, "know-0002-021-prophecy-confirmation-bias", "claim",
        "预言模糊性与确认偏误",
        "模糊、不可证伪的预言容易让人觉得“应验”，因为确认偏误、后见之明、巴纳姆效应与选择性记忆。",
        "预言若没有时间、指标、概率与失败记录，信徒会记住命中、忽略失败，并可能形成自我实现。"
        "理论来源：Wason (1960)、Fischhoff (1975)、Forer (1949)、Merton (1948)。",
        evidence="E3", audio="24:31–27:15；02:09–02:10",
        boundary="不是所有预测都无效；可校准预测存在；文化意义需与事实主张分开。",
        tags=["认知偏差", "预测", "命理"]),

    research_card(22, "know-0002-022-trust-goods-versioning", "concept",
        "知识产品的信任品与版本化",
        "知识、课程与运势属于质量难评的信任品，依赖品牌、口碑、权威与稀缺；版本化、分章节、作业可作筛选与价格歧视。",
        "盗版、定价、私域与社群运营围绕信息不对称展开；消费者保护、退款与评价是约束。"
        "理论来源：Nelson (1970)、Darby & Karni (1973)、Shapiro & Varian (1999)、Spence (1973)、Cialdini (1984)。",
        evidence="E2/E3", audio="01:53:34–02:11:06",
        boundary="课程效果难测；营销可能操纵；品牌不能代替质量；需消费者保护与退款机制。",
        aliases=["信任品", "知识付费", "版本化"], tags=["知识付费", "商业", "信息不对称"]),

    research_card(23, "know-0002-023-copyright-rights-protection", "claim",
        "著作权与维权策略",
        "著作权自动产生，保护表达与信息网络传播；登记是初步证明；“隐性词汇”不保护思想；“养肥再杀/社死”有法律风险。",
        "回放、课程与盗版涉及复制权、信息网络传播权、赔偿与刑事风险；取证、时效与平台治理重要；公开羞辱可能侵犯名誉/隐私。"
        "理论来源：《著作权法》(2020)、刑法第 217 条、民法典第 188 条等。",
        evidence="E3", audio="02:01:40–02:02:20；01:54–02:00",
        boundary="跨境、匿名与执行成本高；版权与可及性需平衡；不构成法律意见。",
        tags=["版权", "法律", "知识付费"]),

    research_card(24, "know-0002-024-privacy-pseudonymity", "claim",
        "个人信息最小化与伪匿名",
        "编号化与去标识可降低风险，但不是匿名；PIPL 仍适用；应遵循数据最小化、同意、安全与第三方管理。",
        "编号与支付、快递、聊天、社媒仍可关联；八字/出生信息属于个人信息，可能构成敏感信息；存在重识别与泄露风险。"
        "理论来源：《个人信息保护法》(2021)、Nissenbaum 情境完整性。",
        evidence="E3", audio="02:05:57–02:08:40",
        boundary="法律执行与跨境问题；技术与组织管理差异；消费者同意不能替代安全义务。",
        aliases=["伪匿名", "个人信息保护", "编号化"], tags=["隐私", "法律", "数据"]),

    research_card(25, "know-0002-025-social-death-reputation-risk", "claim",
        "社会性死亡的声誉制裁风险",
        "公开羞辱/社死是一种声誉制裁，可能威慑侵权，也可能侵犯名誉、隐私，构成网暴或敲诈。",
        "讲者的“养肥杀/社死/赔偿分举报者”策略需要按法律与比例原则审视；存在误伤、反噬与不可控扩散。",
        evidence="E2/E1", audio="01:57:40–01:58:15；01:59:27–02:00:17",
        boundary="仅作风险分析，不应作为行动建议；个案与平台反应不可预测。",
        tags=["声誉", "网络暴力", "法律风险"]),

    research_card(26, "know-0002-026-language-capital-migration", "concept",
        "语言资本与迁移门槛",
        "语言、教育与技能是人力资本；移民受制度、网络与资源筛选；英语必要但非充分；免签不等于安全。",
        "新加坡 EP/COMPASS 有薪资与积分门槛；日本 HSP/日语/经营签证路径不同；家庭资源、选择与回流也影响迁移。"
        "理论来源：Becker (1964)、Bourdieu (1986)、Borjas (1987)、Lee (1966)、Massey (1993)。",
        evidence="E2/E3", audio="19:05–22:46",
        boundary="特权、风险、文化与家庭约束；英语不是唯一资本；政策会变化。",
        aliases=["语言资本", "移民门槛", "英语"], tags=["迁移", "教育", "人力资本"]),

    research_card(27, "know-0002-027-financial-economic-literacy", "concept",
        "金融/经济素养",
        "金融与经济知识帮助识别风险、理解复利、分散与激励，但不等于能预测宏观或市场。",
        "学习金融/经济有助于理解宏观数据、分配、资产价格与就业，也能防骗；但素养可能带来过度自信。"
        "理论来源：Lusardi & Mitchell (2014)、行为金融与金融教育研究。",
        evidence="E3", audio="18:07–18:47",
        boundary="教育效果异质；复杂产品与结构性风险仍存在；不能把“了解”当“预测”。",
        aliases=["金融素养", "经济素养"], tags=["金融", "教育", "风险"]),
]

_SLUG = {
    1: "know-0002-001-public-goods-government",
    2: "know-0002-002-soft-budget-soe",
    3: "know-0002-003-medical-induced-demand",
    4: "know-0002-004-skill-portability",
    5: "know-0002-005-macro-micro-gap",
    6: "know-0002-006-war-economy-net-loss",
    7: "know-0002-007-contempt-attack-loop",
    8: "know-0002-008-contempt-relational-cost",
    9: "know-0002-009-power-dependence-exchange",
    10: "know-0002-010-ecological-niche-misuse",
    11: "know-0002-011-compensation-inferiority",
    12: "know-0002-012-family-power-gender-script",
    13: "know-0002-013-role-model-social-learning",
    14: "know-0002-014-dominance-prestige",
    15: "know-0002-015-mate-preference-evidence",
    16: "know-0002-016-career-priority-condition",
    17: "know-0002-017-info-broker-org-politics",
    18: "know-0002-018-abcd-model-risk",
    19: "know-0002-019-career-transfer-metaphor",
    20: "know-0002-020-longwave-cycle-unfalsifiable",
    21: "know-0002-021-prophecy-confirmation-bias",
    22: "know-0002-022-trust-goods-versioning",
    23: "know-0002-023-copyright-rights-protection",
    24: "know-0002-024-privacy-pseudonymity",
    25: "know-0002-025-social-death-reputation-risk",
    26: "know-0002-026-language-capital-migration",
    27: "know-0002-027-financial-economic-literacy",
}

# 仅加入报告明确列出的“相关卡片”关系；不自动从共现生成因果。
_REL = [
    (8, 7, "supports", "轻蔑的关系成本支持厌蠢闭环"),
    (13, 12, "supports", "角色模板与社会学习支持家庭权力不决定性别脚本"),
    (15, 14, "related", ""),
    (9, 17, "related", ""),
    (23, 24, "related", ""),
    (25, 23, "related", ""),
    (26, 4, "related", ""),
    (27, 5, "related", ""),
    (6, 5, "related", ""),
    (10, 14, "related", ""),
    (20, 21, "related", ""),
    (22, 23, "related", ""),
    (22, 24, "related", ""),
    (18, 17, "related", ""),
    (19, 18, "related", ""),
    (12, 11, "related", ""),
    (13, 11, "related", ""),
    (16, 15, "related", ""),
    (3, 4, "related", ""),
    (2, 1, "related", ""),
    (7, 9, "related", ""),
    (5, 1, "related", ""),
    (4, 26, "related", ""),
]

EDGES = [(_SLUG[a], _SLUG[b], rel, note) for a, b, rel, note in _REL]
