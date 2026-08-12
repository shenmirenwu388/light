# 梁文锋投资人内部会议实录 — 共享术语词典

> 本词典统一五个交付 Skills 使用的核心概念。内容来自未经本人确认的公开录音整理稿，术语定义表示“该实录中的特定用法”，不是事实或行业标准定义。

- id: g01
  term: 愿景
  type: term
  source_chapter: 公司的愿景
  author_definition: |
    “愿景不是挂在墙上的标语，愿景是你怎么做，不是怎么说，就是你怎么实际运行。”
    它不一定成文，而是持续体现在公司做事的方法、对世界的态度，以及开源、定价和资源分配等实际选择中。
  key_distinction: |
    ≠ 使命宣言、品牌口号或一份成文价值观
    ≠ 只要团队口头认同的大方向
    = 能组织成员，并在利益诱惑出现时仍约束实际取舍的共同目标
  why_it_matters: |
    下游 Skill 若把愿景理解成文案，会停留在“写一句使命宣言”。
    讲者的用法要求审查组织做了什么、放弃了什么，以及利益与愿景冲突时选择了什么。
  tags: [term, core-concept, strategy, organization]

- id: g02
  term: 克制
  type: term
  source_chapter: 开源战略 / API 定价逻辑 / 核心利益与组织管理
  author_definition: |
    “对我来讲，克制是一种战略。就在于有时候你可以舍弃一些，来换更多其他的东西。”
    其目标不是少获利本身，而是放弃部分短期份额、用户或产品机会，减少内外阻力并增加做成 AGI 的概率。
  key_distinction: |
    ≠ 消极、防守、缺少野心或无条件让利
    ≠ 不商业化、不赚钱
    = 在确认终局价值足够大后，主动限制当期攫取，以换取凝聚力、合作空间和长期成功概率
  why_it_matters: |
    “开源、低价、不抢用户、不铺产品线”在实录中都是克制的不同表现。
    下游 Skill 必须把克制写成有前提、有交换物的战略选择，不能把它泛化成道德劝善。
  tags: [term, core-concept, strategy, tradeoff]

- id: g03
  term: 合理利润
  type: term
  source_chapter: API 定价逻辑
  author_definition: |
    “一个合理的利润，大概是我们到市场上买一批设备回来，十个月收回成本。”
    该标准覆盖设备、风险和前期投入，使公司能够存续和继续研发，但不按需求缺乏弹性时的利润最大化价格收费。
  key_distinction: |
    ≠ 行业平均利润率或会计口径的最低可接受利润
    ≠ 越低越好、只覆盖边际成本
    = 先设定可持续经营的回本约束，再在需求弹性和社会增益不再明显时停止降价
  why_it_matters: |
    下游定价 Skill 不能机械复制“十个月”或“六倍利润”。
    真正可迁移的是：明确存续回报阈值，同时拒绝仅因用户愿付更多就把价格推到利润最大点。
  tags: [term, core-concept, pricing, boundary-sensitive]

- id: g04
  term: AGI
  type: term
  source_chapter: AGI 技术路线图
  author_definition: |
    AGI 是公司的长期目标。实录把关键门槛描述为：模型不只在完整上下文和明确指令下完成任务，
    还应能像员工一样在长期环境中学习，最终“能够做人类能做的所有事情”，并参与开发自己的下一版本。
  key_distinction: |
    ≠ 某个单次测评超过人类或在限定上下文中完成高难任务
    ≠ 单纯更大的语言模型、CoT 或 Agent
    = 能通过持续学习获得环境上下文、广泛承担人类任务，并进一步走向自我迭代的能力目标
  why_it_matters: |
    AGI 是所有战略取舍的总目标，也是“主线”与“组件”的分类基准。
    下游 Skill 应把它作为讲者的路线假设，而非已经被证明的事实或行业统一定义。
  tags: [term, core-concept, technology, boundary-sensitive]

- id: g05
  term: 阶梯
  type: term
  source_chapter: AGI 技术路线图
  author_definition: |
    “为什么是阶梯呢？因为后面的每一步都是基于前面的基础上的。”
    实录给出的递进关系是语言模型 → CoT → Agent → 持续学习 → 自我迭代 → 具身智能，
    前一步既提高智能上限，也成为开发后一步的工具。
  key_distinction: |
    ≠ 按年份排列的一张功能发布清单
    ≠ 多条彼此独立、同时投入的产品路线
    = 存在能力依赖和复用关系的技术序列，后一步应借力前一步以减少新增工作
  why_it_matters: |
    下游路线图 Skill 需要验证“依赖与复用”，而不只是给事项排序。
    同时，这一具体 AGI 顺序是讲者推测，不能被包装成确定的技术规律。
  tags: [term, core-concept, roadmap, dependency]

- id: g06
  term: 持续学习
  type: term
  source_chapter: AGI 技术路线图
  author_definition: |
    模型像新员工进入公司后用数月熟悉环境一样，在较长时间里积累具体人物、职务、位置和做事方式等上下文，
    从而不需要用户每次都提供“所有的上下文”。讲者将其称为 Agent 之后“看得到的下一个瓶颈”。
  key_distinction: |
    ≠ 一次性的预训练、微调或新增训练数据
    ≠ 仅扩大一次会话的上下文窗口
    = 在长期环境中连续获得、保留并运用经验，使模型逐步适应具体组织和任务
  why_it_matters: |
    这是讲者判断下一代模型是否发生“大突破”的核心判据。
    下游技术判断若不澄清此义，容易把长上下文、记忆检索或常规再训练误称为持续学习。
  tags: [term, core-concept, technology, learning]

- id: g07
  term: 主线
  type: term
  source_chapter: AGI 技术路线图 / 算力差距与人才
  author_definition: |
    “我们只做 AGI 的主线。这就是我刚刚说的这个 GPT、CoT、Agent 等等，就只做主线。”
    主线是能递进提高智能上限、直接推进 AGI 的能力链。
  key_distinction: |
    ≠ 所有与 AI 有关的重要方向
    ≠ 用户需求强、市场规模大或产品体验关键的功能
    = 对目标能力上限有直接因果贡献，并能接入既定技术阶梯的工作
  why_it_matters: |
    这是项目取舍 Skill 的最高优先级分类。
    若把“重要”误等于“主线”，多模态、搜索、视频生成等机会会重新挤占本应聚焦的研究资源。
  tags: [term, core-concept, prioritization, strategy]

- id: g08
  term: 组件
  type: term
  source_chapter: AGI 技术路线图
  author_definition: |
    “对产品来讲，它很重要；对 C 端用户产品来讲，它很重要。但是对智能的上限，它是一个组件，它不是主线本身。”
    实录以多模态和搜索为例：会做、也有产品价值，但不因重要就被视为智能主线。
  key_distinction: |
    ≠ 可有可无的小功能
    ≠ 技术难度低或不值得投入
    = 对产品或能力组合有价值、但不直接决定目标能力上限的配套能力
  why_it_matters: |
    下游 Skill 需要允许团队维护必要组件，同时防止它们自动升级为最高战略优先级。
    “组件”是作用位置的判断，不是对价值高低的贬损。
  tags: [term, prioritization, product, distinction]

- id: g09
  term: 正式
  type: term
  source_chapter: 核心利益与组织管理
  author_definition: |
    “从上到下，就是正式的，我们要集体做一个什么事情，需要全公司的人一起来配合。”
    例如发布模型时进行统一分工；讲者希望正式工作不要占员工全部时间的一半以上。
  key_distinction: |
    ≠ 员工有合同、有负责人或被公司认可的全部工作
    ≠ 比自由探索更有价值、更专业的工作
    = 围绕共同交付目标，自上而下协调、分工和占用共享资源的项目
  why_it_matters: |
    双轨研究组织 Skill 会用“正式”计算时间配额。
    若沿用日常含义，自下而上的探索会被误判为非工作，从而失去制度性时间保障。
  tags: [term, organization, research, time-allocation]

- id: g10
  term: 摸奖
  type: term
  source_chapter: 研发资源分配与数据标注
  author_definition: |
    “门槛很低，谁都可以去摸，但是谁能摸出什么来，这个可能我也不知道是看天赋还是看什么。”
    它指尚未解决、结果高度不确定，但只需想法和少量算力，因此可由许多人分别尝试的研究问题。
  key_distinction: |
    ≠ 没有方向的碰运气或高成本反复试错
    ≠ 被立项、持续配备专人和大量算力的正式项目
    = 单次下行有限、参与门槛低、潜在上行高的分散式研究期权
  why_it_matters: |
    下游探索组合 Skill 要靠低单次成本和广泛独立尝试来控制风险。
    若忽略资源前提，“摸奖”会退化成浪费预算；若过早正式立项，又会破坏其组合优势。
  tags: [term, core-concept, research, experimentation]

- id: g11
  term: 核心利益
  type: term
  source_chapter: 核心利益与组织管理
  author_definition: |
    “我们最大的核心利益是要保持团队的稳定性……甚至可以认为是唯一的核心利益。”
    它指组织不能用其他收益交换、失去后会直接危及长期目标的条件；在 DeepSeek 的自我判断中是关键团队不散。
  key_distinction: |
    ≠ 公司所有重要利益的集合
    ≠ 收入、用户、市场份额或任何当期机会
    = 经排他性取舍后留下的不可退让约束，其他利益必要时都可让步
  why_it_matters: |
    下游 Skill 必须迫使团队找出真正不可交换的一项或极少数资产。
    如果把所有重要事项都叫核心利益，“克制”就没有可执行边界，也无法判断何时应当拒绝让步。
  tags: [term, core-concept, organization, constraint]

- id: g12
  term: 资源
  type: term
  source_chapter: 算力差距与人才
  author_definition: |
    实录所说的中美 AI “资源”主要指可用算力以及由算力带来的实验机会，而不是泛指资金或人员。
    “人才不是瓶颈，资源是最大的瓶颈。资源首先影响到人才培养，因为算力少，我们能做的实验机会比较少。”
  key_distinction: |
    ≠ 把人才、资金、时间和设备笼统相加的资源总量
    ≠ 账面融资额本身
    = 能实际转化为训练规模和重复实验机会的可用算力，并包含其对人才成长的连锁作用
  why_it_matters: |
    下游瓶颈诊断 Skill 若停在“缺人才”或“缺钱”，会把派生差距误作根因。
    讲者的分析要求继续追问资金能否及时转成卡、卡能否支持充分实验；这一判断仍需结合具体组织验证。
  tags: [term, core-concept, resources, root-cause]

- id: g13
  term: 成本壁垒
  type: term
  source_chapter: 开源战略 / 行业终局与未来展望
  author_definition: |
    即使公开同一模型，“并不是我开源了，他就能够轻易地做到跟我一样的部署成本”。
    壁垒来自架构、编译器、部署、运营和组织效率的组合，使同样质量的服务能以更低成本交付。
  key_distinction: |
    ≠ 依靠代码、权重或原理保密形成的信息壁垒
    ≠ 单次采购价格更低或简单压缩利润
    = 原理可知、结果可见，但竞争者仍难以组织和复制的系统执行效率
  why_it_matters: |
    这是“开源与商业化不冲突”的关键条件。
    下游 Skill 必须验证开放后仍存在可持续的执行成本差，而不能仅凭开源意愿断言商业模式成立。
  tags: [term, core-concept, open-source, economics]

- id: g14
  term: 时间
  type: term
  source_chapter: 行业终局与未来展望
  author_definition: |
    大模型终局差异中的“时间”是达到同等能力或交付同等服务的先后速度：
    “你早几个月、晚几个月，它就不一样了。”
  key_distinction: |
    ≠ 员工工时或项目持续时长
    ≠ 能力优势可以永久维持
    = 在能力趋于收敛时，领先者比竞争者更早抵达同一水平所拥有的暂时窗口
  why_it_matters: |
    下游竞争分析应把领先幅度和领先窗口分开。
    某家模型当前更强，未必构成长期护城河；真正要评估的是领先能维持多久以及能否在窗口内形成价值。
  tags: [term, competition, timing, distinction]
