# -*- coding: utf-8 -*-
"""袁天罡K手写笔记（7 页）的卡片。

来源：用户 2026-12-21 上传的 7 张手写笔记照片；用户确认内容属于袁天罡K。
原件与初步转写见本地 raw/2026-12-21-handwritten-notes/（不进入公开仓库）。
内容带有个人判断、刻板印象与未核实概括，全部以 draft 入库，不代表事实或建议。
"""

H1 = "note-yuan-handwritten"

SOURCES = {
    H1: dict(kind="other", title="袁天罡K手写笔记（7页）",
             author="袁天罡K（用户确认）", year=2026,
             publisher="用户上传手写照片", license="private",
             note="7 页手写笔记；本地 raw/2026-12-21-handwritten-notes/ 保存原件与初步转写。内容含个人判断、刻板印象与未核实概括。"),
}


def card(slug, type_, title, statement, *, body="", assumptions=None, boundary="",
         importance=3, aliases=None, tags=None, citations=None, extra=None):
    return dict(slug=slug, type=type_, title=title, statement=statement, body=body,
                assumptions=assumptions or [], boundary=boundary, importance=importance,
                status="draft", aliases=aliases or [], tags=tags or [],
                citations=citations or [], extra=extra or {})


NODES = [
    # ================= 人格与原生家庭 =================
    card("term-giant-baby", "term", "巨婴",
         "讲者用『巨婴』指心理上仍是婴儿状态的成年人：自私自利、想索取，会寻找能依附的框架，并容易成为『喜欢薅羊毛的高手』。",
         body="讲者把巨婴与偏执（被害妄想）、原生家庭相连：巨婴→不适配现实→偏执→回溯原生家庭；并称巨婴碰到『哥/姐』这一类型的对象时，出轨率就会下降。用户补充：这里的『哥/姐』指对象类型，不是兄弟姐妹。",
         boundary="『巨婴』是通俗/心理标签，不是临床诊断；讲者的归因带有个人判断与刻板印象，未核实。",
         importance=4, aliases=["巨婴"], tags=["人格", "手写笔记"], citations=[(H1, "第3页")]),

    card("claim-control-mother", "claim", "控制型圣母与强迫型依赖",
         "讲者用『控制型圣母』描述以付出、照顾为名，实际形成强迫型依赖的母亲；这种控制常与『为你好』相连。",
         body="原文：『控制型圣母—强迫型依赖（一般在独生 母亲家最小/人保老大）』；『控制型高的想改变妈那种』；『被强父母见过母女恋爱 like（我）控制性高的又不好男的』。字迹多处不清，具体关系推断待核对。",
         boundary="『控制型圣母』不是正式诊断；对母亲、独生与家庭角色的推断未核实，带有刻板印象。",
         importance=3, tags=["人格", "母职", "手写笔记"], citations=[(H1, "第1页")]),

    card("claim-native-family-pattern", "claim", "原生家庭塑造巨婴与偏执",
         "讲者认为巨婴与偏执的模式可追溯到原生家庭：小地方、独生或多子女家庭中的最小者（哥姐偏圣母）、母强父弱等，会形成相应的心理模式。",
         body="原文：『原生家庭→小地方 独生/多子最小、（且哥姐偏圣母）/母强父弱』；又说『迷茫、没有清晰的需求、害怕竞争、没定位』，并把『死作、得过且过、刻薄不担责、无理取闹』与巨婴、圣母相连。",
         boundary="把复杂人格归因于出生地与家庭结构，是讲者的个人观察，缺乏统计与临床依据，带有明显刻板印象。",
         importance=4, tags=["人格", "原生家庭", "手写笔记"], citations=[(H1, "第3页")]),

    card("claim-attack-anxiety-control", "claim", "极致焦虑会通过攻击别人确认权利/获利",
         "讲者认为，极致焦虑会转化为对他人的攻击，用来确认权利或获取利益；自恋与『婴圣』是相关心理特征。",
         body="原文：『极致焦虑→攻击别人 for 确认权利/获利』；『自恋←婴圣 心理特征 why 不能成为圣母一样领导人』；并提到『卖惨』。『婴圣』为原文用语，含义未展开。",
         boundary="个人观察与网络化表述；不能作为诊断或行为预测。",
         importance=3, tags=["人格", "焦虑", "手写笔记"], citations=[(H1, "第1页")]),

    card("claim-love-brain-emotional", "claim", "恋爱脑要的是情绪价值",
         "讲者认为普通『恋爱脑』追求的是情绪价值；巨婴则容易脑补自我感动，深层逻辑是缺乏安全感、想找强者兜底。",
         body="原文：『普通恋爱脑→情绪价值（like）』『喜欢脑补自我感动』『巨婴其底层逻辑：A无法给予安全感，总想找强者有人可以兜底』；并以『男人打我他就敢打天下，他打我，就是爱我的』为例。",
         boundary="把亲密关系简化为安全感/强者兜底，是个人解释；例句涉及暴力关系，不能被当作正常恋爱标准。",
         importance=3, tags=["两性", "依恋", "手写笔记"], citations=[(H1, "第3页")]),

    card("claim-women-nature-strong", "claim", "女人的天性慕强",
         "讲者称女人的天性是慕强，潜意识里渴望被爱（原文亦似写作『缺爱』），却以为自己客观；并将此称为『非安全人格』。",
         body="原文：『女人的天性→慕强→潜意识被爱/缺爱，以为自己客观』；『（非安全人格）』；并与『找强者兜底』相连。",
         boundary="性别本质主义表述，带有刻板印象；不同个体的差异远大于此类概括，未核实。",
         importance=3, tags=["两性", "性别", "手写笔记"], citations=[(H1, "第1页")]),

    card("claim-mating-anxious-test", "claim", "焦虑型依恋会测试伴侣、断崖式分手",
         "讲者认为焦虑型依恋的女性会不断、不特定地测试男友，喜欢断崖式分手，也喜欢争论对错。",
         body="原文：『焦虑型依恋，女性不断不特定测试男友 喜欢断崖式分手』；『喜欢争论对错必须争出 不想 solve problem 想着谁错』。",
         boundary="依恋类型是心理学概念，但不能据此给女性整体贴标签；原文为个人观察，未核实。",
         importance=3, tags=["两性", "依恋", "手写笔记"], citations=[(H1, "第3页")]),

    card("claim-paranoia-performance", "claim", "偏执型表演会把原生家庭角色带进关系",
         "讲者称偏执（被害妄想）是巨婴的核心，会通过『偏执型表演』把原生家庭的角色带进关系；表现为进入陌生环境自认中心、疯狂找弱点并攻击别人。",
         body="原文：『偏执型表演——一般妈妈是原来家庭老大 爸爸是最小』；『进入陌生环境会觉得自己是世界的中心』；『疯狂找弱点→疯狂攻击别人』；并提到『卖惨』。",
         boundary="『偏执型表演』不是正式诊断术语；相关归因未核实，带有个人偏见。",
         importance=3, tags=["人格", "偏执", "手写笔记"], citations=[(H1, "第1页"), (H1, "第3页")]),

    # ================= 模仿、玩具与领地 =================
    card("practice-self-audit", "practice", "审视自己：环境、生态圈与自身条件",
         "讲者提出审视自己要看三项：环境条件、自身生态圈、自身条件。",
         body="原文：『如何审视自己：环境条件、自身生态圈、自身条件』。",
         boundary="个人方法，未给出具体评估标准。",
         importance=2, tags=["自我审视", "手写笔记"], citations=[(H1, "第7页")]),

    card("claim-childhood-yy-addiction", "claim", "人最疯狂的东西是从小下意识输入的",
         "讲者认为人最疯狂的东西是从小下意识输入的（唯心）；从小过度 YY 长大会成瘾，并为此消费。",
         body="原文：『人最疯狂的东西是从小下意识输入的（唯心）』『从小过度YY长大会成瘾为此消费 小玩躲猫猫 大玩剧本杀 鬼屋、密室』。",
         boundary="『唯心』为讲者用语；把成瘾归因于童年想象是个人观点，未核实。",
         importance=3, tags=["成长", "消费", "手写笔记"], citations=[(H1, "第7页")]),

    card("claim-gender-imitation", "claim", "男性投射外部世界，女性投射自己",
         "讲者认为男性通过卡通/玩具投射外部世界，女性通过芭比投射自己；长大后女性打扮、整容，男性买豪车、豪宅。",
         body="原文：『男：卡通投射外部世界』『女：芭比……自己』『女长大打扮自己甚至为此整容』『男长大买豪车买豪宅』。",
         boundary="性别刻板印象；消费行为不能只按性别解释。",
         importance=3, tags=["成长", "性别", "手写笔记"], citations=[(H1, "第7页")]),

    card("claim-toy-territory", "claim", "玩具、领地意识与重新觉得好玩",
         "讲者认为你玩久的玩具会失去新鲜感；当另一个人想玩、想要时，你又觉得好玩了——这是领地意识。",
         body="原文：『你玩久的玩具没有新鲜感了这时候有另一个人想玩想要你又觉得好玩了——领地意识』。",
         boundary="个人观察；可用于理解占有欲与稀缺感，但不是普遍规律。",
         importance=2, tags=["领地", "玩具", "手写笔记"], citations=[(H1, "第7页")]),

    card("claim-forced-sharing", "claim", "被要求谦让分享，会塑造老实人的起点",
         "讲者认为被父母制止、要求谦让分享，导致大部分人没有被激发；这是『妈、老实人的起点，也是分享起点』。",
         body="原文：『被父母制止玩要谦让分享导致大部分没有被激发 导致妈、老实人的起点，也是分享起点』。",
         boundary="字迹略有不清；观点未核实，不能据此否定分享教育。",
         importance=2, tags=["童年", "分享", "手写笔记"], citations=[(H1, "第7页")]),

    card("claim-concrete-abstraction-boundary", "claim", "具象有领地，非具要敲定边界",
         "讲者用『具象/非具』区分：面对常规具象有领地，面对常规非具要敲定边界（如女友不外借、秀恩爱、『老师』分享一起）。",
         body="原文：『具象 女：拍照，美女会发 男：朋友圈一般不发→非具』；『人在面对常规具象有领地，人在面对常规非具要敲定容（女友不外借）（秀恩爱、“老师”分享一起）』；『现实跟动画一样就发了』。",
         boundary="『具象/非具』为讲者自创分类，含义不完全稳定；例句涉及私人关系，需谨慎理解。",
         importance=2, tags=["具象", "边界", "手写笔记"], citations=[(H1, "第7页")]),

    # ================= 强弱、两性与边界 =================
    card("claim-strength-imbalance", "claim", "强弱交集：强吃亏、弱获益",
         "讲者认为强弱交集中，强者容易吃亏、弱者获益；若弱方在强者 give 好处后得不到继续供给，就会转头反目，像农夫与蛇。",
         body="原文：『强弱交集 强吃亏』『弱获益；若弱方在强 give 好处后不继续，就会转头反目（农夫与蛇）』；『So every relationship need 强弱平衡』。",
         boundary="个人观察，带有强者本位视角；并非所有强弱关系都如此，未核实。",
         importance=3, tags=["强弱", "关系", "手写笔记"], citations=[(H1, "第4页")]),

    card("claim-strength-balance", "claim", "关系需要强弱平衡与互惠",
         "讲者认为每段关系都需要强弱平衡，双方才能形成互惠互利；相差过大时，弱方想通过强方提升，但自身实力与欲望不匹配，久而久之会产生纠纷。",
         body="原文：『When 双方相差过大时弱方会想通过强方让自己提升 但自身实力与欲望不匹配久就无法形成良性互动就会产生纠纷』。",
         boundary="把关系理解为强弱交换，是一种个人模型；不同关系中的权力、情感与资源不能仅用强弱解释。",
         importance=3, tags=["强弱", "互惠", "手写笔记"], citations=[(H1, "第4页")]),

    card("claim-kindness-evokes-evil", "claim", "对上位者无私可能激发对方的恶",
         "讲者认为在更『low』的人群中，你的善良、无私很容易激发对方的『恶』。",
         body="原文：『more low 的人群 你的善良、无私很容易激发对方的“恶”』；其后说『人际关系建立自我框架和标准上的』。",
         boundary="以阶层划分人群并作道德判断，是讲者的刻板观察，缺乏依据；不应据此歧视或对立。",
         importance=2, tags=["强弱", "人性", "手写笔记"], citations=[(H1, "第4页")]),

    card("claim-human-nature-selfish", "claim", "人际关系要建立在自我框架上，不要道德期待",
         "讲者认为人际关系应建立在自我框架和标准上，不要对别人有道德期待，因为人性皆自私。",
         body="原文：『不要对别人有道德期待 人性皆自私』；并称向上社交要保持真实。",
         boundary="对人性的整体判断是个人观点；『人性皆自私』不可作为普遍事实。",
         importance=3, tags=["人性", "边界", "手写笔记"], citations=[(H1, "第4页")]),

    card("claim-two-rules", "claim", "世界有两套运行法则",
         "讲者认为世界有两套运行法则：表面上是公平正义，底层却以利益驱动。",
         body="原文：『世界有二套运行法则：表面公平正义 / 底层以利益驱动』；与『强者不孤独、圈层不匹配才孤独』等社会观察并列。",
         boundary="这是讲者的批判性概括，不是可验证的社会科学结论；现实制度与动机远比二分法复杂。",
         importance=4, tags=["社会规则", "利益", "手写笔记"], citations=[(H1, "第4页")]),

    card("claim-upward-social", "claim", "向上社交要保持真实，提问要具体",
         "讲者建议向上社交保持真实；向上提问要具体，宏大提问会让别人不耐烦，甚至觉得你是 SB。",
         body="原文：『向上提问要具体问题 宏大提问别人会不耐烦觉得你是SB』『向上社交保持真实』；『现实中强者并不孤独 圈层不匹配的人才会孤独』。",
         boundary="个人经验与建议；具体提问更好沟通，但『别人觉得你是SB』是粗俗化表达，未核实。",
         importance=2, tags=["社交", "圈层", "手写笔记"], citations=[(H1, "第2页"), (H1, "第4页")]),

    card("claim-avoid-emotional-crowd", "claim", "避开情绪化人群，不与底层对抗",
         "讲者建议碰到情绪化人群要避之，不要与底层产生对抗，并举例路怒、恶意、外卖员等；他还称越底层的人情绪化越严重。",
         body="原文：『碰到情绪化人群避之 不要与底层产生对抗 路怒、恶意、外卖员等』『越是底层的人情绪化越严重』。",
         boundary="以阶层判断情绪化程度是刻板印象，带有歧视色彩；不能作为对任何群体的概括。",
         importance=2, tags=["社交", "阶层", "手写笔记"], citations=[(H1, "第2页")]),

    card("claim-relationship-choice", "claim", "两性关系只选择你所需",
         "讲者认为两性关系只选择你所需的；成家立业才有资格谈对错；不要用个人角度代表普罗大众，要把握人与人之间的分寸与尺度。",
         body="原文：『两性关系只选择你找你所需 成家立业才有资格谈对』『不要用个人角度代表普罗大众 把握人与人之间的分寸与尺度』。",
         boundary="个人建议；『成家立业才有资格』是规范性判断，不具普遍约束力。",
         importance=2, tags=["两性", "分寸", "手写笔记"], citations=[(H1, "第2页")]),

    # ================= 父母、孝顺与代际 =================
    card("claim-filial-piety-kidnapping", "claim", "愚孝是痛苦根源，孝顺被道德绑架",
         "讲者认为愚孝是大部分人痛苦的根源；只有做到某些条件才算孝顺，是一种道德绑架。",
         body="原文：『愚孝大部分人痛苦的根源 只有你做到△才是孝顺（道德绑架）』。",
         boundary="个人观点；孝道与家庭责任有文化差异，不能一概而论。",
         importance=3, tags=["父母", "孝顺", "手写笔记"], citations=[(H1, "第5页")]),

    card("claim-filial-faith-control", "claim", "孝顺是信仰，父母用『为你好』进行控制",
         "讲者把孝顺视为信仰与特定行为：父母向你展示，并以『我怎么做是为你好的』进行正向信仰控制。",
         body="原文：『孝顺—信仰—特定行为』；『父母 展示→你；展示风险：我怎么做是为你好的（正向信仰控制）』。",
         boundary="『信仰控制』是讲者的描述，不是正式心理学术语；家庭关系应具体分析。",
         importance=3, tags=["父母", "孝顺", "手写笔记"], citations=[(H1, "第5页")]),

    card("claim-parents-for-children", "claim", "父母一切为了孩子，是基因本能",
         "讲者认为父母一切为了孩子，基因本能是为了物种存续；一旦得知自身的基因能留下，就愿意为之牺牲。",
         body="原文：『父母一切为了孩子（基因本能为了物种存续 但得知自身的基因能留下就为之牺牲）☆』。",
         boundary="用基因本能解释父母行为是还原论式说法，不能涵盖所有家庭；未核实。",
         importance=3, tags=["父母", "代际", "手写笔记"], citations=[(H1, "第6页")]),

    card("claim-parents-unaware", "claim", "许多父母不知道为什么这样做，导致母婴产品昂贵",
         "讲者称许多父母不知道为什么要这样做，这种本能也被商业利用，导致母婴产品昂贵。",
         body="原文：『but many persons 不知道为什么要这样做 导致母婴产品昂贵』。",
         boundary="个人观察；母婴产品价格受多重因素影响，不能简单归因于父母本能。",
         importance=2, tags=["父母", "消费", "手写笔记"], citations=[(H1, "第6页")]),

    card("claim-children-spend-parents", "claim", "孩子给父母花钱看似违背其实不违背",
         "讲者认为孩子给父母花钱看似违背（基因延续利益），其实不违背；因为父母的存在证明你的青春。",
         body="原文：『孩子给父母花钱看似违背其实不违背 父母的存在证明你的青春』。",
         boundary="个人解释，未经验证；代际支出与情感关系复杂。",
         importance=2, tags=["父母", "代际", "手写笔记"], citations=[(H1, "第6页")]),

    card("claim-aging-parents-proof", "claim", "父母老去，证明你也老，但你还想证明自己是孩子",
         "讲者认为父母老去接近死亡，说明你也老了；但你还想 prove you are kid，于是修正该行为，且不计成本。",
         body="原文：『父母老接近死亡说明你也老 但你还想 prove you are kid 从而进行修正该行为也是不计成本的』。",
         boundary="个人观察/心理学式解读，未核实；每个家庭的代际关系不同。",
         importance=2, tags=["父母", "衰老", "手写笔记"], citations=[(H1, "第6页")]),

    # ================= 恐惧、信仰与消费 =================
    card("claim-herd-benefit", "claim", "羊群效应：集体行为可从集体中获利",
         "讲者认为羊群效应的本质是：集体行为导致的灾难不会落到个人头上，却可以从集体中获利；在商业中就是限量、定制、艺术品。",
         body="原文：『羊群效应：本质集体行为导致的灾难不会落到个人头上 却可以从集体中获利（自私的走己占点）→ in 商业中就是 限量、定制、艺术品』。",
         boundary="对羊群效应的解释是个人化的；群体行为研究更复杂，未核实。",
         importance=3, tags=["羊群效应", "商业", "手写笔记"], citations=[(H1, "第5页")]),

    card("claim-money-and-fear", "claim", "钱可以买到一切，但不是万能",
         "讲者说钱可以买到一切，但不是万能的；没钱买不到房子；非具/具象的钱被用来控制恐惧。",
         body="原文：『钱可以买到一切，钱不是万能的』『没钱买不到房子 非具的 具象的$用来控制恐惧』。",
         boundary="个人观点；『钱控制恐惧』是讲者的解释框架，未经验证。",
         importance=3, tags=["金钱", "恐惧", "手写笔记"], citations=[(H1, "第5页")]),

    card("claim-consumption-promises", "claim", "男性以为有钱有一切，女性以为化妆品能青春永驻",
         "讲者认为男性以为有钱就有一切，女性以为用了化妆品就能青春永驻；两者都是用具象之物控制对非具的恐惧。",
         body="原文：『男以为有钱有一切 女以为用了化妆品就能青春永驻』『by 具来未控制对非具的恐惧』。",
         boundary="性别刻板印象与消费批判，未核实；不能代表所有消费者。",
         importance=3, tags=["消费", "性别", "手写笔记"], citations=[(H1, "第5页")]),

    card("claim-being-harvested", "claim", "许多人被推着走，以为获得，其实被收割",
         "讲者认为许多人被推着走、停不下来，以为获得 happy，其实被收割了。",
         body="原文：『许多人被推着走 停不下来 以为获得 happy 其实被收割了』。",
         boundary="个人观察；『被收割』是批判性隐喻，未给出具体机制与数据。",
         importance=3, tags=["消费", "收割", "手写笔记"], citations=[(H1, "第5页")]),

    card("claim-ceremony-objects", "claim", "物品与信仰：彩礼、古董车、钻石与古玩",
         "讲者把彩礼取老婆、改装古董车视为『物品』，把钻石爱情名义、玩古玩视为『信仰』，并称这些消费常被当作占有或意义。",
         body="原文：『物品：彩礼取老婆 改装古董车；信仰：钻石爱情名义 玩古玩』。",
         boundary="个人分类；婚嫁、收藏与消费的意义多样，不能一概而论。",
         importance=2, tags=["消费", "信仰", "手写笔记"], citations=[(H1, "第5页")]),

    card("claim-harvested-believers", "claim", "被收割者与信仰者处于无脑状态",
         "讲者用『掠夺』形容性张力/崇拜的经济学：被收割者和信仰者处于一种无脑状态，并举例 A 股、渣男渣女。",
         body="原文：『雄性特征、性张力获取爱情 本质造崇拜（信仰）；成本接近于0，风险为0；掠夺：被收割者和信仰者处于一种无脑状态、A股、渣男渣女』。",
         boundary="粗俗、以偏概全的表述；股市和亲密关系都不能用『无脑』一概而论；不构成投资或情感建议。",
         importance=3, tags=["崇拜", "收割", "手写笔记"], citations=[(H1, "第6页")]),

    card("claim-directed-display", "claim", "性张力与定向展示",
         "讲者把性张力视为获取爱情与制造崇拜的手段，认为其成本接近 0、风险为 0，并举例说明男女的定向展示。",
         body="原文：『定向展示←→man 我要18cm、2h、吴彦祖；woman 要大[?]cup 粉妹妹』。『18cm/2h』等为粗俗化举例，具体数字与用词未核实。",
         boundary="粗俗化、性别刻板的两性描述；不代表所有男性/女性，也不构成情感建议。",
         importance=2, tags=["两性", "崇拜", "手写笔记"], citations=[(H1, "第6页")]),

    # ================= 祭祀、恐惧与信仰 =================
    card("claim-ancient-sacrifice-fear", "claim", "古代祭祀本质是对未知的恐惧",
         "讲者认为古代祭祀带有集体性/群体性，本质上是对未知的恐惧。",
         body="原文：『带有集体性（群体性）』『古代祭祀本质是对未知的恐惧』。",
         boundary="对祭祀起源的解释是个人观点；人类学、宗教学有多种解释。",
         importance=3, tags=["祭祀", "恐惧", "手写笔记"], citations=[(H1, "第5页")]),

    card("claim-fear-to-belief", "claim", "恐惧使人屈服，并创造信仰",
         "讲者认为恐惧通过情绪使人屈服、顺人性，进而让人想成为恐惧本身，最终创造信仰。",
         body="原文：『by 恐惧→impact 情绪→使人屈服 顺人性→want to become 恐惧本身』『创造信仰』。",
         boundary="个人化的心理机制假说，未核实。",
         importance=3, tags=["恐惧", "信仰", "手写笔记"], citations=[(H1, "第5页")]),

    card("claim-concrete-abstract-fear", "claim", "人面对具象超越形成的非具会产生恐惧",
         "讲者认为人面对具象超越形成的『非具』会产生恐惧；过程未知、结果已知时，这种恐惧尤其明显。",
         body="原文：『人面对具象超越形成的非具会产生恐惧』『过程未知结果已知』。",
         boundary="概念含义不完全稳定；属于讲者的个人表达。",
         importance=2, tags=["具象", "恐惧", "手写笔记"], citations=[(H1, "第5页")]),

    card("claim-fear-threats", "claim", "恐惧来自对未知、婚姻与上司的威胁",
         "讲者举例：『你再不结婚就晚了』『你不好好读书就找不到好工作』『面对上司恐惧』，以此说明恐惧如何被制造。",
         body="原文：『你在不结婚就晚了，你不好好读书就找不到好工作……』『面对上司恐惧』。",
         boundary="个人观察；这些说法是常见社会压力，不能据此否定婚姻/教育的价值。",
         importance=2, tags=["恐惧", "社会压力", "手写笔记"], citations=[(H1, "第5页")]),
]

EDGES = [
    ("term-giant-baby", "claim-native-family-pattern", "related", "巨婴与原生家庭"),
    ("claim-native-family-pattern", "claim-paranoia-performance", "related", ""),
    ("claim-attack-anxiety-control", "term-giant-baby", "related", ""),
    ("claim-love-brain-emotional", "claim-mating-anxious-test", "related", ""),
    ("claim-women-nature-strong", "claim-mating-anxious-test", "related", ""),
    ("claim-women-nature-strong", "claim-love-brain-emotional", "related", ""),
    ("claim-strength-imbalance", "claim-strength-balance", "related", ""),
    ("claim-strength-balance", "claim-relationship-choice", "related", ""),
    ("claim-kindness-evokes-evil", "claim-human-nature-selfish", "related", ""),
    ("claim-human-nature-selfish", "claim-two-rules", "related", ""),
    ("claim-upward-social", "claim-two-rules", "related", ""),
    ("claim-avoid-emotional-crowd", "claim-strength-imbalance", "related", ""),
    ("claim-filial-piety-kidnapping", "claim-filial-faith-control", "related", ""),
    ("claim-filial-piety-kidnapping", "claim-anti-moral-kidnapping", "related", "对道德绑架的批评"),
    ("claim-parents-for-children", "claim-parents-unaware", "related", ""),
    ("claim-children-spend-parents", "claim-aging-parents-proof", "related", ""),
    ("claim-childhood-yy-addiction", "claim-gender-imitation", "related", ""),
    ("claim-gender-imitation", "claim-toy-territory", "related", ""),
    ("claim-toy-territory", "claim-forced-sharing", "related", ""),
    ("claim-concrete-abstraction-boundary", "claim-concrete-abstract-fear", "related", ""),
    ("claim-concrete-abstraction-boundary", "claim-consumption-promises", "related", ""),
    ("claim-herd-benefit", "claim-harvested-believers", "related", ""),
    ("claim-harvested-believers", "claim-directed-display", "related", ""),
    ("claim-money-and-fear", "claim-consumption-promises", "related", ""),
    ("claim-being-harvested", "claim-harvested-believers", "related", ""),
    ("claim-ceremony-objects", "claim-consumption-promises", "related", ""),
    ("claim-ancient-sacrifice-fear", "claim-fear-to-belief", "related", ""),
    ("claim-ancient-sacrifice-fear", "practice-worship-any-deity", "related", "祭祀与拜神"),
    ("claim-fear-to-belief", "claim-fear-threats", "related", ""),
    ("claim-filial-faith-control", "claim-fear-to-belief", "related", "信仰控制与恐惧"),
]
