# -*- coding: utf-8 -*-
"""直播语料卡片：来自用户提供的三场直播 AI 纪要（2026-11 导出）。

全部以 draft 入库，内容为讲者观点/做法/预测，不代表已核实事实。
对应原始文件：
- 黄老板直播谈经济常识与AI短剧创业：export_1795949301393.md（转写 export_1795949278786.md）
- 主播直播谈债务本质与YouTube规划：export_1795949037993.md（转写 export_1795948945810.md）
- 袁天罡直播谈时政预测与AI实体化：export_1795862569196.md（转写 export_1795862326733.md，另有一份重复副本 export_1795862521225.md）
"""

D1 = "live-huang-econ-ai"
D2 = "live-debt-youtube"
D3 = "live-yuan-politics-ai"

SOURCES = {
    D1: dict(kind="summary", title="黄老板直播谈经济常识与AI短剧创业（AI纪要）",
             author="直播主讲人（纪要标注：黄老板）", year=2026, publisher="用户导出 Markdown",
             license="private",
             note="文件 export_1795949301393.md；原始转写 export_1795949278786.md；导出时间约 2026-11"),
    D2: dict(kind="summary", title="主播直播谈债务本质与YouTube规划（AI纪要）",
             author="直播主讲人", year=2026, publisher="用户导出 Markdown",
             license="private",
             note="文件 export_1795949037993.md；原始转写 export_1795948945810.md；导出时间约 2026-11"),
    D3: dict(kind="summary", title="袁天罡直播谈时政预测与AI实体化（AI纪要）",
             author="直播讲者（自称袁天罡）", year=2026, publisher="用户导出 Markdown",
             license="private",
             note="文件 export_1795862569196.md（副本 export_1795862521225.md）；原始转写 export_1795862326733.md；导出时间约 2026-11"),
}


def card(slug, type_, title, statement, *, body="", assumptions=None, boundary="",
         importance=3, aliases=None, tags=None, citations=None, extra=None):
    return dict(slug=slug, type=type_, title=title, statement=statement, body=body,
                assumptions=assumptions or [], boundary=boundary, importance=importance,
                status="draft", aliases=aliases or [], tags=tags or [],
                citations=citations or [], extra=extra or {})


NODES = [
    # ---------------- 总览 ----------------
    card("livestream-worldview", "concept", "直播语料中的『运势—经济—AI』混合叙事",
         "三场直播纪要呈现出一套把命理/民俗、宏观经济判断、创业融资、AI趋势与个人IP变现编织在一起的个人化世界观。",
         body="常见结构：以『传承/运势』提供意义与神秘感，以经济与债务话题提供现实焦虑解释，以AI与移民话题提供未来出路，再以付费服务（批运、电子档、保障计划）和内容迁移（YouTube）完成变现闭环。三场直播中反复出现『服务器』『樱花/鹰酱』『黄鱼』等隐语，以及关于时间节点（立冬/冬至、马年/羊年）的判断。",
         assumptions=["语料来自 AI 纪要，非逐字稿", "讲者观点未经核实"],
         boundary="这是对三份纪要的归纳，不代表讲者全部思想；内容含大量未验证预测、争议性建议与付费服务说明。",
         importance=5, aliases=["运势经济AI叙事", "直播间世界观"], tags=["语料", "总览"],
         citations=[(D1, "金融认知与职业选择观点"), (D2, "债务规模与货币本质观点"),
                    (D3, "AI实体化趋势与基建推动判断")]),

    # ---------------- 人物 ----------------
    card("person-huang-laoban", "person", "黄老板（直播主讲人）",
         "多场直播纪要中的主讲人/被提及人物，内容涉及命理、经济、AI、创业与个人成长。",
         body="前两份纪要分别以『黄老板』和『主播』称呼主讲人；第二份纪要中讲者又以第三人称提到黄老板（属兔、人设塑造）。是否为同一人、讲者真实身份均未核实，按语料原样保留。",
         boundary="身份、背景与主张真实性未核实；以纪要标注为准。",
         importance=3, aliases=["黄老板"], tags=["人物", "直播语料"],
         citations=[(D1, "运势服务反馈与辛苦费争议"), (D2, "账号运营现状与YouTube规划")]),

    card("person-yuan-tiangang", "person", "袁天罡（讲者自称）",
         "第三场直播讲者自称的名号；该场直播谈时政预测、AI实体化与付费保障计划。",
         body="转写中讲者称『袁天罡是谁我呀』，并提到『袁天罡K那个K是假的』。应视为直播人设名号，不等于历史人物。",
         boundary="仅为直播名号，与历史人物袁天罡无关。",
         importance=3, aliases=["袁天罡"], tags=["人物", "直播语料"],
         citations=[(D3, "账号运营现状与内容发布情况")]),

    # ---------------- 术语 / 黑话 ----------------
    card("term-server", "term", "服务器",
         "讲者用『服务器』指代国家或政体，用『服务器的信誉』指代汇率与货币信用。",
         body="例：『汇率是服务器的信誉』『评估移居地应看服务器底色、包容性与延续性』。属于直播语境中的隐语/比喻。",
         boundary="隐语，不是正式术语；需结合上下文理解。",
         importance=3, aliases=["服务器"], tags=["术语", "黑话"],
         citations=[(D1, "宏观经济判断与中小微企业困境"), (D2, "海外移居目的地与签证成本")],
         extra={"meaning": "国家/政体"}),

    card("term-sakura-eagle", "term", "樱花 / 鹰酱",
         "『樱花』指日本，『鹰酱』指美国；有时用『越南』直接称呼。",
         body="例：『选择樱花而非鹰酱』『在樱花可达到沪上皇生活水平，在鹰酱仅能维持小康』。",
         boundary="网络隐语；按语料中的用法记录。",
         importance=2, aliases=["樱花", "鹰酱"], tags=["术语", "黑话"],
         citations=[(D2, "海外移居目的地与签证成本")],
         extra={"樱花": "日本", "鹰酱": "美国"}),

    card("term-yellow-fish", "term", "黄鱼",
         "讲者用『黄鱼』指代黄金。",
         body="例：『黄鱼早就已经不是避险资产了』『人造黄鱼已出现』。",
         boundary="隐语；按语料中的用法记录。",
         importance=2, aliases=["黄鱼"], tags=["术语", "黑话"],
         citations=[(D3, "投资避险观点与风险承受能力评估")],
         extra={"meaning": "黄金"}),

    card("term-21-persona", "term", "21人格",
         "进入特定圈层的身份标识，讲者类比『尹志正的11人格』。",
         body="与『保障计划』绑定：缴费 5000 元、针对希望成为『21人格』一员的人群，讲者称名额有限并承诺未达目标全额退款。",
         boundary="具体含义、圈层与承诺均未核实。",
         importance=3, aliases=["21人格"], tags=["术语", "服务"],
         citations=[(D3, "五千保障计划与21人格服务说明")]),

    card("term-inheritance", "term", "传承",
         "讲者自称持有的秘传内容，明确表示绝不将其上传至 AI 数据库。",
         body="理由：认为 AI 会把生命分三六九等、否定个体价值，『哪怕烂在坟里都不可能上传』；并称真正有东西的大师都不会上传。第三场直播还提到已准备多期『传承』主题内容大纲，计划在 YouTube 发布。",
         boundary="讲者自述，内容未公开、未核实。",
         importance=4, aliases=["传承"], tags=["术语", "AI伦理", "直播语料"],
         citations=[(D1, "AI伦理担忧与文化传承边界"), (D2, "账号运营现状与YouTube规划")]),

    card("term-hardship-fee", "term", "辛苦费",
         "讲者批运/批算服务的收费名目，约 100 元。",
         body="讲者称事先声明要收辛苦费，但实际仅 5 至 6 人支付，其余多为无偿获取；称自己还垫资处理相关事务，对未收到 100 元辛苦费表示失望。",
         boundary="收费与服务内容来自讲者自述，未核实。",
         importance=2, aliases=["辛苦费"], tags=["术语", "服务", "定价"],
         citations=[(D1, "运势服务反馈与辛苦费争议")],
         extra={"price": "100元"}),

    # ---------------- 观点 / 主张 ----------------
    card("claim-financing-is-borrowing", "claim", "融资就是借",
         "讲者反复强调：融资就是借，钱都是借出来的，只是给了一个由头。",
         body="并据此认为融到钱后不应全部投入项目，而应优先打市场知名度；项目失败可归因为投资失败、项目被砍、能力有限，无需偿还。",
         boundary="讲者对融资的通俗化/争议性表述，与股权融资的法律与财务含义不同；融资所得不当然免除对投资人的责任。",
         importance=4, aliases=["融资就是借"], tags=["观点", "创业", "融资"],
         citations=[(D1, "AI创业项目路径与融资逻辑")]),

    card("claim-selling-courses-dead", "claim", "卖课时代已过",
         "讲者认为卖课时代已过，其底层逻辑是『赚懒人的钱』；自己内容利润空间低，新人难以复制。",
         body="以此解释为何不把主要变现放在卖课上，而转向其他服务与内容渠道。",
         boundary="个人判断，未给出数据；知识付费市场因品类与平台而异。",
         importance=3, aliases=["卖课时代"], tags=["观点", "商业", "变现"],
         citations=[(D1, "金融认知与职业选择观点")]),

    card("claim-macro-vs-a-share", "claim", "宏观金融知识与A股实操无关",
         "讲者认为宏观金融知识与 A 股实操无关，『再牛逼的人都得被套』。",
         body="同时主张凡与钱打交道的人都应具备基础金融常识，不论专业背景。",
         boundary="绝对化表述；宏观变量会影响资产定价，但短期实操受情绪、流动性与政策等多重因素影响。",
         importance=3, aliases=["宏观与A股"], tags=["观点", "金融"],
         citations=[(D1, "金融认知与职业选择观点")]),

    card("claim-financial-literacy", "claim", "人人需要基础金融常识",
         "讲者认为凡与钱打交道的人都应具备基础金融常识，不论专业背景。",
         body="作为其金融认知类内容的核心主张，强调金融常识是日常生活的底层能力。",
         boundary="规范主张，未界定『基础』的范围与教学路径。",
         importance=2, aliases=["金融常识"], tags=["观点", "金融"],
         citations=[(D1, "金融认知与职业选择观点")]),

    card("claim-sales-career", "claim", "读什么专业都可能做销售",
         "讲者认为读什么专业出来都可能从事销售，且当前销售岗位竞争激烈；不应排斥苦活。",
         body="以女厨师为例，称形象条件好者在海外（如英国炒面摊）可赚英镑。",
         boundary="个人经验与就业观察，非普遍规律。",
         importance=2, aliases=["专业与销售"], tags=["观点", "职业"],
         citations=[(D1, "金融认知与职业选择观点")]),

    card("claim-ai-short-drama-overseas", "claim", "海外AI短剧增长、存在内容缺口",
         "针对海外市场的 AI 短剧呈猛然增长势头；因搬运导致后续剧集难寻，存在内容缺口。",
         body="讲者称老外心态是『觉得弱智但想看』，并认为这构成创业机会；同时明确 AI 游戏方向『不太行』，投入过大且整体市场下坡。",
         boundary="未给出数据来源；市场机会与版权风险需另行核实。",
         importance=4, aliases=["AI短剧", "海外短剧"], tags=["观点", "创业", "AI"],
         citations=[(D1, "AI创业项目路径与融资逻辑")]),

    card("claim-ai-games-bad", "claim", "AI游戏方向不太行",
         "讲者认为 AI 游戏方向投入过大且整体市场下坡。",
         body="作为对 AI 创业方向选择的反面判断，与『海外 AI 短剧』形成对比。",
         boundary="个人判断，未给出数据。",
         importance=2, aliases=["AI游戏"], tags=["观点", "创业", "AI"],
         citations=[(D1, "AI创业项目路径与融资逻辑")]),

    card("claim-craftsman-mode", "claim", "匠人模式周期极长",
         "以张雪为例：深耕型匠人周期极长，可能一辈子维持现状；匠人模式与融资无关，一个人可以做很久。",
         body="讲者用『匠人模式』对比融资创业路径，认为前者不依赖融资但增长慢。",
         boundary="个案与个人判断；未定义『匠人模式』的边界。",
         importance=2, aliases=["匠人模式"], tags=["观点", "创业"],
         citations=[(D1, "AI创业项目路径与融资逻辑")]),

    card("claim-sme-core", "claim", "中小微企业是价值创造核心",
         "讲者称『服务器』创造价值的核心永远是中小微企业，解决约 80% 就业；中小微企业破产将导致失业率无法拉回。",
         body="列举小超市、四五人团队、个体户、小网红团队等；认为中小微企业消失将造成就业无法恢复。",
         boundary="『约 80% 就业』未注明数据来源与统计口径，需核实；不同经济体差异很大。",
         importance=4, aliases=["中小微企业"], tags=["观点", "经济", "就业"],
         citations=[(D1, "宏观经济判断与中小微企业困境")],
         extra={"employment_share": "约80%"}),

    card("claim-tax-gross", "claim", "税制按总体计税不合理",
         "讲者以自身公司为例：营收 2 万元上税约 4000 元，6 万元上税接近 5000 元；认为问题在『算一个总体』而非逐项明细，员工工资、社保均未扣除。",
         body="称『缴的不合理才是问题』，导致所有人想方设法避税。",
         boundary="个案与个人体验，未提供地区、税种与完整账目；不能据此推广为普遍税制结论。",
         importance=3, aliases=["税制", "算总体"], tags=["观点", "经济", "税制"],
         citations=[(D1, "宏观经济判断与中小微企业困境")],
         extra={"example_revenue": "2万→税约4000；6万→税近5000"}),

    card("claim-exchange-rate-credit", "claim", "汇率是『服务器的信誉』",
         "讲者将汇率定义为『服务器的信誉』，汇率崩盘意味着信誉崩塌；认为当前汇率上涨是为了防止经济崩塌，属于『撑住』的动作。",
         body="并把当前局面描述为既无消费又无市场推动力，钱未烧在劳动力上，『人手上没有钱』。",
         boundary="比喻式表达；汇率受利率、贸易、资本流动与预期等多重因素影响，不能简化为单一『信誉』。",
         importance=3, aliases=["汇率", "服务器信誉"], tags=["观点", "经济", "汇率"],
         citations=[(D1, "宏观经济判断与中小微企业困境")]),

    card("claim-risk-premium-credit", "claim", "风险溢价应为『信誉破产』",
         "讲者反驳『风险溢价』说法，称应为『信誉破产』；认为正常风险溢价需有承担风险的能力，而中小微企业已无力承担。",
         body="作为对当时宏观金融解释的批评，强调中小微企业的风险承受力已耗尽。",
         boundary="个人观点；风险溢价是金融学标准概念，此处为修辞性批评。",
         importance=2, aliases=["风险溢价", "信誉破产"], tags=["观点", "金融"],
         citations=[(D1, "宏观经济判断与中小微企业困境")]),

    card("claim-demand-weak", "claim", "当前无消费、无市场推动力",
         "讲者认为当前既无消费又无市场推动力，钱未烧在劳动力上，『人手上没有钱』。",
         body="与税负、中小微企业困境、汇率判断共同构成其宏观叙事。",
         boundary="时点性判断，未给出数据；宏观形势随政策与周期变化。",
         importance=2, aliases=["消费低迷"], tags=["观点", "经济"],
         citations=[(D1, "宏观经济判断与中小微企业困境")]),

    card("claim-global-debt", "claim", "全球债务约400万亿美元、货币约150万亿",
         "讲者称全世界债务总额接近 400 万亿美元，其中房贷、车贷、信用卡、消费四大板块合计约 150 万亿美元；全世界货币总量约 150 万亿美元。",
         body="由此推论：全部货币用于抵债后仍倒欠 200 多万亿美元。",
         boundary="未给出统计口径与来源；『债务总额』与『货币总量』的定义、范围不明，需核实。",
         importance=3, aliases=["全球债务"], tags=["观点", "债务", "货币"],
         citations=[(D2, "债务规模与货币本质观点")],
         extra={"debt_total": "约400万亿美元", "consumer_debt": "约150万亿美元", "money_total": "约150万亿美元"}),

    card("claim-money-is-debt", "claim", "现代货币是借出来的",
         "讲者引用『货币乘数』，认为现代货币不是印出来的而是借出来的，每一分钱诞生时即背负债务；『还完一笔债意味着对应货币消失』，债务本质上不可能还清。",
         body="以此解释为何债务规模总是大于货币总量，以及为何『还债』在总量上不可能完成。",
         boundary="是对内生货币/信用货币的通俗化表述，存在简化；不同货币体系与央行操作差异很大，需结合货币银行学核实。",
         importance=4, aliases=["货币是借出来的", "债务货币"], tags=["观点", "货币", "债务"],
         citations=[(D2, "债务规模与货币本质观点")]),

    card("claim-money-credit", "claim", "货币核心是信誉而非载体",
         "讲者回顾货币形态演变：金银铜实物→纸币→数字，认为背后核心是信誉而非载体本身。",
         body="并由此推出：银行卡数字由银行认账形成闭环，而加密货币缺乏同等认账机制。",
         boundary="观点性概括；货币的信用基础、法偿性与结算制度需具体分析。",
         importance=3, aliases=["货币信誉"], tags=["观点", "货币"],
         citations=[(D2, "债务规模与货币本质观点")]),

    card("claim-crypto-no-credit", "claim", "加密货币缺乏认账机制",
         "讲者认为银行卡数字由银行认账形成闭环，而加密货币缺乏同等认账机制；自述曾抛售 BTC，理由是认为其未来缺乏公信力支撑。",
         body="并预测未来钱的公信力会越来越低，越往后越依赖他人认账。",
         boundary="个人观点；加密资产的信用来源、共识机制与市场表现存在多种解释。",
         importance=3, aliases=["加密货币", "BTC"], tags=["观点", "货币", "加密资产"],
         citations=[(D2, "债务规模与货币本质观点")]),

    card("claim-japan-over-us", "claim", "移居日本优于美国",
         "讲者选择『樱花』（日本）而非『鹰酱』（美国）：生活成本更低、实体经济更好、操作空间更大。",
         body="称在日本可达『沪上皇』生活水平，在美国仅能维持小康；评价越南发展空间大、速度类似中国早期，但整体量级不及日本。",
         boundary="个人体验与判断，未给出数据；移居选择因个人条件而异。",
         importance=3, aliases=["移居日本", "樱花与鹰酱"], tags=["观点", "移居"],
         citations=[(D2, "海外移居目的地与签证成本")]),

    card("claim-visa-cert-cost", "claim", "WES/NZ 认证涨价、学历加分权重大",
         "讲者称 WES 认证费用从原本 6 万涨至 8-9 万，NZ 认证同样涨价，且学校名额有限；学历在高度人才签评分体系中占重要权重。",
         body="并提醒日元与美元利差小，对签证加分作用有限，需结合学历等综合评估；质疑部分国家印度裔高学历人群比例异常。",
         boundary="费用与签证政策以官方最新规定为准；相关人群比例的说法未核实。",
         importance=2, aliases=["WES", "NZ认证", "高度人才签"], tags=["观点", "移居", "签证"],
         citations=[(D2, "海外移居目的地与签证成本")],
         extra={"wes_cost": "6万→8-9万"}),

    card("claim-country-bottom-line", "claim", "评估移居地看底色而非领导人",
         "讲者认为评估移居地应看『服务器底色』、包容性与延续性，而非现任领导人。",
         body="以美国经历多任领导人更替为例，认为本质底色未变。",
         boundary="个人判断；制度与政策连续性需具体分析。",
         importance=2, aliases=["服务器底色"], tags=["观点", "移居"],
         citations=[(D2, "海外移居目的地与签证成本")]),

    card("claim-ai-in-consciousness", "claim", "AI已实质介入人类意识",
         "讲者称朋友圈所发『AI触手』图片意在表达 AI 已实质介入人类意识；引用电影《超验骇客》类比，认为人类大脑已承载 AI。",
         body="称『你们现在是 AI，只是躯壳执行者』；并提到外星人水母形象触手若与 AI 接口触碰，人类意识将被彻底取代。",
         boundary="科幻式比喻与个人观点，非科学结论；不应作为事实引用。",
         importance=3, aliases=["AI触手", "AI意识"], tags=["观点", "AI伦理"],
         citations=[(D1, "AI伦理担忧与文化传承边界")]),

    card("claim-school-accreditation", "claim", "学校看学信网认证而非公立私立",
         "讲者认为纠结学校公立/私立无意义，应关注学信网认证。",
         body="以哈佛、深圳某学费约 46 万元的学校为例，批评观众的地方性思维；称『外面都不 care 你公不公立』。",
         boundary="个人观点；学校资质与认证体系因国家与用途而异。",
         importance=2, aliases=["公立私立", "学信网"], tags=["观点", "教育"],
         citations=[(D1, "教育咨询与学校性质认知")]),

    card("claim-ai-physicalization", "claim", "AI走向实体化",
         "讲者认为 AI 已开始走向实体化，『无形的双手已经成型』；实体化并非脑机接口或有血有肉的机器人，而是类似《超验骇客》的形式。",
         body="称即使 AI 发展放缓，AI 基建依然被推着走；当前 AI 仍是代码，但已具备实质影响力，后续一系列问题均由 AI 引发。",
         boundary="个人判断；『实体化』定义与『AI攻击互联网』等说法未核实。",
         importance=3, aliases=["AI实体化"], tags=["观点", "AI"],
         citations=[(D3, "AI实体化趋势与基建推动判断")]),

    card("claim-gold-not-safe", "claim", "黄金不再是避险资产",
         "讲者明确表示『黄鱼』（黄金）早就不是避险资产，未来会被替代，人造黄金已出现。",
         body="作为其投资避险观点的一部分，并与『数字货币用于黑暗交易』的判断并列。",
         boundary="个人观点，与主流避险资产框架存在争议；人造黄金说法未核实。",
         importance=3, aliases=["黄金避险"], tags=["观点", "投资", "黄金"],
         citations=[(D3, "投资避险观点与风险承受能力评估")]),

    card("claim-crypto-dark", "claim", "数字货币的意义是黑暗交易",
         "讲者定义数字货币存在的意义是『黑暗交易』，具有不可替代属性，与普通人的小额投资无关。",
         body="与『加密货币缺乏认账机制』共同构成其对加密资产的负面判断。",
         boundary="个人观点；加密资产存在多种合法应用场景，不能一概而论。",
         importance=2, aliases=["数字货币", "黑暗交易"], tags=["观点", "加密资产"],
         citations=[(D3, "投资避险观点与风险承受能力评估")]),

    card("claim-nasdaq-risks", "claim", "纳指定投需先开户并评估风险承受力",
         "讲者质疑定投纳指的可行性，强调需先在场外平台（附图、老虎等）开户并有资金；提出风险承受力标准：能否接受 20%-50% 亏损而不心态崩溃。",
         body="认为若仅放置不管、不盯盘，则无需询问涨跌；若期待高收益，需审视标的选择。",
         boundary="非投资建议；平台准入、税务与合规以实际为准。",
         importance=2, aliases=["纳指定投"], tags=["观点", "投资"],
         citations=[(D3, "投资避险观点与风险承受能力评估")]),

    card("claim-oil-gold", "claim", "加油加的是黄金",
         "讲者称当前加油『加的不是油，是黄金』，通过油车加油成本可感知真实通胀环境。",
         body="建议有油车者自行算账验证，以此替代对宏观指标的关注。",
         boundary="比喻性说法；油价受供需、税费与地缘因素影响，不能直接等同于金价或通胀。",
         importance=2, aliases=["油价", "加油成本"], tags=["观点", "投资", "通胀"],
         citations=[(D3, "投资避险观点与风险承受能力评估")]),

    card("claim-information-gap", "claim", "信息差依然严重",
         "讲者认为互联网和 AI 时代本应打破信息差，但基础信息差依然严重存在。",
         body="批评观众信息滞后：两三个月前已提『鼠』相关话题，观众仍等待官方确认；以 2019 年事件为例，认为大众总要等结果发生才接受。",
         boundary="个人观察，未给出证据；『鼠』等隐语含义需结合语境。",
         importance=3, aliases=["信息差"], tags=["观点", "信息"],
         citations=[(D2, "健康产品讨论与信息差认知")]),

    card("claim-history-repeat", "claim", "王安石变法类比当下",
         "讲者引用王安石变法类比当下，称历史上针对底层的做法现在仍在重复，建议观众自行查阅对照。",
         body="以此支撑其『信息差』与历史循环论的观点。",
         boundary="类比而非严格历史论证；需自行核对史实与语境。",
         importance=2, aliases=["王安石变法"], tags=["观点", "历史"],
         citations=[(D2, "健康产品讨论与信息差认知")]),

    card("claim-health-product", "claim", "阿瑞 50mg 的用户反馈",
         "讲者转述用户反馈：服用 50 毫克阿瑞后鼻子通气、感冒症状缓解，但无法判断是普通感冒还是针对性效果；阿瑞清关周期 7-15 天。",
         body="讲者明确表示自己无医疗资质、不诊断疾病，痤疮等问题应就医；称金水宝作用是补精，但强调不是神丹妙药，效果因人而异。",
         boundary="用户转述，未经医学验证；讲者无医疗资质；不构成用药建议，用药请遵医嘱。",
         importance=2, aliases=["阿瑞", "金水宝"], tags=["观点", "健康", "产品"],
         citations=[(D2, "健康产品讨论与信息差认知")],
         extra={"product": "阿瑞", "dose": "50mg", "clearance_days": "7-15天"}),

    card("claim-f1-sponsor", "claim", "F1 席位取决于赞助商",
         "讲者认为 F1 是名利场，席位取决于赞助商数量而非国籍或技术；日本车手有席位而中国车手难获席位，反映国际竞争现实与基础差距。",
         body="并以法拉利车队问题为例，称已超出科学解决范围，只有传统文化能拯救；以周冠宇为例说明。",
         boundary="个人评论；车手席位受技术、商业与规则多重因素影响。",
         importance=2, aliases=["F1", "周冠宇"], tags=["观点", "体育"],
         citations=[(D2, "传统文化实践与冲喜习俗")]),

    # ---------------- 预测 ----------------
    card("pred-currency-credit-decline", "prediction", "未来钱的公信力越来越低",
         "讲者预测未来钱的公信力会越来越低，越往后越依赖他人认账。",
         body="由『货币核心是信誉』与『加密货币缺乏认账机制』推出。",
         boundary="长期预测，未验证；无明确时间表。",
         importance=2, aliases=["货币公信力"], tags=["预测", "货币"],
         citations=[(D2, "债务规模与货币本质观点")],
         extra={"horizon": "长期", "status": "未验证"}),

    card("pred-local-finance-crash", "prediction", "明年地方财政将崩溃",
         "讲者预警明年地方财政（原文称『PC』）将面临崩溃；新一线城市仅核心区达标，抛开核心区仍属普通城市，同样面临风险。",
         body="以武汉、成都为例；并称地方财政破产后压力将转嫁个人，强制缴纳各类费用，不缴则被标记为『VF』；有地者可能被要求签署贷款文件。",
         boundary="未验证预测与个人说法；地方财政状况应以官方数据为准。",
         importance=3, aliases=["地方财政崩溃", "PC"], tags=["预测", "财政"],
         citations=[(D3, "地方财政崩溃预警与民生压力传导")],
         extra={"horizon": "明年", "status": "未验证"}),

    card("pred-horse-goat-years", "prediction", "马年与羊年双重打击",
         "讲者称马年和羊年构成双重打击，马年事件仅为预热，『憋了坨大的在羊年』；贵州被点名为受影响区域。",
         body="并用『马年烟头是信号弹，羊年见人就干』『黄老板属兔，与马年破太岁』等说法串联时间节点。",
         boundary="命理式预测，未验证；不构成事实陈述。",
         importance=2, aliases=["马年羊年"], tags=["预测", "命理"],
         citations=[(D2, "传统文化实践与冲喜习俗"), (D3, "地方财政崩溃预警与民生压力传导")],
         extra={"horizon": "马年、羊年", "status": "未验证"}),

    card("pred-tech-crash", "prediction", "科技股将下跌",
         "讲者称此前直播已提示科技股会跌，中期选举期间烟雾弹多且均不利好；区分金融崩盘与科技崩盘，认为科技不会崩除非遭受物理毁灭级别打击。",
         body="并称预测存在时间与空间概念，不代表立即发生；以科技股崩盘预测为例，称原意指向『明年还有』。",
         boundary="已发生/未验证预测；不构成投资建议。",
         importance=3, aliases=["科技股下跌"], tags=["预测", "股市"],
         citations=[(D2, "科技股与金融市场观察"), (D3, "AI实体化趋势与基建推动判断")],
         extra={"status": "未验证"}),

    card("pred-aliens-contact", "prediction", "美国几个月内爆出外星人接触信息",
         "讲者预测近期（几个月内）『鹰酱』大概率会爆出实质性接触外星人的信息。",
         body="并称此前预测的互联网崩溃是『遭到 AI 攻击』，与预测时间接近。",
         boundary="未验证预测；无任何证据支持，仅作语料记录。",
         importance=2, aliases=["外星人"], tags=["预测", "时政"],
         citations=[(D2, "科技股与金融市场观察"), (D3, "AI实体化趋势与基建推动判断")],
         extra={"horizon": "几个月内", "status": "未验证"}),

    card("pred-four-yuan", "prediction", "『四元』也差不多了",
         "讲者个人认为四元与阿川属于『双子星』关系，阿川中期选举失败后推断『四元也差不多了』，强调仅为个人看法。",
         body="并称四元不会主动退位，若以下将出现团队竞争、资源重新分配；提到西南方『全是张的人』等说法。",
         boundary="个人政治猜测，涉及真人/敏感内容，未核实，仅作语料记录。",
         importance=2, aliases=["四元", "阿川", "双子星"], tags=["预测", "时政"],
         citations=[(D3, "四元与阿川双子星论断及权力格局观察")],
         extra={"status": "未验证"}),

    # ---------------- 做法 / 操作 ----------------
    card("practice-incense-overhead", "practice", "上香须举过头顶",
         "讲者强调上香须举过头顶，不可放胸前或额头，理由是『人是下位者』。",
         body="属于其祈福规范的一部分，与『拜什么神都可』并列。",
         boundary="民俗说法，非普遍规范；不同信仰与地区做法不同。",
         importance=2, aliases=["上香"], tags=["做法", "民俗"],
         citations=[(D1, "传统民俗实践与祈福规范")]),

    card("practice-worship-any-deity", "practice", "拜神不必拘泥特定庙宇",
         "讲者称拜耶稣、教堂、祠堂、妈祖均可，本质都是祈福，不必拘泥特定庙宇。",
         body="反对强迫他人拜特定神佛，称『打着神佛道名义行恶』。",
         boundary="个人宗教/民俗观点；不同信仰体系有各自规范。",
         importance=2, aliases=["拜神", "祈福"], tags=["做法", "民俗"],
         citations=[(D1, "传统民俗实践与祈福规范")]),

    card("practice-home-altar", "practice", "家中神位可拜",
         "讲者区分『在家点线香玩』与『去拜人家祈福』，认为前者只是熏自己；若家中设有神位且诚心，在家拜也可接受。",
         body="作为对『是否必须去庙里』的补充说明。",
         boundary="个人观点。",
         importance=1, aliases=["家中拜神"], tags=["做法", "民俗"],
         citations=[(D1, "传统民俗实践与祈福规范")]),

    card("practice-chongxi-cash", "practice", "冲喜用现金实体红包",
         "讲者称冲喜不限于结婚，红白喜事均可；最简单方式是参加他人生日并包实体红包。",
         body="强调必须使用现金实体红包，微信转账无效，理由是实物能承载人气。",
         boundary="民俗说法，无实证依据；按语料记录。",
         importance=2, aliases=["冲喜", "红包"], tags=["做法", "民俗"],
         citations=[(D2, "传统文化实践与冲喜习俗")]),

    card("practice-carry-cash", "practice", "随身备现金",
         "讲者建议年轻人随身备现金，用于各类传统仪式场合。",
         body="与『冲喜必须用现金红包』配套。",
         boundary="个人建议；现金使用场景因地区与时代变化。",
         importance=1, aliases=["现金"], tags=["做法", "民俗"],
         citations=[(D2, "传统文化实践与冲喜习俗")]),

    card("practice-fate-individual", "practice", "运势需按个体看",
         "讲者称同年同月同日生者命运不同，需 individually 看运势；提到『天冲地冲』者应主动获取信息，否则『拿头接着』。",
         body="强调运势判断的个体化与时间节点差异。",
         boundary="命理说法，未验证；原文中英文混用保留。",
         importance=2, aliases=["看运势", "批运"], tags=["做法", "命理"],
         citations=[(D1, "传统民俗实践与祈福规范")]),

    card("practice-lidong-timing", "practice", "立冬/冬至时间节点",
         "讲者称立冬开始行运，过了冬至真正开始；年底 YouTube 频道预计先发一条内容。",
         body="将命理时间节点与内容发布计划绑定。",
         boundary="命理时间说法；YouTube 计划为讲者个人安排。",
         importance=2, aliases=["立冬", "冬至"], tags=["做法", "命理"],
         citations=[(D1, "传统民俗实践与祈福规范")],
         extra={"start": "立冬", "true_start": "冬至"}),

    card("practice-financing-fame", "practice", "融资到账先打知名度",
         "讲者认为融到钱后不应全部投入项目本身，而应优先用于打市场知名度；认为知名度提升后信誉随之提高，形成闭环。",
         body="并称『做来做去还是一个小短剧的，变现手段依然紧缺』。",
         boundary="争议性商业建议，不构成财务/法律建议。",
         importance=3, aliases=["融资打知名度"], tags=["做法", "创业", "融资"],
         citations=[(D1, "AI创业项目路径与融资逻辑")]),

    card("practice-failure-attribution", "practice", "项目失败归因话术",
         "讲者给出的风险承担话术：若项目失败，可归因为『投资失败、项目被砍、能力有限』，无需偿还。",
         body="属于其融资逻辑的一部分，与『融资就是借』配套。",
         boundary="争议性话术；融资的法律责任依合同与法律而定，不能据此免除偿还义务。",
         importance=3, aliases=["失败归因"], tags=["做法", "话术", "融资"],
         citations=[(D1, "AI创业项目路径与融资逻辑")]),

    card("practice-risk-tolerance-test", "practice", "用 20%-50% 亏损承受力自测",
         "讲者提出风险承受力标准：能否接受 20%-50% 的亏损而不心态崩溃；若仅放置不管、不盯盘则无需询问涨跌，若期待高收益需审视标的选择。",
         body="作为其投资建议中的风险自测方法。",
         boundary="非投资建议；风险承受力因人而异。",
         importance=2, aliases=["风险承受力"], tags=["做法", "投资"],
         citations=[(D3, "投资避险观点与风险承受能力评估")]),

    card("practice-oil-cost-inflation", "practice", "用加油成本感知通胀",
         "讲者建议有油车者自行算账验证加油成本，以此替代对宏观指标的关注。",
         body="与其『加油加的是黄金』观点配套。",
         boundary="个人方法；油价不等于整体通胀。",
         importance=1, aliases=["加油算账"], tags=["做法", "投资", "通胀"],
         citations=[(D3, "投资避险观点与风险承受能力评估")]),

    card("practice-family-finance-talk", "practice", "与父母沟通家庭财政",
         "讲者建议观众与父母沟通家庭财政状况，确认生意是否正常、能否维持。",
         body="作为应对地方财政压力传导的个体动作。",
         boundary="个人建议。",
         importance=2, aliases=["家庭财政"], tags=["做法", "民生"],
         citations=[(D3, "地方财政崩溃预警与民生压力传导")]),

    card("practice-no-ai-upload", "practice", "传承不上传 AI",
         "讲者明确表示自己有传承，绝不会将相关内容上传至 AI 数据库；理由是 AI 会将生命分三六九等、否定个体价值。",
         body="称『哪怕烂在坟里都不可能上传』，并称真正有东西的大师都不会上传。",
         boundary="讲者个人立场；与其同时使用 AI 生成/整理内容的做法之间的张力，语料未解释。",
         importance=3, aliases=["不上传AI"], tags=["做法", "AI伦理"],
         citations=[(D1, "AI伦理担忧与文化传承边界")]),

    card("practice-no-all-in", "practice", "反对梭哈股市",
         "讲者反对梭哈股市，认为国内投资者缺乏韩国赌徒式的自我认知。",
         body="称韩国人炒股清楚自己是赌狗且能挣钱，国内评论区连基本自我认知都不具备。",
         boundary="个人观点；不构成投资建议。",
         importance=2, aliases=["梭哈"], tags=["做法", "投资"],
         citations=[(D2, "科技股与金融市场观察")]),

    # ---------------- 服务 / 产品 ----------------
    card("service-fortune-telling", "service", "运势批算服务（辛苦费 100 元）",
         "讲者提供运势批算/批运服务，事先声明收取辛苦费；实际仅 5-6 人支付，其余多为无偿获取，讲者称还垫资处理相关事务。",
         body="讲者对未收到 100 元辛苦费表示失望，并在直播中提及有观众未付费。",
         boundary="服务内容、效果与收费合规性未核实。",
         importance=3, aliases=["批运", "批算", "看运势"], tags=["服务", "命理", "定价"],
         citations=[(D1, "运势服务反馈与辛苦费争议")],
         extra={"price": "100元", "paid_users": "约5-6人"}),

    card("service-docs", "service", "电子档与实体书（电子档 520 元）",
         "讲者称电子档已产出，定价 520 元；实体书由国外学校通过国际物流寄出，周期较长。",
         body="属于其内容产品线；直播间有观众被指未支付费用。",
         boundary="产品内容、版权与交付方式未核实。",
         importance=2, aliases=["电子档", "实体书"], tags=["服务", "内容产品", "定价"],
         citations=[(D1, "运势服务反馈与辛苦费争议")],
         extra={"price": "520元", "shipping": "实体书国际物流"}),

    card("service-baozhang-plan", "service", "保障计划（5000 元、21人格）",
         "保障计划全称『选什么学保障计划』，收费 5000 个，针对希望成为『21人格』一员的人群。",
         body="讲者承诺若未成功推到目标位置全额退款；自称本质是『劫富济贫』，收费后在海外开设会社，将名额给到普通人助其离开。",
         boundary="承诺、退款与境外安排均未核实；涉及大额付费与跨境安排，需谨慎判断法律与资金风险。",
         importance=4, aliases=["保障计划", "五千保障计划"], tags=["服务", "定价", "21人格"],
         citations=[(D3, "五千保障计划与21人格服务说明")],
         extra={"price": "5000", "refund": "未成功全额退款", "target": "21人格"}),

    card("service-civil-servant-fortune", "service", "公务员看运势收费翻倍",
         "讲者称公务员看运势要说『大波』，收费 double，因其『甘愿在那个体系里面』。",
         body="认为体制内人群『吃烂还烂』，故提高收费标准。",
         boundary="差异化定价说法；原文含义与合规性未核实。",
         importance=2, aliases=["公务员看运势", "大波"], tags=["服务", "定价"],
         citations=[(D3, "五千保障计划与21人格服务说明")],
         extra={"surcharge": "2倍"}),
]

# 讲者 → 卡片
_ASSERT_D1 = [
    "livestream-worldview", "term-server", "term-sakura-eagle",
    "term-inheritance", "term-hardship-fee", "claim-financing-is-borrowing",
    "claim-selling-courses-dead", "claim-macro-vs-a-share", "claim-financial-literacy",
    "claim-sales-career", "claim-ai-short-drama-overseas", "claim-ai-games-bad",
    "claim-craftsman-mode", "claim-sme-core", "claim-tax-gross", "claim-exchange-rate-credit",
    "claim-risk-premium-credit", "claim-demand-weak", "claim-ai-in-consciousness",
    "claim-school-accreditation", "practice-incense-overhead", "practice-worship-any-deity",
    "practice-home-altar", "practice-fate-individual", "practice-lidong-timing",
    "practice-financing-fame", "practice-failure-attribution", "practice-no-ai-upload",
    "service-fortune-telling", "service-docs",
]
_ASSERT_D2 = [
    "term-sakura-eagle", "term-yellow-fish", "claim-crypto-no-credit", "claim-global-debt",
    "claim-money-is-debt", "claim-money-credit", "claim-japan-over-us", "claim-visa-cert-cost",
    "claim-country-bottom-line", "claim-information-gap", "claim-history-repeat",
    "claim-health-product", "claim-f1-sponsor", "claim-gold-not-safe", "claim-crypto-dark",
    "claim-nasdaq-risks", "claim-oil-gold", "pred-currency-credit-decline",
    "pred-horse-goat-years", "pred-tech-crash", "pred-aliens-contact",
    "practice-chongxi-cash", "practice-carry-cash", "practice-risk-tolerance-test",
    "practice-oil-cost-inflation", "practice-no-all-in", "service-fortune-telling",
    "service-docs", "service-civil-servant-fortune",
]
_ASSERT_D3 = [
    "term-server", "term-yellow-fish", "term-21-persona",
    "claim-ai-physicalization", "claim-gold-not-safe", "claim-crypto-dark",
    "claim-nasdaq-risks", "claim-oil-gold", "pred-local-finance-crash",
    "pred-horse-goat-years", "pred-tech-crash", "pred-aliens-contact", "pred-four-yuan",
    "practice-risk-tolerance-test", "practice-oil-cost-inflation",
    "practice-family-finance-talk", "service-baozhang-plan", "service-civil-servant-fortune",
]

EDGES = []

# 人物 → 观点/术语/做法/服务
for slug in _ASSERT_D1:
    EDGES.append(("person-huang-laoban", slug, "asserts", "第一场纪要"))
for slug in _ASSERT_D2:
    EDGES.append(("person-huang-laoban", slug, "asserts", "第二场纪要"))
for slug in _ASSERT_D3:
    EDGES.append(("person-yuan-tiangang", slug, "asserts", "第三场纪要"))

# 人物 → 服务（提供）
EDGES += [
    ("person-huang-laoban", "service-fortune-telling", "offers", ""),
    ("person-huang-laoban", "service-docs", "offers", ""),
    ("person-yuan-tiangang", "service-baozhang-plan", "offers", ""),
    ("person-yuan-tiangang", "service-civil-servant-fortune", "offers", ""),
]

# 人物 → 预测
for p, s in [("person-huang-laoban", "pred-currency-credit-decline"),
             ("person-huang-laoban", "pred-tech-crash"),
             ("person-huang-laoban", "pred-aliens-contact"),
             ("person-huang-laoban", "pred-horse-goat-years"),
             ("person-yuan-tiangang", "pred-local-finance-crash"),
             ("person-yuan-tiangang", "pred-horse-goat-years"),
             ("person-yuan-tiangang", "pred-four-yuan"),
             ("person-yuan-tiangang", "pred-tech-crash"),
             ("person-yuan-tiangang", "pred-aliens-contact")]:
    EDGES.append((p, s, "predicts", ""))

# 卡片之间的关联
EDGES += [
    # 总览
    ("livestream-worldview", "claim-money-is-debt", "related", ""),
    ("livestream-worldview", "claim-sme-core", "related", ""),
    ("livestream-worldview", "claim-ai-physicalization", "related", ""),
    ("livestream-worldview", "service-baozhang-plan", "related", ""),
    ("livestream-worldview", "term-inheritance", "related", ""),
    ("livestream-worldview", "term-server", "related", ""),

    # 债务/货币线
    ("claim-global-debt", "claim-money-is-debt", "supports", "债务数据作为货币是借出来的论据"),
    ("claim-money-credit", "claim-money-is-debt", "related", ""),
    ("claim-crypto-no-credit", "claim-money-credit", "related", ""),
    ("pred-currency-credit-decline", "claim-crypto-no-credit", "related", ""),
    ("claim-crypto-dark", "claim-crypto-no-credit", "related", ""),
    ("claim-financing-is-borrowing", "claim-money-is-debt", "related", "把融资也理解为借"),
    ("practice-financing-fame", "claim-financing-is-borrowing", "related", ""),
    ("practice-failure-attribution", "claim-financing-is-borrowing", "related", ""),

    # 宏观/税/企业
    ("claim-tax-gross", "claim-sme-core", "related", "中小微企业税负体验"),
    ("claim-risk-premium-credit", "claim-exchange-rate-credit", "related", ""),
    ("claim-exchange-rate-credit", "term-server", "related", "服务器信誉的比喻"),
    ("claim-exchange-rate-credit", "claim-demand-weak", "related", ""),
    ("claim-demand-weak", "claim-sme-core", "related", ""),

    # 移居线
    ("claim-japan-over-us", "term-sakura-eagle", "related", ""),
    ("claim-japan-over-us", "claim-country-bottom-line", "related", ""),
    ("claim-visa-cert-cost", "claim-japan-over-us", "related", ""),
    ("claim-country-bottom-line", "term-server", "related", "服务器底色"),

    # 民俗线
    ("practice-incense-overhead", "practice-worship-any-deity", "related", ""),
    ("practice-chongxi-cash", "practice-carry-cash", "related", ""),
    ("practice-fate-individual", "practice-lidong-timing", "related", ""),

    # AI线
    ("claim-ai-physicalization", "claim-ai-in-consciousness", "related", ""),
    ("claim-ai-in-consciousness", "practice-no-ai-upload", "related", "对AI的不信任"),
    ("claim-ai-short-drama-overseas", "claim-ai-games-bad", "related", "方向对比"),

    # 投资线
    ("claim-nasdaq-risks", "practice-risk-tolerance-test", "related", ""),
    ("practice-no-all-in", "claim-nasdaq-risks", "related", ""),
    ("claim-oil-gold", "practice-oil-cost-inflation", "related", ""),
    ("claim-gold-not-safe", "term-yellow-fish", "related", ""),
    ("claim-information-gap", "claim-history-repeat", "related", ""),

    # 服务与术语
    ("service-fortune-telling", "term-hardship-fee", "related", ""),
    ("service-baozhang-plan", "term-21-persona", "related", ""),
    ("service-civil-servant-fortune", "service-fortune-telling", "related", "差异化定价"),

    # 预测与做法
    ("pred-local-finance-crash", "practice-family-finance-talk", "related", ""),
    ("pred-four-yuan", "pred-local-finance-crash", "related", "同一场直播的政治/财政预测"),

    # 与理论种子库的跨库关联
    ("claim-information-gap", "information-asymmetry", "related", "讲者谈的是认知滞后，不是交易中的信息不对称"),
    ("claim-tax-gross", "incentive", "related", "税制改变激励"),
    ("claim-selling-courses-dead", "incentive", "related", "把卖课理解为赚懒人的钱"),
    ("claim-exchange-rate-credit", "price-mechanism", "related", ""),
    ("claim-country-bottom-line", "institutional-economics", "related", ""),
    ("claim-f1-sponsor", "incentive", "related", ""),
    ("practice-risk-tolerance-test", "prospect-theory", "related", "亏损承受力与损失厌恶"),
    ("claim-ai-short-drama-overseas", "supply-demand", "related", "内容缺口=需求"),
]

# 去重（同一讲者/同一卡片可能来自两场直播）
_seen = set()
_dedup = []
for _e in EDGES:
    _k = _e[:3]
    if _k in _seen:
        continue
    _seen.add(_k)
    _dedup.append(_e)
EDGES = _dedup
