- id: f01
  title: 愿景—行动一致性检验
  type: framework
  source_chapter: 公司的愿景
  source_quote: |
    "愿景不是挂在墙上的标语，愿景是你怎么做，不是怎么说，就是你怎么实际运行。"
  summary: |
    判断组织愿景是否真实时，不检查口号，而检查资源分配、定价、开放程度和主动放弃的机会。
    将每项重大行动与声称的愿景逐一对照；若行动长期背离愿景，就应以行动所揭示的目标为准。
  tags: [vision, alignment, decision-audit]

- id: f02
  title: 有限利益换成功概率
  type: framework
  source_chapter: 开源战略
  source_quote: |
    "你需要有一套机制来确保你自己能够获得的利益是有限的，那么你才有可能做成。需要克制，我觉得是需要克制。"
  summary: |
    面对规模巨大、无法独占且利益相关者众多的市场，先判断争夺更多份额是否会增加阻力。
    若会，则主动限定自身价值捕获，以生态支持、组织凝聚和更低竞争阻力换取目标达成概率。
  tags: [restraint, strategy, value-capture]

- id: f03
  title: 开源—成本壁垒检验
  type: framework
  source_chapter: 开源战略
  source_quote: |
    "并不是我开源了，他就能够轻易地做到跟我一样的部署成本。这里边还是有很多工作要做的。"
  summary: |
    评估开放是否损害商业模式时，把优势拆成可复制的信息与难复制的执行能力。
    若核心优势来自架构、编译器、部署和运营效率，开放知识仍可保留成本壁垒，并以服务便利性持续收费。
  tags: [open-source, moat, cost]

- id: f04
  title: 存续约束—需求弹性定价
  type: framework
  source_chapter: API 定价逻辑
  source_quote: |
    "我们API定价觉得一个合理的利润，大概是我们到市场上买一批设备回来，十个月收回成本，我觉得这是一个合理的利润。"
  summary: |
    定价先设定覆盖设备、风险和研发投入的回本约束，再观察价格变化是否显著增加使用量与社会价值。
    达到存续要求且继续降价缺乏需求弹性时停止降价，而不是以利润最大化作为唯一目标。
  tags: [pricing, demand-elasticity, sustainability]

- id: f05
  title: 技术能力阶梯路线图
  type: framework
  source_chapter: AGI 技术路线图
  source_quote: |
    "为什么是阶梯呢？因为后面的每一步都是基于前面的基础上的。Agent要用到CoT，然后CoT也要用到前面的阶梯，前面的阶梯就是语言模型。"
  summary: |
    规划复杂技术目标时，把路线拆成前后依赖的能力阶梯，并要求每一步成为下一步的工具。
    优先突破当前最近的能力上限，避免同时铺开不能复用、还会重复消耗人力的远端方向。
  tags: [roadmap, dependency, capability-stack]

- id: f06
  title: 上下文缺口定位法
  type: framework
  source_chapter: AGI 技术路线图
  source_quote: |
    "你得给AI所有的上下文。那么在这种情况下，AI是能做的，但是你不可能给他所有的上下文，也不现实。"
  summary: |
    当系统在封闭任务中能力很强、在真实环境中却不能替代人时，先检查缺失的是任务能力还是长期上下文。
    若瓶颈来自无法积累组织知识与环境经验，应把持续学习列为下一层问题，而非继续堆叠一次性指令。
  tags: [bottleneck, context, continuous-learning]

- id: f07
  title: 主线—组件分层判断
  type: framework
  source_chapter: AGI 技术路线图
  source_quote: |
    "对产品来讲，它很重要；对C端用户产品来讲，它很重要。但是对智能的上限，它是一个组件，它不是主线本身。"
  summary: |
    评估新方向时，分别判断它是否提高核心能力上限、是否只是改善产品体验。
    提高上限者进入战略主线；体验重要但不改变上限者作为组件安排，避免“重要”被误解为“最高优先级”。
  tags: [prioritization, core-path, component]

- id: f08
  title: 西瓜—芝麻机会筛选
  type: framework
  source_chapter: 核心利益与组织管理
  source_quote: |
    "我不应该什么芝麻都抢了。当然，可能这个芝麻比较大，但我觉得后面的AI可能前面都不算大。"
  summary: |
    面对当期可兑现机会时，将其收益与长期主线的潜在价值、注意力成本进行比较。
    可低成本保留的机会顺手承接，但不得停下主线或投入重兵；用机会成本而非眼前规模决定优先级。
  tags: [opportunity-cost, focus, prioritization]

- id: f09
  title: 唯一不可交换利益识别
  type: framework
  source_chapter: 核心利益与组织管理
  source_quote: |
    "对我们来讲，只有一个核心利益，只有一个没法退让的：我们必须要保持团队的稳定性。"
  summary: |
    在资源、收入、用户、合作与组织资产中，识别哪一项一旦失去会使长期目标不可恢复。
    将其定义为不可交换的核心利益，其他利益则允许为它和终极目标让步，从而简化复杂谈判和资源取舍。
  tags: [core-interest, tradeoff, resilience]

- id: f10
  title: 自上而下—自下而上双轨组织
  type: framework
  source_chapter: 核心利益与组织管理
  source_quote: |
    "我们的管理其实是两条线：一条线是从上到下，一条是从下到上。"
  summary: |
    将研究组织的时间分成两轨：共同发布等确定目标采用自上而下分工，未知问题由个人自下而上探索。
    通过限制正式任务占比，既保留协作交付能力，也避免探索时间被排满。
  tags: [organization, exploration, execution]

- id: f11
  title: 低资源摸奖组合
  type: framework
  source_chapter: 研发资源分配与数据标注
  source_quote: |
    "所以我们叫这个叫"摸奖"。门槛很低，谁都可以去摸，但是谁能摸出什么来，这个可能我也不知道是看天赋还是看什么。"
  summary: |
    对高不确定但单次成本很低的研究问题，不按正式项目集中配置团队和算力，而让多人并行保留小额尝试。
    组织负责确认问题重要、提供讨论空间和低门槛试验条件，以大量独立期权换取少数突破。
  tags: [research-portfolio, optionality, experimentation]

- id: f12
  title: 表层差距—底层瓶颈溯源
  type: framework
  source_chapter: 算力差距与人才
  source_quote: |
    "所以，我觉得这里核心问题是算力，并不在人。不是因为中国没有优秀的人，所以我们落后，应该是因为我们没有算力，所以才落后。"
  summary: |
    解释能力差距时，不把可见的人才或成果差距直接当作根因，而沿着实验次数、训练机会和人才培养条件向下追溯。
    找到同时限制研究产出与人才成长的共同资源瓶颈，再决定投资人才、工具还是基础设施。
  tags: [root-cause, resource-bottleneck, capability]

- id: f13
  title: 技术快速变化期的战略折旧评估
  type: framework
  source_chapter: 行业终局与未来展望
  source_quote: |
    "你这个产品，如果说你在前面，或者我们现在这个阶段，去花很多时间做商业化考虑、商业化路径，产品线它生命周期很短。"
  summary: |
    决定是否扩张产品线时，比较商业方案的开发周期与底层技术范式的变化速度。
    若方案完成前其前提就可能失效，应减少复杂商业设计，优先推进能改变下一阶段机会集合的核心技术。
  tags: [timing, commercialization, strategic-depreciation]

- id: f14
  title: 成本—时间—体验终局拆解
  type: framework
  source_chapter: 行业终局与未来展望
  source_quote: |
    "最终的差距应该是三方面：一方面成本，一方面时间，一方面用户体验。除此以外，可能是没有什么差距的。"
  summary: |
    分析能力趋同的技术市场时，将长期竞争差异拆为单位成本、能力到达时间和用户体验。
    分别评估可持续壁垒，并优先处理成本与时间这两个更底层变量，避免把短期能力领先误判为永久垄断。
  tags: [competition, cost, time-to-market, user-experience]

- id: f15
  title: 自制—采购收益比较
  type: framework
  source_chapter: 国产算力替代
  source_quote: |
    "发电设备可以是别人造的，只要它的价格合理，你为什么要自己造？所以，我希望不用去做芯片。"
  summary: |
    决定是否向上游垂直整合时，先判断外部供给是否能以合理价格满足核心任务，再计算自制的额外收益。
    若自制没有形成足够大的战略收益，就采购并聚焦自身主线；只有供应、价格或能力约束不可接受时才进入上游。
  tags: [make-or-buy, vertical-integration, focus]
