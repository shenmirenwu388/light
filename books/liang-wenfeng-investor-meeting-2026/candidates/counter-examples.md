# 反例候选（阶段 1）

> 提取范围：`coinlive-transcript.txt`。材料未经讲者本人确认，以下内容用于方法论蒸馏，不作为官方逐字引语。每条引文均不超过 150 字。

```yaml
- id: ce01
  title: 试图独占超大终局市场
  type: counter-example
  source_chapter: 公司愿景与开源战略
  source_quote: |
    "如果说我们想独占这个利益，那么一定是要被历史抛弃的。并不是说我不开源，我就能够独占这个市场……你一定会遇到很多阻力。"
  failure_mode: |
    把巨大且无法由单一组织独占的市场，当成可封闭攫取的私有市场，追求份额最大化。
  mechanism: |
    攫取目标越大，越会同时激励竞争者、合作伙伴、社会与监管力量寻找替代方案；组织把资源花在防守边界和对抗阻力上，反而降低实现核心技术目标的概率。
  warning_signs:
    - 战略目标用“占全行业多少比例”而非客户价值或成功概率表述
    - 把潜在合作伙伴默认视作必须消灭的竞争者
    - 依赖闭源或封锁来维持长期垄断
  bound_to:
    - 克制型战略
    - 开源商业模式检验
    - 愿景—行动一致性审计
  tags: [counter-example, monopoly, restraint, open-source]

- id: ce02
  title: 以利润最大化代替合理利润
  type: counter-example
  source_chapter: API 定价逻辑
  source_quote: |
    "它其实不是利润最大化的，如果利润最大化，应该把价格设得更高。因为在这个价格区间，用户的需求是没有弹性的。"
  failure_mode: |
    在需求暂时缺乏弹性时，把价格推到用户可承受上限，只优化当期收入。
  mechanism: |
    短期提价能增加收入，却会偏离“足以覆盖风险与投入”的存续目标，削弱内部使命认同和外部信任，并为更克制的低价竞争者留下替代空间。
  warning_signs:
    - 定价讨论只看当期收入峰值
    - 价格上涨并非由成本、风险或研发投入变化驱动
    - 团队认为产品普及与公司收入是零和关系
  bound_to:
    - 合理利润定价
    - 克制型战略
    - 愿景—行动一致性审计
  tags: [counter-example, pricing, profit-maximization, mission]

- id: ce03
  title: 无需求增量仍继续降价
  type: counter-example
  source_chapter: API 定价逻辑
  source_quote: |
    "我再降价，需求不会更多了……所以降价首先公司不会有更多的收入，对社会来讲也没有更多的价值。"
  failure_mode: |
    把“低价”本身当成目标，在价格已不构成使用障碍后继续降价。
  mechanism: |
    当需求对价格失去弹性，进一步降价既不扩大使用，也不增加社会价值，只会减少可用于设备、研发和风险缓冲的现金流，最终损害服务存续。
  warning_signs:
    - 降价方案没有需求弹性证据
    - 用户不用产品的原因已转为能力、体验或场景不足
    - 降价后用量和社会覆盖几乎不变
  bound_to:
    - 合理利润定价
    - 克制型战略
  tags: [counter-example, pricing, elasticity, sustainability]

- id: ce04
  title: 把阶段性用户红利误判为战略主线
  type: counter-example
  source_chapter: 核心利益与组织管理
  source_quote: |
    "你不要想什么都要赚了，你好像有了用户之后，好像就能够做成下一个字节了……我不应该什么芝麻都抢了。"
  failure_mode: |
    因短期用户暴增就重投获客、变现和超级应用，把可顺手承接的机会升级为组织主线。
  mechanism: |
    用户红利制造规模幻觉，诱使组织投入资金、人力和管理注意力；这些投入形成路径依赖，使团队停下来争夺“芝麻”，错失更高杠杆的技术窗口。
  warning_signs:
    - 因一次流量峰值临时改写长期路线图
    - 大量研究资源转向留存、广告或跨品类扩张
    - 新业务与提高核心能力之间缺少直接因果链
  bound_to:
    - 主线/组件/机会三级筛选
    - 技术商业化时机
    - 克制型战略
  tags: [counter-example, focus, user-growth, opportunity-cost]

- id: ce05
  title: 正式项目吞噬全部探索时间
  type: counter-example
  source_chapter: 双轨组织管理
  source_quote: |
    "一般我们希望这正式不要占用员工所有时间的一半，就正式不要超过一半。他还有一半的时间，是不被安排的。"
  failure_mode: |
    用确定性交付、版本发布和统一分工排满研究者时间，不给自下而上的探索留出容量。
  mechanism: |
    正式项目擅长交付已知目标，却会挤掉无法预先排期的低成本发现；当所有时间都被协调和验收占用，研究组织只能优化当前路线，难以找到下一条路线。
  warning_signs:
    - 研究者长期接近百分之百排期
    - 所有实验都要求预先立项、审批和确定产出
    - 版本交付很多但原创研究线索持续减少
  bound_to:
    - 双轨研究组织
    - 低成本“摸奖”研究组合
  tags: [counter-example, research-management, scheduling, exploration]

- id: ce06
  title: 用高压加班管理探索型研究
  type: counter-example
  source_chapter: 双轨组织管理
  source_quote: |
    "做研究是需要一个比较松弛的环境。你如果逼得很紧，就没法做研究……得是在一个比较松弛的环境里，才有可能能够探索。"
  failure_mode: |
    把探索型研究当成可按工时线性增加产出的工程任务，以紧排期和加班逼出创新。
  mechanism: |
    高压占用思考余量，促使研究者选择可预测、易交付的局部优化；兴趣驱动的长时间酝酿和高不确定尝试被淘汰，工时增加但探索空间收缩。
  warning_signs:
    - 用加班时长衡量研究投入
    - 研究任务都承诺短期确定结果
    - 团队只做容易汇报的增量实验
  bound_to:
    - 双轨研究组织
    - 低成本“摸奖”研究组合
  tags: [counter-example, overtime, research-culture, innovation]

- id: ce07
  title: 人员扩张后仍坚持完全无层级
  type: counter-example
  source_chapter: 组织规模调整
  source_quote: |
    "随着人员的增加，我们会做这个调整……已经不做这个调整的话，很多事情是没法推进下去的。确实有很多部门，是应该有组织架构的。"
  failure_mode: |
    把早期团队的松散、扁平结构当成永久教条，在规模扩大后仍拒绝建立必要的部门与责任层级。
  mechanism: |
    人数增长使协作关系和依赖项快速增加；缺少清晰权责时，跨团队协调、共同交付和重复性运营无人负责，原本促进自由的扁平结构转为推进阻塞。
  warning_signs:
    - 多项跨团队工作长期无人拍板
    - 同一问题被多个小组重复处理
    - 组织规模增长但职责边界仍完全依赖口头默契
  bound_to:
    - 双轨研究组织
    - 唯一核心利益识别
  tags: [counter-example, scaling-organization, flat-management, coordination]

- id: ce08
  title: 资源不足时硬上最大模型
  type: counter-example
  source_chapter: 算力差距与人才
  source_quote: |
    "你要硬要训那么大模型也是能训，但是你没法做充分的研究。就是你在训之前，没法做充分的研究。"
  failure_mode: |
    为追赶参数规模或竞品数字，把有限算力一次性押在超大训练上，压缩前置实验和路线验证。
  mechanism: |
    大训练消耗资源只是最后一步；如果没有足够算力做消融、数据和架构实验，组织只能以未经验证的方案进行昂贵单次下注，失败成本和信息损失同时放大。
  warning_signs:
    - 训练预算充足但研究实验预算不足
    - 模型规模由竞品数字而非已验证收益决定
    - 关键架构或数据假设没有在可承受规模上验证
  bound_to:
    - 资源瓶颈溯源
    - 技术阶梯路线图
    - 低成本“摸奖”研究组合
  tags: [counter-example, compute, scaling, experimentation]

- id: ce09
  title: 技术剧变期过早铺设商业化产品线
  type: counter-example
  source_chapter: 行业终局与商业化平衡
  source_quote: |
    "在过去三年，任何一个时候你来跟我说商业化路径、产品线，都是浪费时间，因为你并不能够预测、不能够预见未来。"
  failure_mode: |
    在底层能力与产品形态快速变化时，投入大量时间设计复杂变现路径并扩张产品线。
  mechanism: |
    商业方案依赖对能力边界和用户行为的假设；技术范式变化会迅速使这些假设失效，导致产品、渠道和组织能力在回收投入前折旧，并挤占推进核心能力的窗口期。
  warning_signs:
    - 产品线生命周期短于组织建设和投资回收期
    - 半年前的商业假设已因模型能力变化失效
    - 商业化项目显著挤占下一代核心技术投入
  bound_to:
    - 技术商业化时机
    - 主线/组件/机会三级筛选
  tags: [counter-example, commercialization, strategic-depreciation, timing]

- id: ce10
  title: 利润取值落在不可持续的两端
  type: counter-example
  source_chapter: 行业终局与商业化平衡
  source_quote: |
    "你拿得太少之后，公司商业逻辑就不成立，就活不下去了。所以你拿得太少了，你活不下去；你拿太多了，你会被拿得少的人打败。"
  failure_mode: |
    定价在“无法存续的过低利润”和“诱发替代的过高利润”之间失去平衡。
  mechanism: |
    利润过低会耗尽研发、设备和风险缓冲；利润过高则给成本更低、诉求更克制的竞争者创造进入空间。两端都会破坏长期经营，合理区间必须同时满足存续与竞争约束。
  warning_signs:
    - 单位经济无法覆盖设备更新、研发和风险
    - 毛利远高于执行成本且缺乏不可替代价值
    - 市场不断出现愿意以更低攫取比例提供同类服务的参与者
  bound_to:
    - 合理利润定价
    - 成本—时间—体验终局分析
    - 克制型战略
  tags: [counter-example, pricing, sustainability, competition]

- id: ce11
  title: 基础模型重复建设导致资源碎片化
  type: counter-example
  source_chapter: 人才生态与行业收敛
  source_quote: |
    "每一家都要做同样的事情……中国资源分得很散，每一家拿到的资源就更少。"
  failure_mode: |
    因为误判基础模型利润率，许多组织重复建设同类能力，使稀缺算力和研究资源被切碎。
  mechanism: |
    同质项目重复支付基础研发成本，却各自达不到充分实验所需的资源密度；分散投入降低单个项目突破概率，也减少产业在差异化应用层创造价值的资源。
  warning_signs:
    - 多个团队重复训练近似模型且缺少差异化目标
    - 项目立项主要依据预期高利润率
    - 每个团队都因资源不足而无法做充分实验
  bound_to:
    - 资源瓶颈溯源
    - 主线/组件/机会三级筛选
    - 开源商业模式检验
  tags: [counter-example, duplication, resource-fragmentation, foundation-model]

- id: ce12
  title: 把低成本摸奖错误升级为重资源项目
  type: counter-example
  source_chapter: 研发资源分配
  source_quote: |
    "他不是一个项目，而是需要有很多人都在那里想这个问题……门槛很低，谁都可以去摸，但是谁能摸出什么来……"
  failure_mode: |
    对尚未解决、结果高度不确定但单次成本很低的问题，过早成立重型项目并集中配置固定人力和算力。
  mechanism: |
    低成本探索的优势来自大量独立想法形成期权组合；项目化会引入协调、承诺和路径锁定，缩小尝试面，并让管理者误以为资源集中能线性提高偶然发现的概率。
  warning_signs:
    - 未知问题被要求先给出固定路线和交付日期
    - 大量资源集中到单一未经验证假设
    - 独立研究者必须等待统一立项才能尝试
  bound_to:
    - 低成本“摸奖”研究组合
    - 双轨研究组织
  tags: [counter-example, exploration, projectization, option-portfolio]
```
