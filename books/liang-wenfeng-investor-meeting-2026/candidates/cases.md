- id: c01
  title: 从成立之初就以非商业最大化目标聚合团队
  type: case
  source_chapter: 公司的愿景
  source_quote: |
    “最开始的几十个人完全没有这么想过。如果他这么想，他就不会来……我们出发的初衷、我们的愿景，不是按照一个商业利益最大化的方式来做的。”
  summary: |
    DeepSeek 创始团队在公司成立初期没有以上市或收益最大化为共同目标，而是以“做对人类有用的事”吸引和组织最早的几十人，并把该取向延续到后续经营选择。
  bound_to:
    - 愿景—行动一致性审计
    - 愿景驱动的组织凝聚
  outcome: |
    该愿景成为开源、低价和弱 KPI 组织方式的共同解释框架，并维持至会议时点。
  tags: [case, founding, vision, organization]

- id: c02
  title: 开放与自部署完全相同的模型
  type: case
  source_chapter: 开源战略
  source_quote: |
    “我们给的开源模型，跟我们自己部署的模型是不是一样？是一样的……我们去年一整年，在C端我基本就是开源了，然后C端的服务没有看到冲突。”
  summary: |
    DeepSeek 没有采用“开源弱版、托管强版”的常见做法，而是公开与自营服务相同的模型，以实际开放程度检验开源愿景与商业模式能否共存。
  bound_to:
    - 开源商业模式检验
    - 愿景—行动一致性审计
  outcome: |
    讲者称持续一年的 C 端实践中未观察到开源与自营服务的冲突，用户仍较多且稳定。
  tags: [case, open-source, business-model, validation]

- id: c03
  title: 用部署效率守住开源后的成本壁垒
  type: case
  source_chapter: 开源战略
  source_quote: |
    “并不是我开源了，他就能够轻易地做到跟我一样的部署成本……他要用起来，还要成本做得很低，也很难很难。”
  summary: |
    DeepSeek 将护城河从模型信息封锁转向架构、部署和成本控制能力；即使模型公开，第三方仍需完成大量工程优化才能达到同等服务成本。
  bound_to:
    - 开源商业模式检验
    - 成本壁垒构建
  outcome: |
    讲者称按十个月设备回本定价后，独立部署的第三方仍难以盈利，因而开源没有明显损害 API 收入。
  tags: [case, deployment, cost, moat]

- id: c04
  title: DDCP 高定价后主动降至四分之一
  type: case
  source_chapter: API 定价逻辑
  source_quote: |
    “一开始我们担心需求太多，所以一开始把价格定得比较高……后来我把价格又降下来了，降到四分之一，大家就很开心。”
  summary: |
    团队早期因担心需求过载而高价发布 DDCP，随后主动把价格降到原来的四分之一，使价格回到“用户普遍用得起、公司仍有合理利润”的区间。
  bound_to:
    - 合理利润定价
    - 愿景—行动一致性审计
    - 克制型战略
  outcome: |
    降价后公司群内多人欢呼，讲者将其视为愿景共识和团队凝聚力的直接表现。
  tags: [case, pricing, price-cut, culture]

- id: c05
  title: 以十个月设备回本确定 API 价格
  type: case
  source_chapter: API 定价逻辑
  source_quote: |
    “一个服务器我们在财务上按照三年或者五年的摊销，但在商业上，我们觉得大概十个月收回成本……这就是我们现在API定价的逻辑。”
  summary: |
    DeepSeek 没有按需求无弹性区间追求收入最大化，而是把约十个月收回设备成本设为内部的合理利润标准，并用于 V3.2 Flash 等模型定价。
  bound_to:
    - 合理利润定价
    - 存续约束定价
  outcome: |
    讲者称该价格已能覆盖风险和前期投入，同时低于竞争对手可复制的成本水平。
  tags: [case, api, pricing, payback-period]

- id: c06
  title: 在需求无弹性后停止继续降价
  type: case
  source_chapter: API 定价逻辑
  source_quote: |
    “我们为什么不继续降价，是因为它没有弹性……这个价格所有人都用得起了……价格再低，对这个社会的幸福感也没有增加很多。”
  summary: |
    团队在已经实现可负担价格后，没有为了“越便宜越好”继续降价，而是同时检验新增需求、社会价值和公司存续收益。
  bound_to:
    - 合理利润定价
    - 需求弹性检验
  outcome: |
    维持了约十个月回本的价格基准，避免在需求增长有限时同时损失收入与研发投入能力。
  tags: [case, pricing, elasticity, tradeoff]

- id: c07
  title: 用户激增后不争夺超级 App 机会
  type: case
  source_chapter: 核心利益与组织管理
  source_quote: |
    “去年春节用户突然很多，但是我们并没有去追求我要留这些用户……我们并不会有这样的想法，说我要做成下一个超级App。”
  summary: |
    C 端用户突然增长时，DeepSeek 没有投入大笔资金争抢流量或立即变现，而是以较低成本维持服务，把资源继续留给 AGI 主线。
  bound_to:
    - 主线/组件/机会三级筛选
    - 克制型战略
    - 技术商业化时机
  outcome: |
    讲者认为一年后出现了更大的技术机会，印证当时未把 C 端扩张当作第一优先级的选择；已有用户仍得到低成本维持。
  tags: [case, consumer, focus, opportunity-cost]

- id: c08
  title: 保留 C 端用户但不把它升级为主线
  type: case
  source_chapter: 核心利益与组织管理
  source_quote: |
    “我们也用一个比较低的成本维持了用户的使用，因为有可能以后是有用的……既然是随手能够拿到的，我们就会顺手拿到。”
  summary: |
    DeepSeek 没有完全放弃已有 C 端机会，而是采用低成本保留策略：不为它停下 AGI 研发，也不丢弃未来可能有用的用户资产。
  bound_to:
    - 主线/组件/机会三级筛选
    - 低成本期权保留
  outcome: |
    C 端用户在会议时点仍较多且较稳定，同时未成为组织资源配置的第一优先级。
  tags: [case, consumer, optionality, resource-allocation]

- id: c09
  title: 用融资与期权缓解核心员工流失风险
  type: case
  source_chapter: 核心利益与组织管理
  source_quote: |
    “这个风险随着我们近期的这一次融资，得到了比较大的解除。因为大家拿到的期权都还是比较多的，金额还是比较大的。”
  summary: |
    DeepSeek 将团队稳定识别为唯一不可退让的核心利益，并把近期融资的一部分转化为员工期权，以优先稳定最重要和最早期的成员。
  bound_to:
    - 唯一核心利益识别
    - 团队稳定机制
  outcome: |
    讲者称最大风险因此得到较大缓解；历史上公司人才流动率也低于同行。
  tags: [case, retention, equity, core-interest]

- id: c10
  title: 正式项目原则上不占超过一半时间
  type: case
  source_chapter: 核心利益与组织管理
  source_quote: |
    “比如说我们要发V4，那么就得分工……一般我们希望这正式不要占用员工所有时间的一半……他还有一半的时间，是不被安排的。”
  summary: |
    DeepSeek 用双轨方式管理研究：发布 V4 等共同目标采用自上而下分工，但正式项目原则上不超过研究者约一半时间，其余时间由个人自主探索。
  bound_to:
    - 双轨研究组织
    - 正式交付与自由探索配比
  outcome: |
    团队同时保留了跨部门发布能力和自下而上的研究空间；讲者把“不超过一半”作为实际管理标准。
  tags: [case, organization, research, time-allocation]

- id: c11
  title: 主动不补齐非核心产品缺陷
  type: case
  source_chapter: 核心利益与组织管理
  source_quote: |
    “因为我克制，所以很多时候我就不做了……你看到我们的产品很多都不完善的，我们也没有去补它。”
  summary: |
    DeepSeek 把聚焦落实为明确的不做事项，即使产品存在可见的不完善，也不自动安排团队补齐，而是优先保护研究主线和松弛探索环境。
  bound_to:
    - 主线/组件/机会三级筛选
    - 愿景—行动一致性审计
  outcome: |
    组织要做的事情减少，讲者称团队因此通常无需加班，并能维持研究所需的松弛环境。
  tags: [case, focus, product, no-do-list]

- id: c12
  title: 人员扩大后开始为不同部门采用不同结构
  type: case
  source_chapter: 核心利益与组织管理
  source_quote: |
    “最后应该还是要分不同的部门……有些部门是我们需要建立起比较严谨的层级结构的。另外一些部门，可能还是会维持一个比较松散、比较扁平的结构。”
  summary: |
    面对人员规模扩大，DeepSeek 开始调整原本高度分散的组织方式，不统一套用扁平制，而是按部门任务性质选择严谨层级或松散结构。
  bound_to:
    - 双轨研究组织
    - 组织结构情境化设计
  outcome: |
    调整在会议时已经启动；讲者承认若不改变，部分工作将无法继续推进。
  tags: [case, scaling-organization, hierarchy, adaptation]

- id: c13
  title: 将多模态与搜索列为组件而非智能主线
  type: case
  source_chapter: AGI 技术路线图
  source_quote: |
    “对产品来讲，它很重要……但是对智能的上限，它是一个组件，它不是主线本身……搜索也是一个组件。”
  summary: |
    DeepSeek 没有因多模态和搜索对产品体验重要就把它们提升为最高战略优先级，而是继续投入但归入“组件”，把持续提高智能上限的路线定义为主线。
  bound_to:
    - 主线/组件/机会三级筛选
    - 技术路线聚焦
  outcome: |
    团队仍规划在 V4 后续版本支持原生多模态，但资源优先级保持在 AGI 主线上。
  tags: [case, multimodal, prioritization, roadmap]

- id: c14
  title: 按可用资源反推模型规模
  type: case
  source_chapter: AGI 技术路线图
  source_quote: |
    “我们训练这么大的模型，并不是因为我觉得这么大的模型就够了，而是我刚好有这么多资源……按照我的资源来算……模型是多大。”
  summary: |
    DeepSeek 在尚未碰到 Scaling 上限时，没有先设理想模型规模再强行投入，而是根据实际可获得算力反推可承受的训练规模。
  bound_to:
    - 资源瓶颈溯源
    - 约束驱动的路线规划
  outcome: |
    团队在几十 B 激活规模内继续实验，并计划获得更多算力后再逐级扩大，而非直接追赶约八百 B 的最大模型。
  tags: [case, scaling, compute, constraint]

- id: c15
  title: 融资后优先把资金转化为算力
  type: case
  source_chapter: 算力差距与人才
  source_quote: |
    “如果说这笔融资用完之后，我能买多少卡，我就买多少卡……如果说我在半年之内就把钱花完了，我觉得是个好事。”
  summary: |
    DeepSeek 判断算力而非账面现金是研究瓶颈，因此融资后不按固定花钱节奏配置资金，而是在价格合理时尽可能快地采购英伟达算力，并愿意支付一定溢价。
  bound_to:
    - 资源瓶颈溯源
    - 融资后的瓶颈资源配置
  outcome: |
    公司算力扩充至约两万张 H 等效并继续采购；实际限制变成可购买数量和合理价格，而非资金预算。
  tags: [case, financing, compute, procurement]

- id: c16
  title: 在可负担规模内先把研究做充分
  type: case
  source_chapter: 算力差距与人才
  source_quote: |
    “我们现在根本就不会考虑，到这么大的一个规模上去跟美国竞争……几十B激活的规模上要先把它做好。”
  summary: |
    面对与美国头部模型约一个数量级的激活参数差距，DeepSeek 没有硬训同等大模型，而是在能够训练和使用的几十 B 规模内先完成充分研究，再等待资源提升后逐级扩展。
  bound_to:
    - 资源瓶颈溯源
    - 约束驱动的路线规划
  outcome: |
    避免了“能堆一次训练、却无力做前置实验”的资源陷阱，并形成向约一百五十 B、二百五十 B逐级扩展的计划。
  tags: [case, compute, scaling, research-design]

- id: c17
  title: 用 TileLang 降低对 CUDA 生态的依赖
  type: case
  source_chapter: 国产算力替代
  source_quote: |
    “V3用英伟达的卡，但是没有用英伟达的生态，而是我们先写一个高级编译器叫TileLang，然后基于TileLang的生态来完成其他所有的事情。”
  summary: |
    DeepSeek 先在英伟达硬件上使用自研高级编译器 TileLang 重建算子和训练生态，把硬件与 CUDA 软件栈解耦，为后续迁移到国产芯片降低工程切换成本。
  bound_to:
    - 成本壁垒构建
    - 平台依赖解耦
    - 国产算力迁移
  outcome: |
    V3 训练已基本不依赖英伟达生态；团队据此参与华为适配，认为后续主要约束将转向产能。
  tags: [case, compiler, cuda, portability]

- id: c18
  title: 用一万六千张华为卡先建设生态而非训练下一代模型
  type: case
  source_chapter: 国产算力替代
  source_quote: |
    “一万六千卡的华为950，只相当于四千卡的B系列……不够训下一代模型。但是可以让华为把这个先做好。”
  summary: |
    华为提供的约一万六千张卡不足以训练 DeepSeek 下一代大模型，团队仍选择采购并参与适配，把这批资源用于验证和完善国产算力生态。
  bound_to:
    - 资源瓶颈溯源
    - 生态建设型投资
    - 国产算力迁移
  outcome: |
    该批算力可支持当前代模型和适配工作，但不能消除下一代训练的产能瓶颈。
  tags: [case, huawei, ecosystem, capacity]

- id: c19
  title: 三年内持续推迟复杂商业化设计
  type: case
  source_chapter: 行业终局与未来展望
  source_quote: |
    “在过去三年，任何一个时候你来跟我说商业化路径、产品线，都是浪费时间，因为你并不能够预测、不能够预见未来。”
  summary: |
    DeepSeek 在技术范式快速变化的三年中持续把复杂产品线和广告、电商、本地生活等商业化设计置于次要位置，将研发资源优先投入下一代智能能力。
  bound_to:
    - 技术商业化时机
    - 主线/组件/机会三级筛选
  outcome: |
    公司仍形成了 C 端用户和 B 端收入；讲者据此认为“以 AGI 为目标、商业化作为副产物”的历史策略成功。
  tags: [case, commercialization, timing, focus]

- id: c20
  title: 把确定性交付与低成本摸奖分开管理
  type: case
  source_chapter: 研发资源分配与数据标注
  source_quote: |
    “所以我们叫这个叫‘摸奖’。门槛很低，谁都可以去摸……它是一个我们会花时间去思考的问题，但是并不需要花很多资源去做。”
  summary: |
    DeepSeek 将训练、发布模型等高资源确定性工作作为正式项目，同时把 CoT 等依赖想法、算力消耗低的未知研究开放给多人独立尝试，不为每个探索预先组建项目。
  bound_to:
    - 低成本摸奖研究组合
    - 双轨研究组织
    - 不确定性分层管理
  outcome: |
    高不确定探索获得广泛参与机会，但不占用大量人力和算力，也不与正式模型交付争夺同等资源。
  tags: [case, exploration, portfolio, research]

- id: c21
  title: 高质量数据昂贵时先标低成本数据
  type: case
  source_chapter: 研发资源分配与数据标注
  source_quote: |
    “现在基本上是两条腿走路……因为标数据有一些成本低，有一些成本高。我们先标成本低的。”
  summary: |
    面对高端数据标注成本高、资本投入结构难以支撑的约束，DeepSeek 没有停止标注，而是把标注任务按成本分层，先扩大低成本部分，同时逐步积累高质量数据能力。
  bound_to:
    - 资源瓶颈溯源
    - 约束下的分层投入
  outcome: |
    会议时约一半核心研究员参与数据标注；讲者判断高质量数据的主要瓶颈转为扩张所需时间。
  tags: [case, data, annotation, resource-allocation]

- id: c22
  title: 以有限 B 端和 C 端收入支撑 AGI 研发
  type: case
  source_chapter: 商业化平衡与资本市场
  source_quote: |
    “假如说我今年能够有几个亿美金的B端收入，再加上我们C端有用户，那么这本身就已经有一定的商业基础。”
  summary: |
    DeepSeek 没有彻底拒绝商业化，而是保留 API、B 端收入和 C 端用户，以基础商业闭环覆盖研发费用，同时不把商业化最大化设为组织目标。
  bound_to:
    - 技术商业化时机
    - 合理利润定价
    - 研究存续型商业闭环
  outcome: |
    讲者预计需求继续增长时公司接近净利润和现金流回正，但公开文本在此处残缺，结果尚未得到完整陈述。
  tags: [case, revenue, sustainability, commercialization]
