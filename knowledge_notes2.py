# -*- coding: utf-8 -*-
"""袁天罡K第二批补充材料（2026-12-21 上传）的卡片。

来源包括：手写笔记 3 页、投资/流动性帖文截图、墓改风水视频截图。
用户确认全部内容属于袁天罡K。原件与初步转写见本地
raw/2026-12-21-handwritten-notes-batch2/（不进入公开仓库）。
所有内容仍以 draft 入库，含个人判断、贬损表达与未核实概括。
"""

H2 = "note-yuan-handwritten-2"
H3 = "post-yuan-investing-akrkk"
H4 = "video-yuan-tomb-fengshui"

SOURCES = {
    H2: dict(kind="other", title="袁天罡K手写笔记（第二批3页）",
             author="袁天罡K（用户确认）", year=2026,
             publisher="用户上传手写照片", license="private",
             note="用户 2026-12-21 上传的第二批手写笔记；本地 raw/2026-12-21-handwritten-notes-batch2/。"),
    H3: dict(kind="other", title="袁天罡K帖文截图：投资、现金流与流动性",
             author="袁天罡K（用户确认）", year=2026,
             publisher="用户上传社交媒体截图", license="private",
             note="截图账号显示 Akrkk，帖文提到 k哥；用户确认内容属于袁天罡K。"),
    H4: dict(kind="other", title="袁天罡K视频截图：墓不可乱改",
             author="袁天罡K（用户确认）", year=2026,
             publisher="用户上传视频截图", license="private",
             note="视频字幕为墓改风水文本；用户确认内容属于袁天罡K。"),
}


def card(slug, type_, title, statement, *, body="", assumptions=None, boundary="",
         importance=3, aliases=None, tags=None, citations=None, extra=None):
    return dict(slug=slug, type=type_, title=title, statement=statement, body=body,
                assumptions=assumptions or [], boundary=boundary, importance=importance,
                status="draft", aliases=aliases or [], tags=tags or [],
                citations=citations or [], extra=extra or {})


NODES = [
    # ================= 情绪应激与童年缺失 =================
    card("claim-personality-circle", "claim", "人是周期性的：0.5~4 岁形成性格结构",
         "袁天罡K认为人是周期性、循环的；从出生到 4 岁，探索、了解世界并经历痛苦，会决定一个人的性格结构与情绪应激模型。",
         body="原文：『人是周期性与循环的东西』『从出生是个圆，出生→探索/了解→痛苦→世界』『0.5~4岁探索，父母回应，造就了痛苦』；『导致○变为缺失一部分』；『该过程无法修正：童年阴影影响终生，只能通过后天修复，破镜重圆还是有缝隙』。",
         boundary="把性格主要归因于 0.5~4 岁，是个人化的决定论；发展心理学与神经科学有更复杂的解释，未核实。",
         importance=4, tags=["人格", "童年", "手写笔记"], citations=[(H2, "第1页")]),

    card("claim-emotional-stress-model", "claim", "情绪应激模型：刺激到某个点就会花钱",
         "袁天罡K认为童年经历会形成每个人的情绪应激模型；当外界刺激碰到某个点，这个人就会花钱（或被触发）。",
         body="原文：『决定每个人 情绪应激模型』；图：刺激到这个点，时?这个人就会花钱；『情绪应激模型是现象，抽象思维』。",
         boundary="『情绪应激模型』是讲者用语；刺激点与消费行为的直接因果未核实。",
         importance=3, tags=["情绪", "消费", "手写笔记"], citations=[(H2, "第1页"), (H2, "第2页")]),

    card("claim-anger-physical-reaction", "claim", "生气时的结巴、抽搐与抢话，来自童年缺失",
         "袁天罡K把成年后的情绪反应追溯到童年：生气时结巴、抽搐，讨论时急于让大家听他说，爱啃手，都与小时候被反复攻击缺失处、被打断、被打或没吃够有关。",
         body="原文：『例如有人一生气就会结巴、抽搐（小时被反复攻击缺失处）』『讨论时着急、要大家都听他说（小时经常被打断 or 被打）』『爱啃手（小时候没吃够?）』。",
         boundary="个人观察与民间心理解释；这些行为也可能有生理、习惯等多种原因，不能作诊断。",
         importance=3, tags=["情绪", "童年", "手写笔记"], citations=[(H2, "第2页")]),

    card("claim-attack-breaks-defense", "claim", "攻击一个人的缺失处，会让他破防",
         "袁天罡K认为，情绪应激模型是现象、抽象思维；当你攻击一个人的缺失处，他会破防，而其他地方不会。",
         body="原文：『情绪应激模型是现象 抽象思维 当你攻击［箭头］石皮（破防）而其他地方不会』。",
         boundary="个人观察；『破防』为网络用语，不是心理学术语；不能据此诊治或操控他人。",
         importance=2, tags=["情绪", "破防", "手写笔记"], citations=[(H2, "第2页")]),

    card("claim-anger-stops-internal-consumption", "claim", "人被逼急了就不会内耗",
         "袁天罡K认为，当一个人被逼急了，就不会再内耗（原文末字也可能写作『伪装』，字迹待核对）。",
         body="原文：『当一个人被干急了就不会内耗了』（末字或为『伪装』）。",
         boundary="个人观察；情绪爆发不等于解决问题，不能作为情绪管理建议。",
         importance=2, tags=["情绪", "内耗", "手写笔记"], citations=[(H2, "第2页")]),

    # ================= 教育、阶级与意识形态 =================
    card("claim-learning-vs-education", "claim", "学习是主动探索，教育是被动的",
         "袁天罡K把学习与教育区分开：人对新事物产生强烈兴趣、主动探索，才是学习；教育往往是强制被动的。",
         body="原文：『人对新事物的探索，出现强烈兴趣的行为：学习；基于社会/了解探索』；『教育是强制被动的教育≠学习』；『JY（外部刺激、展示、投其所好的满足）』。用户补充：JY 指教育。",
         boundary="对学校教育的整体否定是个人观点；学习与教育并非必然对立。",
         importance=3, tags=["教育", "学习", "手写笔记"], citations=[(H2, "第1页")]),

    card("claim-ideology-chain", "claim", "本能 + 教育（JY）→ 性格 → 意识形态",
         "袁天罡K把人格与意识形态的形成写成一条链：本能加上定向的教育（JY），形成性格，性格再形成意识形态。",
         body="原文：『本能+JY(定向)→性格→意识形态』；『JY(外部刺激、展示、投其所好的满足)』。用户补充：JY 指教育。",
         boundary="原文对 JY 的旁注是外部刺激、展示、投其所好的满足，用户补充 JY 指教育；这条链是个人模型，未核实。",
         importance=3, tags=["人格", "意识形态", "手写笔记"], citations=[(H2, "第1页")]),

    card("claim-ideology-shell", "claim", "意识形态通过观点、要求和逻辑外壳运作",
         "袁天罡K认为，意识形态的操作方式是：输出观点、提出要求，再形成一层逻辑包装的外壳；这层外壳可以被击碎。",
         body="原文：『基于意识形态—输出观点+提出要求—形成逻辑包装的外壳/击碎』；『脑补—激发唯心主义』。",
         boundary="个人化的修辞分析，未给出具体案例或验证方法。",
         importance=3, tags=["意识形态", "逻辑", "手写笔记"], citations=[(H2, "第1页")]),

    card("term-enlightenment", "term", "开悟（讲者用法）",
         "袁天罡K区分『老实人』与『开悟』：老实人激发的是自身缺失的地方，开悟则激发他人的缺失，但又会忘记自己的。",
         body="原文：『老实人激发的是自身的缺的地方 而开悟 激发他人的缺失但又会忘记自己的』。",
         boundary="这是讲者对『开悟』的独特定义，不是通常的修行/佛学含义；未展开论证。",
         importance=4, aliases=["开悟"], tags=["术语", "开悟", "手写笔记"], citations=[(H2, "第2页")]),

    card("claim-abuse-attraction", "claim", "童年父母对抗，会让人寻找不被打又不爱自己的伴侣",
         "袁天罡K举例：小时候父母相互对抗，好孩子长大后不想找家暴男；但有些人会找那种不打她、却也不爱她的男人——这是童年定向的教育（JY）模式在起作用。",
         body="原文：『小时候父母相互对抗 好孩子长大不想找家暴男 但是这种人计男的不打她还不爱他（定向了JY模式 在心中）』。用户补充：JY 指教育。",
         boundary="把伴侣选择归因于童年模式，是个人观察；不能用来指责受害者或预测关系。",
         importance=2, tags=["两性", "童年", "手写笔记"], citations=[(H2, "第1页")]),

    card("claim-class-consensus-pain", "claim", "赚钱项目靠阶级共识与阶级痛点",
         "袁天罡K认为，『10~100 万怎么赚、为什么有人信』的答案在阶级共识：先找到某个阶级的痛点，激发它，再让人为此买单（定向收割）。",
         body="原文：『10~100万 怎么赚 为什么有人信 → 阶级共识 → 激发该阶级痛点，进而为此买单（定向收割）』；『互联网上限 有反射了阶级幻想』。",
         boundary="这是营销/割韭菜式的分析，带有操纵色彩；未核实，不构成商业建议。",
         importance=3, tags=["阶级", "营销", "手写笔记"], citations=[(H2, "第1页")]),

    card("claim-wealth-shaming", "claim", "攻击有钱人买贵衣服，是想不劳而获",
         "袁天罡K认为，有人说『这品牌衣服……』攻击有钱人，背后是不愿支付却想得到，以及『我穷你不能有钱』的心理。",
         body="原文：『有钱人买贵衣服有人说这品牌衣服……他攻击是：不愿支付却想得到利益导向是 我穷你不能有钱这样子会实现我FW』。",
         boundary="『FW』含义不明；把对消费的批评一律归因于嫉妒，是过度概括。",
         importance=2, tags=["阶级", "消费", "手写笔记"], citations=[(H2, "第2页")]),

    card("claim-parent-cognitive-inheritance", "claim", "父母传递的是认知代继，不是生存代继",
         "袁天罡K认为父母传递给孩子的是认知代继，不是生存代继；例如老一辈喝热水，是时代特点造成的认知，不是生存真理。",
         body="原文：『父母认知传递的表现：生存代继，例如老一辈喝热水（时代特点导致）客观群体』；『（指认知代继 不是生存代继）』。",
         boundary="『认知代继/生存代继』为讲者用语；代际传递的内容与机制需具体分析。",
         importance=2, tags=["父母", "认知", "手写笔记"], citations=[(H2, "第1页")]),

    # ================= 产品与市场 =================
    card("claim-product-space", "claim", "产品空间与操作空间",
         "袁天罡K认为做产品要看『产品空间』与『操作空间』；他举除甲醛、服装为例，认为服装的操作空间大。",
         body="原文：『如何做好一个产品』『产品空间：例 做除甲醛；服装→操作空间大』。",
         boundary="个人商业观察；缺少具体市场数据。",
         importance=2, tags=["产品", "商业", "手写笔记"], citations=[(H2, "第3页")]),

    card("claim-product-collision", "claim", "产品操作空间要与主流产生碰撞",
         "袁天罡K认为产品中的操作空间要与主流产生碰撞，例如健身服装与健身网红、服装的单一属性与时间/健身的结合。",
         body="原文：『在产品中 操作空间要与主流产生碰撞』『例：健身服装与健身网红』『服装单一属性穿<时间?/情感?>健身』。",
         boundary="个人产品判断；需结合具体市场验证。",
         importance=2, tags=["产品", "市场", "手写笔记"], citations=[(H2, "第3页")]),

    card("claim-self-value-display", "claim", "卖衣服要区分自嗨价值与用户价值",
         "袁天罡K举服装案例：不能因为自嗨价值而买衣服；如果要让不同的人看到价值，应该展示自己的年轻、清纯（具体案例字迹待核对）。",
         body="原文：『文教因为白嫖价值导致』『如果要让不同显示价值 应该展示自己的年轻、清纯』。",
         boundary="原文案例字迹不清，可能涉及特定人物；这里的『年轻、清纯』是讲者的产品展示判断，不是普遍审美标准。",
         importance=2, tags=["产品", "展示", "手写笔记"], citations=[(H2, "第3页")]),

    card("claim-healthy-life-product", "claim", "健康生活、养生课与健康外卖场景",
         "袁天罡K举例健康生活、养生知识课，以及外卖（健康）在密集写字楼和健身房附近的场景，认为健康是可操作的产品方向。",
         body="原文：『健康生活·养生知识课』『外卖（健康）密集写字楼&健身房』。",
         boundary="商业想法未验证；健康产品与课程需合规、科学依据。",
         importance=2, tags=["健康", "产品", "手写笔记"], citations=[(H2, "第3页")]),

    card("claim-market-platform", "claim", "市场是自己跑的；能落地的才叫平台",
         "袁天罡K认为市场是自己跑出来的，要认清自己、放下面子；有发展空间并且能落地的，才叫平台。",
         body="原文：『市场是自己跑的 认清自己放下面子』『有发展空间并且能落地的才叫平台』。",
         boundary="个人创业经验；平台定义非标准。",
         importance=2, tags=["市场", "平台", "手写笔记"], citations=[(H2, "第3页")]),

    card("claim-money-decoding", "claim", "挣钱是对人下意识行为的解构过程",
         "袁天罡K认为，挣钱是对人下意识行为的解构过程。",
         body="原文：『挣钱是对人下意识行为的解构过程』。",
         boundary="个人化概括；未展开『解构』的具体方法。",
         importance=3, tags=["挣钱", "下意识", "手写笔记"], citations=[(H2, "第2页")]),

    # ================= 流动性、做市商与现金流 =================
    card("claim-cash-flow-first", "claim", "普罗大众不配投资，先留好现金流",
         "袁天罡K认为普罗大众在没有能力时不配谈『投资』，应先留好现金流；他批评在能力不足时被各种信息带着去炒股。",
         body="原文：『你们不配“投资”这两个字... 作为普罗大众来说没到有那个能力的时候，留好现金流会很舒服』；『让你们留好你们的现金流』。",
         boundary="这是对散户的严厉劝告，带有羞辱性表达；『不配投资』不是严谨的金融建议。",
         importance=3, tags=["投资", "现金流", "帖文"], citations=[(H3, "第4-5页")]),

    card("claim-market-liquidity", "claim", "真正的市场生态是流动性",
         "袁天罡K称，真正的市场生态是流动性；不懂流动性，就不懂市场。",
         body="原文：『真正的市场生态是流动性；什么是流动性自己动动脑子搞清楚』。",
         boundary="流动性是市场概念，但讲者未给出定义；需结合金融学核实。",
         importance=3, tags=["投资", "流动性", "帖文"], citations=[(H3, "第4-5页")]),

    card("claim-market-maker-spread", "claim", "做市商要的是差价，不是方向",
         "袁天罡K认为做市商的本质是赚差价，不是预测方向；做市商提供流动性、双向报价（spread）。",
         body="原文：『其次做市商，本质要的是差价，不是方向，提供流动性双向报价 spread！』。",
         boundary="做市商模式有多种，讲者的说明是简化版；未构成投资建议。",
         importance=3, tags=["投资", "做市商", "帖文"], citations=[(H3, "第4-5页")]),

    card("claim-no-public-prediction", "claim", "真正的交易者不公开预测个股",
         "袁天罡K认为，真正的交易者/做市商不会公开对某只股票发表主观看涨跌言论；他们不断交易，短频快，赚到该赚的就停。",
         body="原文：『任何真正的大佬也好，真的做市商也好，不可能去公开对某只股发表主观的看涨跌言论』；『交易过程短频快...高度集中操作完就结束这一天工作，不会很久。赚到该赚的大家就停』。",
         boundary="个人观察；现实中也有公开观点的交易者，不能一概而论。",
         importance=3, tags=["投资", "交易", "帖文"], citations=[(H3, "第4-5页")]),

    card("claim-90-percent-no-brain", "claim", "90% 的人没脑子；分析师和散户看的是乐色信息",
         "袁天罡K称 90% 的人没脑子，并贬称部分分析师和散户看的是『乐色』信息；他认为真正有东西的交易者不会去说定向的涨跌言论。",
         body="原文：『所以说你们90%的人没脑子』『什么首席分析师什么大神...都是乐色』。",
         boundary="粗俗、以偏概全的贬损；不能作为投资判断。",
         importance=2, tags=["投资", "散户", "帖文"], citations=[(H3, "第4-5页")]),

    # ================= 墓地风水 =================
    card("claim-tomb-three-no-change", "claim", "墓有三不可改",
         "袁天罡K引用的墓改文本称，凡改墓有三不可改：开家见龟蛇生气物、土中有温暖气或乳气、紫藤交合棺；这些是祥瑞之验，改必遭殃。",
         body="原文：『墓不可乱改。凡改基，有三不可改者：一，开家见龟蛇生气物，则不可改；二，土中有温暖气，或乳气，或如务，不可改；三，紫藤交合棺，亦不可改。（此祥瑞之验，改必遭殃。）』",
         boundary="传统风水文本，未经核实；不构成迁墓、修墓或投资建议。",
         importance=2, tags=["风水", "墓地", "截图"], citations=[(H4, "第6页")]),

    card("claim-tomb-five-ominous", "claim", "墓有五不祥，宜速改",
         "该墓改文本列出五种不祥：坟无故自陷、坟上草木枯死、淫乱风声与六畜死绝、男女忤逆与劫盗、刑伤人口与家财耗散官事不休。",
         body="原文：『有五不祥，宜速改之：一，坟无故自陷；二，坟上草木枯死；三，淫乱风声，六畜死绝；四，男女忤逆，顾狂劫盗；五，刑伤人口，妇人不平，家财耗散，官事不休，人命盗贼宜速扦（迁?）之。』",
         boundary="传统风水文本，未经核实；这些对应关系没有科学依据，不构成建议。",
         importance=2, tags=["风水", "墓地", "截图"], citations=[(H4, "第6页")]),

    card("claim-tomb-direction", "claim", "向上犯者，改碑石字向则吉",
         "该墓改文本称，如果坟墓向上犯煞，应尽快把碑石的字向改正，就会转为吉。",
         body="原文：『又有向上犯者，作速将碑石改过字向则吉。』",
         boundary="传统风水说法，未经核实；不构成修缮或迁墓建议。",
         importance=2, tags=["风水", "墓碑", "截图"], citations=[(H4, "第6页")]),
]

EDGES = [
    ("claim-personality-circle", "claim-emotional-stress-model", "related", ""),
    ("claim-emotional-stress-model", "claim-attack-breaks-defense", "related", ""),
    ("claim-anger-physical-reaction", "claim-attack-breaks-defense", "related", ""),
    ("claim-personality-circle", "claim-parent-cognitive-inheritance", "related", ""),
    ("claim-learning-vs-education", "claim-ideology-chain", "related", ""),
    ("claim-ideology-chain", "claim-ideology-shell", "related", ""),
    ("term-enlightenment", "claim-class-consensus-pain", "related", ""),
    ("claim-class-consensus-pain", "claim-wealth-shaming", "related", ""),
    ("claim-abuse-attraction", "claim-filial-faith-control", "related", "童年模式与父母影响"),
    ("claim-product-space", "claim-product-collision", "related", ""),
    ("claim-product-collision", "claim-market-platform", "related", ""),
    ("claim-product-space", "claim-self-value-display", "related", ""),
    ("claim-money-decoding", "claim-class-consensus-pain", "related", ""),
    ("claim-cash-flow-first", "claim-market-liquidity", "related", ""),
    ("claim-market-liquidity", "claim-market-maker-spread", "related", ""),
    ("claim-market-maker-spread", "claim-no-public-prediction", "related", ""),
    ("claim-no-public-prediction", "claim-90-percent-no-brain", "related", ""),
    ("claim-tomb-three-no-change", "claim-tomb-five-ominous", "related", ""),
    ("claim-tomb-five-ominous", "claim-tomb-direction", "related", ""),
    ("claim-tomb-three-no-change", "claim-fleeting-fortune-not-full-script", "related", "墓改与家宅/运势"),
    ("claim-personality-circle", "claim-native-family-pattern", "related", ""),
    ("claim-ideology-chain", "claim-childhood-yy-addiction", "related", ""),
    ("claim-money-decoding", "claim-harvested-believers", "related", ""),
]
