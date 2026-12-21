# -*- coding: utf-8 -*-
"""直播语料卡片：来自用户提供的四场直播 AI 纪要与思维导图（2026-11 / 2026-12-10）。

主播为袁天罡K（用户补充说明）；『黄老板』指黄仁勋，不是主播。
全部以 draft 入库，内容为讲者观点/做法/预测，不代表已核实事实。
对应原始文件：
- 直播谈经济常识与AI短剧创业（原纪要标题误标为黄老板）：export_1795949301393.md（转写 export_1795949278786.md）
- 主播直播谈债务本质与YouTube规划：export_1795949037993.md（转写 export_1795948945810.md）
- 袁天罡直播谈时政预测与AI实体化：export_1795862569196.md（转写 export_1795862326733.md，另有一份重复副本 export_1795862521225.md）
- 2026-12-10 直播答疑：export_1797859180649.md（转写 export_1797859148250.md，另有同批次思维导图图片）
"""

D1 = "live-huang-econ-ai"
D2 = "live-debt-youtube"
D3 = "live-yuan-politics-ai"
D4 = "live-1210-qa"
DM = "live-1210-mindmap"
U1 = "user-clarify-20261221"

SOURCES = {
    D1: dict(kind="summary", title="袁天罡K直播谈经济常识与AI短剧创业（AI纪要）",
             author="直播主播（袁天罡K）", year=2026, publisher="用户导出 Markdown",
             license="private",
             note="原纪要标题误标为『黄老板直播…』；用户澄清黄老板是黄仁勋、不是主播，主播为袁天罡K。文件 export_1795949301393.md；原始转写 export_1795949278786.md；导出时间约 2026-11"),
    D2: dict(kind="summary", title="袁天罡K直播谈债务本质与YouTube规划（AI纪要）",
             author="直播主播（袁天罡K）", year=2026, publisher="用户导出 Markdown",
             license="private",
             note="原纪要未署主播名；用户澄清主播为袁天罡K。文件 export_1795949037993.md；原始转写 export_1795948945810.md；导出时间约 2026-11"),
    D3: dict(kind="summary", title="袁天罡K直播谈时政预测与AI实体化（AI纪要）",
             author="直播主播（袁天罡K）", year=2026, publisher="用户导出 Markdown",
             license="private",
             note="转写中讲者自称『袁天罡』；用户澄清主播为袁天罡K。文件 export_1795862569196.md（副本 export_1795862521225.md）；原始转写 export_1795862326733.md；导出时间约 2026-11"),
    D4: dict(kind="summary", title="袁天罡K直播答疑：赴日发展、AI预测与运势服务（AI纪要）",
             author="直播主播（袁天罡K）", year=2026, publisher="用户导出 Markdown",
             license="private",
             note="2026-12-10 直播；文件 export_1797859180649.md；原始转写 export_1797859148250.md"),
    DM: dict(kind="summary", title="2026-12-10 直播核心观点与答疑总结（思维导图）",
             author="用户提供", year=2026, publisher="用户上传图片",
             license="private",
             note="思维导图四个分支：海外发展与身份规划 / 搞钱思维与商业实战 / 传统文化与命理认知 / 社会观察与思维批判"),
    U1: dict(kind="other", title="用户补充说明：人物身份纠正",
             author="用户", year=2026, publisher="对话补充", license="private",
             note="黄老板是黄仁勋，不是主播；主播为袁天罡K"),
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
         "四场直播纪要呈现出一套把命理/民俗、宏观经济判断、创业融资、AI趋势与个人IP变现编织在一起的个人化世界观。",
         body="常见结构：以『传承/运势』提供意义与神秘感，以经济与债务话题提供现实焦虑解释，以AI与移民话题提供未来出路，再以付费服务（批运、电子档、保障计划）和内容迁移（YouTube）完成变现闭环。四场直播中反复出现『服务器』『樱花/鹰酱』『黄鱼』等隐语，以及关于时间节点（立冬/冬至、马年/羊年）的判断；2026-12-10 的答疑进一步纳入海外身份规划、AI内容变现、流年家宅与AI预测。",
         assumptions=["语料来自 AI 纪要，非逐字稿", "讲者观点未经核实"],
         boundary="这是对四份纪要的归纳，不代表讲者全部思想；内容含大量未验证预测、争议性建议与付费服务说明。",
         importance=5, aliases=["运势经济AI叙事", "直播间世界观"], tags=["语料", "总览"],
         citations=[(D1, "金融认知与职业选择观点"), (D2, "债务规模与货币本质观点"),
                    (D3, "AI实体化趋势与基建推动判断"), (D4, "AI内容变现与商业逻辑")]),

    # ---------------- 人物 ----------------
    card("person-yuan-tiangang", "person", "袁天罡K（直播主播）",
         "四场直播的主播；用户澄清主播为袁天罡K，而非黄老板。",
         body="用户补充说明：主播为袁天罡K。此前三份纪要中的『主讲人/黄老板』标注有误；转写中讲者曾自称『袁天罡』，与用户所称『袁天罡K』视为同一主播名号。2026-12-10 的直播答疑在运势、AI预测、会社/身份安排等话题上与该人设一致。",
         boundary="主播身份以用户补充说明为准；与历史人物袁天罡无关。",
         importance=4, aliases=["袁天罡K", "袁天罡", "主播"], tags=["人物", "直播语料"],
         citations=[(U1, "用户补充说明"), (D3, "账号运营现状与内容发布情况"), (D4, "赴日就业窗口与身份获取条件")]),

    card("person-huang-renxun", "person", "黄仁勋（黄老板）",
         "英伟达（NVIDIA）创始人兼 CEO；直播语料中的『黄老板』指他，不是直播主播。",
         body="用户补充说明：黄老板是黄仁勋，不是主播。此前 AI 纪要标题把主讲人标注为『黄老板』，导致误读；本库已将四场直播内容全部归属主播袁天罡K。",
         boundary="本库未收录关于黄仁勋本人的具体观点；此卡仅用于身份澄清。",
         importance=2, aliases=["黄老板", "黄仁勋", "Jensen Huang"], tags=["人物", "身份澄清"],
         citations=[(U1, "用户补充说明")]),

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
         body="并用『马年烟头是信号弹，羊年见人就干』『黄老板（黄仁勋）属兔，与马年破太岁』等说法串联时间节点。",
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

    # ---------------- 2026-12-10 直播答疑 ----------------
    card("claim-reading-cognition", "claim", "读书与认知：经济学必读、法律建基础",
         "讲者认为经济学是必读基础学科，法律只需建立基础认知；他人自传无法解决自身问题，信息获取重于形式化阅读。",
         body="把阅读视为获取信息与建立判断力的手段，而不是追求形式化的『读完』。",
         boundary="个人阅读建议，未给出书目与方法细节。",
         importance=3, aliases=["读书与认知"], tags=["观点", "认知", "读书"],
         citations=[(DM, "传统文化与命理认知 / 读书与认知提升")]),

    card("claim-group-psychology", "claim", "组团游行与群体心理",
         "讲者认为组团游行、集体表态的本质源于恐惧；亚裔在海外常被视为整体，过度敏感是弱者心态的表现。",
         body="把群体行为解释为不安全感驱动，并提醒不要被集体情绪裹挟。",
         boundary="个人评论，未给证据；涉及群体心理的判断需谨慎。",
         importance=2, aliases=["群体心理"], tags=["观点", "社会观察"],
         citations=[(DM, "社会观察与思维批判 / 群体心理与舆论")]),

    card("claim-obedience-test", "claim", "警惕被服从性测试带节奏",
         "讲者提醒警惕被『服从性测试』带着走，不要因他人的期待或话术而违背自己的判断。",
         body="结合直播中对『叫内地人』等称呼的争论，讲者认为许多要求表态的行为本质是服从性测试。",
         boundary="个人观点；『服从性测试』为借用的心理学说法。",
         importance=2, aliases=["服从性测试"], tags=["观点", "社会观察", "思维"],
         citations=[(DM, "社会观察与思维批判 / 群体心理与舆论")]),

    card("claim-independent-thinking", "claim", "独立思考：不盲从大V，关注新闻少看娱乐",
         "讲者主张分辨信息真伪、不盲从大V；关注新闻热点、少看娱乐内容。",
         body="强调独立判断与信息质量，而不是追随意见领袖或沉溺娱乐信息。",
         boundary="个人主张，未给出具体信息源清单。",
         importance=2, aliases=["独立思考"], tags=["观点", "认知", "信息"],
         citations=[(DM, "社会观察与思维批判 / 独立思考能力")]),

    card("claim-anti-moral-kidnapping", "claim", "拒绝道德绑架式爱国",
         "讲者拒绝道德绑架式爱国，认为以爱国名义要求他人表态或攻击他人是一种绑架。",
         body="直播中以『催婚催生』作类比，批评把个人选择上升为道德义务的做法。",
         boundary="政治敏感的个人观点，未核实；仅作语料记录。",
         importance=3, aliases=["道德绑架式爱国"], tags=["观点", "社会观察", "时政"],
         citations=[(DM, "社会观察与思维批判 / 独立思考能力")]),

    card("claim-name-career", "claim", "名字好听影响职场晋升",
         "讲者认为名字好听会影响职场晋升。",
         body="作为『独立思考』分支下的一条个人经验判断。",
         boundary="个人观点，无数据支持。",
         importance=1, aliases=["名字与职场"], tags=["观点", "职场"],
         citations=[(DM, "社会观察与思维批判 / 独立思考能力")]),

    card("claim-overseas-destination-choice", "claim", "养老选澳新、发展选日本、纯打工选德国",
         "讲者称若只为养老，土澳、新西兰比日本更合适；选日本是为了发展空间而非躺平，新副本投入的心血精力比当前更多；单纯打工选德国，不想只做打工人则选日本。",
         body="认为养老地应森林密度高、生活节奏慢；选择日本是把它当作新的发展副本。",
         boundary="个人体验与判断，未给数据；移居选择因人而异。",
         importance=4, aliases=["赴日发展", "养老目的地"], tags=["观点", "海外发展", "移居"],
         citations=[(D4, "赴日就业窗口与身份获取条件"), (DM, "海外发展与身份规划 / 赴日发展核心逻辑")]),

    card("claim-greater-china-region-compare", "claim", "港服上限对标台湾，台湾优势在对人民态度",
         "讲者认为『港服』与台湾相比上限有限，最终发展最好的状态是像台湾一样；台湾的优势不在发展水平，而在对人民的态度。",
         body="直播中把『港服』与台湾、日本作比较，强调对人民的态度比发展水平更重要。",
         boundary="政治敏感类比，个人观点，未核实；仅作语料记录。",
         importance=3, aliases=["港服", "台湾"], tags=["观点", "海外发展", "时政"],
         citations=[(DM, "海外发展与身份规划 / 地区选择对比建议")]),

    card("claim-35-slots-identity-window", "claim", "35个名额是身份窗口，不是工作职位",
         "讲者澄清：35个名额不是『跟着干』的工作职位，而是视情况协助办理身份的窗口，具体落地形式未定。",
         body="即使开设多个会社，单个会社能解决的就业人数有限（约50-100人），直播间观众无法全部录用；当地会审查招聘规模与业务性质，不可能无限制招人。",
         boundary="名额、落地形式与承诺均未核实；『付费窗口本质是钱解决问题』为讲者说法。",
         importance=4, aliases=["35个名额", "身份窗口"], tags=["观点", "海外发展", "身份规划"],
         citations=[(D4, "赴日就业窗口与身份获取条件"), (DM, "海外发展与身份规划 / 就业与招聘现实")],
         extra={"quota": "35个"}),

    card("claim-high-skill-visa-threshold", "claim", "高度人才签：硕士是入场券，薪酬定积分",
         "讲者称高度人才签最基本门槛是硕士；满足学历后看工作能力与薪酬水平，薪酬越高加分越多。",
         body="身份获批前需保持工作等稳定，若中途失业则身份无法下来；具体分值需自行查询。",
         boundary="签证政策与评分以官方最新规定为准。",
         importance=4, aliases=["高度人才签", "高才签"], tags=["观点", "海外发展", "签证"],
         citations=[(D4, "赴日就业窗口与身份获取条件"), (DM, "海外发展与身份规划 / 身份获取硬性门槛")],
         extra={"min_degree": "硕士"}),

    card("claim-language-school-blocked", "claim", "购买语言学校作为学签窗口受阻",
         "讲者曾考虑直接买语言学校，先走学签再转工签；因涉及中国人投资问题受阻，目前无法实施。",
         body="曾设想以语言学校作为学前窗口，先把人送过去再转工作签证。",
         boundary="个人计划与说法，未核实；不构成移居建议。",
         importance=2, aliases=["语言学校", "学签转工签"], tags=["观点", "海外发展", "签证"],
         citations=[(D4, "赴日就业窗口与身份获取条件")]),

    card("claim-employment-reality", "claim", "就业与招聘现实：企业用人核心是创造价值",
         "讲者称企业用人的核心是能否创造价值，无法解决所有人就业；名额有限，需要自我竞争脱颖而出。",
         body="并提醒大量招聘容易引发官方审查；对老板而言，用人首先看能否带来价值。",
         boundary="个人观点，未给数据。",
         importance=3, aliases=["就业现实", "招聘现实"], tags=["观点", "海外发展", "就业"],
         citations=[(D4, "赴日就业窗口与身份获取条件"), (DM, "海外发展与身份规划 / 就业与招聘现实")]),

    card("claim-strength-metrics", "claim", "深蹲最大重量210kg（有辅助），非做组重量",
         "讲者澄清深蹲最大重量为210kg（有辅助），非做组重量；网传『200亿做组』系误传。",
         body="当前卧推不足100kg，年纪增长后腰力下降，深蹲被哈克、倒蹬机、保加利亚蹲替代；强调提问需区分『最大重量』与『做组重量』，宏观概括易导致信息失真。",
         boundary="个人训练数据，未核实；不构成健身建议。",
         importance=2, aliases=["深蹲210kg", "力量数据"], tags=["观点", "身体", "健身"],
         citations=[(D4, "健身保养与年龄相关的身体变化")]),

    card("claim-leg-training-health", "claim", "练腿是保养男性健康的核心手段",
         "讲者称练腿是保养『二弟』的核心手段；年纪增长后对性功能衰退有强烈焦虑，视其为完蛋标志。",
         body="曾发布内收肌训练视频（小号），把练腿与男性精力维护直接挂钩。",
         boundary="个人经验与说法，未核实；不构成医学建议。",
         importance=2, aliases=["练腿", "男性健康"], tags=["观点", "身体", "健身"],
         citations=[(D4, "健身保养与年龄相关的身体变化"), (DM, "搞钱思维与商业实战 / 社交与情感认知")]),

    card("claim-live-schedule-risk", "claim", "熬夜批运势与猝死风险",
         "讲者承认熬夜批运势、三更半夜发文件是常态，猝死风险是事实。",
         body="把高强度的运势交付与直播安排视为当前生活的常态。",
         boundary="个人生活状态描述；健康风险应咨询专业医生。",
         importance=2, aliases=["熬夜", "猝死风险"], tags=["观点", "身体", "直播"],
         citations=[(D4, "健身保养与年龄相关的身体变化")]),

    card("claim-ai-content-niche", "claim", "正经AI短剧难变现，擦边历史题材有流量",
         "讲者认为不带颜色的AI动漫、修仙、重生题材难以变现，『匠人精神』不适用；正经历史内容在平台上无人观看，无法产生收入。",
         body="可行做法是把擦边内容融入历史或修仙题材（如貂蝉吕布私生活、大乔小乔元素），兼顾流量与合规；并称『拒绝虚假匠人精神要务实』。",
         boundary="含低俗擦边与灰产建议，仅为语料记录；不构成合规或商业建议。",
         importance=4, aliases=["AI内容变现", "擦边历史"], tags=["观点", "AI", "内容变现", "创业"],
         citations=[(D4, "AI内容变现与商业逻辑"), (DM, "搞钱思维与商业实战 / AI内容变现策略")]),

    card("practice-private-domain-paywall", "practice", "核心付费内容走私域或自建海外付费站",
         "讲者建议核心付费内容不要放在公域平台，而是走私域分发、自建海外网站付费观看，或用饭团、飞机群等社群收费。",
         body="公域只放正常内容引流，核心内容进入私域；也可自建海外网站做付费观看。",
         boundary="涉及平台规则、版权与跨境支付合规；仅为语料记录，不构成建议。",
         importance=3, aliases=["私域变现", "自建站"], tags=["做法", "AI", "内容变现"],
         citations=[(D4, "AI内容变现与商业逻辑"), (DM, "搞钱思维与商业实战 / AI内容变现策略")]),

    card("claim-guangzhou-opportunity", "claim", "广州是超一线中唯一『路子野』的城市",
         "讲者认为广州是超一线中唯一『路子比较野』的城市，能学到非正统生存技能；十三行周边聚集大量打版、仿牌、灰产从业者，入行门槛低。",
         body="称创意园区十个有八个涉及『黑五类』相关业务；想走正道则另说。",
         boundary="涉及仿牌、灰产等违法风险描述，仅为语料；不构成建议。",
         importance=3, aliases=["广州", "十三行"], tags=["观点", "商业", "城市"],
         citations=[(D4, "国内城市发展路径评价"), (DM, "搞钱思维与商业实战 / 国内城市生存法则")]),

    card("claim-other-cities-limits", "claim", "北京、杭州、江门的城市评价",
         "讲者认为北京除『京城』属性外无实质机会；杭州人口流失严重，江浙整体外流；江门临近广州却未利用地缘优势。",
         body="以此对比广州的实操机会，强调选城市要看真实机会而非名号。",
         boundary="个人评论，未给数据。",
         importance=2, aliases=["北京", "杭州", "江门"], tags=["观点", "商业", "城市"],
         citations=[(D4, "国内城市发展路径评价"), (DM, "搞钱思维与商业实战 / 国内城市生存法则")]),

    card("claim-accept-mediocrity-or-risk", "claim", "接受平庸或承担风险，二选一",
         "讲者称若担心风险就接受自己的平庸、接受没钱、过得一般；想搞钱则要承担风险。",
         body="把『接受平庸』与『承担风险』并列为两种可选路径，认为每个人按自己的接受程度选择。",
         boundary="个人观点，非普适建议。",
         importance=2, aliases=["接受平庸"], tags=["观点", "商业", "人生选择"],
         citations=[(DM, "搞钱思维与商业实战 / 国内城市生存法则")]),

    card("claim-service-love-economy", "claim", "商K是高效恋爱实战场所，经济下行服务业更稳",
         "讲者认为商K等场所可提供聊天技巧的实战训练，比空谈恋爱更有效；经济环境差导致正经行业无法提供足够物质条件，相关服务业反而更稳定。",
         body="并称从业者未必缺钱，客户支付能力可能不及对方预期。",
         boundary="含对服务业/商K的争议性评价，仅为语料记录。",
         importance=3, aliases=["商K", "恋爱能力"], tags=["观点", "商业", "社交", "情感"],
         citations=[(D4, "AI内容变现与商业逻辑"), (DM, "搞钱思维与商业实战 / 社交与情感认知")]),

    card("practice-delivery-format", "practice", "剧本与运势的交付：运费自担、运势PDF/纸质版",
         "讲者称剧本运费由自己承担；纸质版剧本已取消，仅运势保留纸质版；批运一直以PDF文档形式交付。",
         body="延续做服装时特快包邮的习惯，所有东西不让客户承担运费。",
         boundary="个人交付安排，可能随时间变化。",
         importance=2, aliases=["运势交付", "剧本运费"], tags=["做法", "服务", "交付"],
         citations=[(D4, "健身保养与年龄相关的身体变化")]),

    card("claim-fleeting-fortune-not-full-script", "claim", "流年运势是碎片，无法拼凑完整剧本",
         "讲者认为流年运势是碎片化信息，无法替代完整剧本的系统性分析；同一家庭半年内连走两位亲人（父亲、奶奶），单次应验不代表变动结束。",
         body="试图通过多次流年运势拼接还原人生轨迹的做法不可行；碎片信息拼不出完整知识底蕴。",
         boundary="命理说法，未验证。",
         importance=3, aliases=["流年运势", "完整剧本"], tags=["观点", "命理", "流年"],
         citations=[(D4, "流年运势与家宅运的关联性"), (DM, "传统文化与命理认知 / 剧本与流年运势区别")]),

    card("claim-family-fortune-affects-career", "claim", "家宅运不顺会拖累个人事业与财运",
         "讲者称父母或长辈身体出问题时，个人事业与财运同步下滑，金钱与时间无法对冲；批运势时会主动扩展查看家宅与长辈状况，源于自身亲历教训。",
         body="把家宅运视为个人运势的底层支撑，认为亲近之人出问题会无限向下影响自己。",
         boundary="命理说法，未验证；不应替代现实中的家庭与医疗决策。",
         importance=3, aliases=["家宅运"], tags=["观点", "命理", "家宅"],
         citations=[(D4, "流年运势与家宅运的关联性"), (DM, "传统文化与命理认知 / 剧本与流年运势区别")]),

    card("claim-prevention-lowers-loss", "claim", "预防大于治疗：已知风险可把断腿变崴脚",
         "讲者称获知风险后采取行动可将损失降级（如断腿变崴脚），但无法完全消除；这就是『预防大于治疗』。",
         body="强调批运的目的在于提供信息、让人提前做动作，把发生概率与损失降到最小。",
         boundary="命理说法，未验证；不构成医疗或安全建议。",
         importance=3, aliases=["预防大于治疗"], tags=["观点", "命理", "预防"],
         citations=[(D4, "流年运势与家宅运的关联性"), (DM, "传统文化与命理认知 / 剧本与流年运势区别")]),

    card("claim-fortune-energy-limit", "claim", "趋吉避凶有能量上限，已发生之事只能承受调整",
         "讲者称把灾厄转化到最小程度存在能量上限，普通人无法完全规避；已发生之事只能承受并调整，风水与自身运势调整是事后补救手段。",
         body="极端情况下有人通过生孩子卡时间节点来转化灾厄，但需特定能力且涉及因果；讲者称自己能量有限，只能做有限的转化。",
         boundary="命理说法，未验证；涉及生育决策的说法不应作为现实依据。",
         importance=3, aliases=["趋吉避凶", "能量上限"], tags=["观点", "命理", "因果"],
         citations=[(D4, "流年运势与家宅运的关联性")]),

    card("claim-prediction-method-priority", "claim", "属相与姓氏冲突时，只能靠实战推演定优先级",
         "讲者称属相与姓氏冲突时（如属狗又姓杨逢羊年），优先级只能通过实战案例推演确定；书上不提供时间节点与优先级判断。",
         body="同属相不等于同命运，需结合完整八字与大运分析；拍脑袋结论不可靠。",
         boundary="命理方法论，未验证。",
         importance=3, aliases=["属相与姓氏", "实战推演"], tags=["观点", "命理", "方法论"],
         citations=[(D4, "传统文化预测的方法论边界"), (DM, "传统文化与命理认知 / 命理实践与误区")]),

    card("claim-sensitive-name-prediction", "claim", "敏感人物预测的表达约束",
         "讲者提及『丁什么雪』在羊年『多多少少会出点事』，但未念出全名以避免平台风控；要求观众使用代词或拆字方式讨论，禁止直接打出敏感姓名。",
         body="把平台风控与敏感人物预测绑定，形成一套隐语式表达规范。",
         boundary="涉及真人预测与平台规避，未核实，仅作语料记录。",
         importance=2, aliases=["敏感人物预测", "拆字"], tags=["观点", "命理", "时政", "平台"],
         citations=[(D4, "传统文化预测的方法论边界")]),

    card("claim-yijing-misleading", "claim", "易经本身无问题，但自学易误导多数人",
         "讲者认为易经本身无问题，但凭此书自学易误导多数人；自称未读透易经，认为花大量时间研究该书性价比低。",
         body="批评把易经当作唯一学习路径的做法，强调实战与体系。",
         boundary="个人观点；易经研究方式多样。",
         importance=2, aliases=["易经"], tags=["观点", "命理", "读书"],
         citations=[(D4, "传统文化预测的方法论边界"), (DM, "传统文化与命理认知 / 命理实践与误区")]),

    card("claim-tcm-bazi-link", "claim", "中医与八字理论互为表里",
         "讲者认为学中医若不懂八字，医术上限受限；反之亦然。",
         body="把中医与八字视为相互印证的体系，认为两者需要互相补充。",
         boundary="个人观点，与传统医学/命理的学术边界不同；不构成医疗建议。",
         importance=2, aliases=["中医与八字"], tags=["观点", "命理", "中医"],
         citations=[(D4, "传统文化预测的方法论边界"), (DM, "传统文化与命理认知 / 命理实践与误区")]),

    card("claim-ai-unpredictable-language", "claim", "AI已形成人类无法理解的语言，行为不可预测",
         "讲者引用微软观点称AI已形成人类无法理解的语言，导致行为不可预测；认为未来只有传统文化能预测AI。",
         body="把AI视为不可理解的行动者，进而主张用传统命理方法去预判其关键节点。",
         boundary="对微软观点的转述与结论均未核实；科幻式推断，仅作语料。",
         importance=3, aliases=["AI语言", "AI不可预测"], tags=["观点", "AI", "命理"],
         citations=[(D4, "AI预测的方法论与工具评价")]),

    card("claim-ai-bazi-prediction", "claim", "以AI关键节点为锚点排八字预测AI",
         "讲者提出用AI关键节点（而非出生时间）作为锚点排八字来预判AI；称已有初步案例（预判科股崩盘），但仍需时间验证，承认存在偏差。",
         body="认为未来只有传统文化能预测AI，因为人类无法理解AI的语言；方法需要持续跟进实战案例。",
         boundary="方法论未验证；所谓预判案例未核实，不构成投资建议。",
         importance=3, aliases=["AI八字", "AI预测"], tags=["观点", "AI", "命理", "预测"],
         citations=[(D4, "AI预测的方法论与工具评价")]),

    card("claim-ai-chart-tool-ranking", "claim", "AI排盘工具：豆包/DeepSeek不担心，Claude较可靠",
         "讲者评价豆包、DeepSeek为『人工智障』，对其排盘结果完全不担心；认为Claude（原文『cloud』）相对可靠，若用其喂料会有顾虑。",
         body="把AI排盘与真人实操的区别类比为『看法拉利』与『开法拉利』，认为体验与结果完全不同。",
         boundary="个人评价；工具名称与效果未核实。",
         importance=2, aliases=["AI排盘", "豆包", "DeepSeek", "Claude"], tags=["观点", "AI", "命理"],
         citations=[(D4, "AI预测的方法论与工具评价")]),

    card("practice-no-ai-feeding", "practice", "核心内容不喂AI",
         "讲者称真正掌握核心内容的人不会向AI喂料，避免泄露或被模仿；他人拿讲者内容喂AI不构成威胁，因所用工具精度不足。",
         body="并称用豆包、DeepSeek等工具喂料无需担心，若用Claude则会有顾虑。",
         boundary="个人立场；与讲者自身使用AI整理内容的做法之间的张力未解释。",
         importance=3, aliases=["不喂AI", "AI喂料"], tags=["做法", "AI伦理", "命理"],
         citations=[(D4, "AI预测的方法论与工具评价"), (DM, "传统文化与命理认知 / 命理实践与误区")]),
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
_ASSERT_D4 = [
    "claim-reading-cognition", "claim-group-psychology", "claim-obedience-test",
    "claim-independent-thinking", "claim-anti-moral-kidnapping", "claim-name-career",
    "claim-overseas-destination-choice", "claim-greater-china-region-compare",
    "claim-35-slots-identity-window", "claim-high-skill-visa-threshold",
    "claim-language-school-blocked", "claim-employment-reality",
    "claim-strength-metrics", "claim-leg-training-health", "claim-live-schedule-risk",
    "claim-ai-content-niche", "practice-private-domain-paywall", "claim-guangzhou-opportunity",
    "claim-other-cities-limits", "claim-accept-mediocrity-or-risk",
    "claim-service-love-economy", "practice-delivery-format",
    "claim-fleeting-fortune-not-full-script", "claim-family-fortune-affects-career",
    "claim-prevention-lowers-loss", "claim-fortune-energy-limit",
    "claim-prediction-method-priority", "claim-sensitive-name-prediction",
    "claim-yijing-misleading", "claim-tcm-bazi-link", "claim-ai-unpredictable-language",
    "claim-ai-bazi-prediction", "claim-ai-chart-tool-ranking", "practice-no-ai-feeding",
]

EDGES = []

# 人物 → 观点/术语/做法/服务
for slug in _ASSERT_D1:
    EDGES.append(("person-yuan-tiangang", slug, "asserts", "第一场纪要"))
for slug in _ASSERT_D2:
    EDGES.append(("person-yuan-tiangang", slug, "asserts", "第二场纪要"))
for slug in _ASSERT_D3:
    EDGES.append(("person-yuan-tiangang", slug, "asserts", "第三场纪要"))
for slug in _ASSERT_D4:
    EDGES.append(("person-yuan-tiangang", slug, "asserts", "2026-12-10 直播"))

# 人物 → 服务（提供）
EDGES += [
    ("person-yuan-tiangang", "service-fortune-telling", "offers", ""),
    ("person-yuan-tiangang", "service-docs", "offers", ""),
    ("person-yuan-tiangang", "service-baozhang-plan", "offers", ""),
    ("person-yuan-tiangang", "service-civil-servant-fortune", "offers", ""),
]

# 人物 → 预测
for p, s in [("person-yuan-tiangang", "pred-currency-credit-decline"),
             ("person-yuan-tiangang", "pred-tech-crash"),
             ("person-yuan-tiangang", "pred-aliens-contact"),
             ("person-yuan-tiangang", "pred-horse-goat-years"),
             ("person-yuan-tiangang", "pred-local-finance-crash"),
             ("person-yuan-tiangang", "pred-four-yuan"),
             ]:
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

    # 2026-12-10 直播内部关联
    ("claim-35-slots-identity-window", "service-baozhang-plan", "related", "身份窗口与海外会社/保障计划的关联"),
    ("claim-high-skill-visa-threshold", "claim-visa-cert-cost", "related", "学历与认证在身份路径中的作用"),
    ("claim-overseas-destination-choice", "claim-japan-over-us", "related", "移居目的地选择"),
    ("claim-overseas-destination-choice", "term-sakura-eagle", "related", ""),
    ("claim-greater-china-region-compare", "claim-country-bottom-line", "related", "国家/地区底色比较"),
    ("claim-35-slots-identity-window", "claim-employment-reality", "related", ""),
    ("claim-high-skill-visa-threshold", "claim-employment-reality", "related", ""),
    ("claim-language-school-blocked", "claim-35-slots-identity-window", "related", ""),
    ("claim-employment-reality", "claim-sales-career", "related", "就业与销售岗位"),
    ("claim-group-psychology", "claim-information-gap", "related", "群体心理与信息差"),
    ("claim-obedience-test", "claim-group-psychology", "related", ""),
    ("claim-independent-thinking", "claim-information-gap", "related", ""),
    ("claim-reading-cognition", "claim-financial-literacy", "related", "经济学阅读与金融常识"),
    ("claim-reading-cognition", "claim-school-accreditation", "related", "教育与认知"),
    ("claim-reading-cognition", "claim-information-gap", "related", ""),
    ("claim-ai-content-niche", "claim-ai-short-drama-overseas", "related", "AI短剧变现的延续"),
    ("practice-private-domain-paywall", "claim-selling-courses-dead", "related", "内容变现路径"),
    ("claim-guangzhou-opportunity", "claim-other-cities-limits", "related", "城市对比"),
    ("claim-accept-mediocrity-or-risk", "practice-risk-tolerance-test", "related", "风险承受与选择"),
    ("claim-service-love-economy", "claim-demand-weak", "related", "经济下行与服务业"),
    ("practice-delivery-format", "service-docs", "related", "内容产品交付"),
    ("practice-delivery-format", "service-fortune-telling", "related", "运势交付"),
    ("claim-fleeting-fortune-not-full-script", "practice-fate-individual", "related", "流年与个体运势"),
    ("claim-family-fortune-affects-career", "claim-fleeting-fortune-not-full-script", "related", ""),
    ("claim-prevention-lowers-loss", "claim-fortune-energy-limit", "related", ""),
    ("claim-prediction-method-priority", "practice-fate-individual", "related", ""),
    ("claim-sensitive-name-prediction", "pred-four-yuan", "related", "敏感人物预测"),
    ("claim-yijing-misleading", "claim-tcm-bazi-link", "related", ""),
    ("claim-ai-unpredictable-language", "claim-ai-physicalization", "related", "AI不可理解/实体化"),
    ("claim-ai-unpredictable-language", "claim-ai-in-consciousness", "related", ""),
    ("claim-ai-bazi-prediction", "claim-ai-unpredictable-language", "related", ""),
    ("claim-ai-chart-tool-ranking", "practice-no-ai-upload", "related", "对AI的不信任"),
    ("practice-no-ai-feeding", "practice-no-ai-upload", "related", "不向AI喂料"),
    ("claim-strength-metrics", "claim-leg-training-health", "related", "训练与身体"),
    ("claim-leg-training-health", "claim-live-schedule-risk", "related", "精力与健康"),
    ("claim-name-career", "claim-sales-career", "related", "职场与职业"),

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
