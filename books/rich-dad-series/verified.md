# 富爸爸系列合集 — 阶段 1.5 三重验证结果

> 原始候选共 163 条：框架 28、原则 55、案例 30、反例 27、术语 23。案例与术语作为证据/共享词典，不独立参加 skill 录取；框架与原则去重合并为 24 个方法论单元。12 个单元通过 V1/V2/V3，用户确认其中前 10 个进入阶段 2；v11、v12 保留为已验证但不制作。

```yaml
- id: v01
  title: 恐惧—欲望循环诊断
  type: framework
  merged_from: [f01, p03, ce01, ce19]
  V1_cross_domain:
    passed: true
    evidence:
      - 《富爸爸，穷爸爸》：恐惧促使工作、欲望扩大消费，形成老鼠赛跑
      - 《销售狗》：拒绝恐惧与内心对白阻断行动，形成销售恶性循环
      - 《富爸爸成功故事》：失败记忆持续削弱想象力与新尝试
  V2_predictive_power:
    passed: true
    novel_question: "加薪后仍不敢休假、还不断添置高价订阅，问题可能在哪里？"
    derived_answer: "先画出恐惧触发工作、收入触发消费、固定支出反过来强化工作依赖的反馈环，再从延迟消费或降低固定成本处断环。"
  V3_exclusivity:
    passed: true
    why_not_common: "它不是泛泛劝人控制情绪，而是把恐惧和欲望建模为会自我强化的现金流反馈环。"
  status: 进入阶段2

- id: v02
  title: 现金流资产负债诊断
  type: framework
  merged_from: [f02, f03, f04, p05, p06, p07, p18, ce02, ce03]
  V1_cross_domain:
    passed: true
    evidence:
      - 《富爸爸，穷爸爸》：用资金流入/流出重新定义资产和负债
      - 《富爸爸年轻退休》：以资产现金流购买消费性负债
      - 《富爸爸大预言》：区分把钱投出去与获得投资资金回流
  V2_predictive_power:
    passed: true
    novel_question: "一套用于短租、但长期空置且需高额维护的海边公寓是不是资产？"
    derived_answer: "先纳入租金、空置、利息、税费、维护和机会成本计算周期净现金流；名称和升值故事不能代替现金流判定。"
  V3_exclusivity:
    passed: true
    why_not_common: "反直觉点是拒绝按所有权和社会标签分类，统一按真实现金流方向做第一轮诊断。"
  status: 进入阶段2

- id: v03
  title: 职业—事业双轨资产建设
  type: framework
  merged_from: [f06, p08, p09, ce06]
  V1_cross_domain:
    passed: true
    evidence:
      - 《富爸爸，穷爸爸》：保留职业，同时经营以资产栏为中心的事业
      - 《富爸爸商学院》：通过商业系统和网络建立脱离个人工时的收入
      - 《富爸爸财务自由之路》：自雇者若拒绝授权，会被个人劳动锁住
  V2_predictive_power:
    passed: true
    novel_question: "一名医生不想辞职创业，怎样开始减少对出诊收入的依赖？"
    derived_answer: "把职业作为现金与学习来源，另设资产建设轨道，从标准化知识产品、团队化服务或可持续投资中做小规模验证。"
  V3_exclusivity:
    passed: true
    why_not_common: "它明确把职业与事业拆成两套目标系统，避免把立刻辞职误当成建立事业的必要条件。"
  status: 进入阶段2

- id: v04
  title: 财务风险的知识—控制—应变模型
  type: framework
  merged_from: [f07, f08, p02, p10, p26, ce25]
  V1_cross_domain:
    passed: true
    evidence:
      - 《富爸爸，穷爸爸》：以会计、投资、市场、法律四维财商降低盲区
      - 《富爸爸投资指南》：先学习不懂的投资，并让计划匹配投资者能力
      - 《富爸爸成功故事》：土地污染假设未经审计，几乎造成倾家荡产
  V2_predictive_power:
    passed: true
    novel_question: "朋友邀请投资一家看似热门的 AI 餐饮公司，应如何拆风险？"
    derived_answer: "分别检查数字、商业模式、市场需求、法律责任，再盘点控制权、退出条件、缓冲资金和失败后的应变能力。"
  V3_exclusivity:
    passed: true
    why_not_common: "不是笼统说谨慎，而是把风险从波动率改写为知识缺口、控制能力和应变余地的组合。"
  status: 进入阶段2

- id: v05
  title: 小额试错—记录—复盘升级
  type: framework
  merged_from: [f09, f10, f11, p16, p17, p32, c01, c02, c26]
  V1_cross_domain:
    passed: true
    evidence:
      - 《富爸爸，穷爸爸》：牙膏皮造币失败、低工资课程和小人书阅览室
      - 《富爸爸富孩子，聪明孩子》：通过游戏和家庭实践学习金钱
      - 《富爸爸成功故事》：快餐车、售货机等小规模实验验证收入设想
  V2_predictive_power:
    passed: true
    novel_question: "想做付费社群但不确定需求，是否应先开发完整平台？"
    derived_answer: "先用最小规模的人工服务测试付费意愿，记录获客、交付、续费与时间成本，再决定升级、转向或停止。"
  V3_exclusivity:
    passed: true
    why_not_common: "系列把失败定位为财商训练数据，并要求用可承受的小赌注换取现实反馈，而非先追求完美知识。"
  status: 进入阶段2

- id: v06
  title: 首先支付自己的压力反馈
  type: framework
  merged_from: [f13, p12, p13, ce03]
  V1_cross_domain:
    passed: true
    evidence:
      - 《富爸爸，穷爸爸》：收入到来后先投入资产，以压力迫使自己想办法
      - 《富爸爸年轻退休》：让资产现金流而非工资购买消费性负债
      - 《富爸爸成功故事》：从财务困境中先面对真相并重建支付顺序
  V2_predictive_power:
    passed: true
    novel_question: "自由职业者收入不稳定，怎样使用这条原则又不造成断供？"
    derived_answer: "先留足生存缓冲，再按收入比例自动转入资产/能力账户；压力必须可承受，不得挤占税费、基本生活和关键债务。"
  V3_exclusivity:
    passed: true
    why_not_common: "独特处不是普通储蓄，而是有边界地用支付顺序制造正向约束，倒逼支出纪律与增收。"
  status: 进入阶段2

- id: v07
  title: E/S/B/I 收入结构与迁移实验
  type: framework
  merged_from: [f15, f16, f17, p20, p21, ce04, ce05, ce06]
  V1_cross_domain:
    passed: true
    evidence:
      - 《富爸爸财务自由之路》：四象限按收入系统而非职业名称区分
      - 《富爸爸商学院》：借系统、网络和团队从个人劳动走向可复制业务
      - 《富爸爸大预言》：法律不能自动把雇员变成真正投资者
  V2_predictive_power:
    passed: true
    novel_question: "有工作室的设计师属于 B 象限吗？"
    derived_answer: "看其离开后系统能否继续获客、交付和回款；若收入仍依赖本人，主要仍是 S。下一步应设计授权和系统化实验，而非自贴 B 标签。"
  V3_exclusivity:
    passed: true
    why_not_common: "它把职业身份改写为收入系统诊断，并强调迁移是成为—做—拥有的能力变化。"
  status: 进入阶段2

- id: v08
  title: 安全—舒适—富有三层财务计划
  type: framework
  merged_from: [f19, f20, p23, p24, p25, p28, ce07, ce08]
  V1_cross_domain:
    passed: true
    evidence:
      - 《富爸爸投资指南》：先建立安全与舒适计划，再投入富有计划
      - 《富爸爸年轻退休》：先确定目标生活与退休时间，再选择杠杆
      - 《富爸爸大预言》：退休方案必须审计隐含假设并做情景压力测试
  V2_predictive_power:
    passed: true
    novel_question: "有六个月应急金的人能否把全部新增储蓄投入高波动创业项目？"
    derived_answer: "先确认安全层和舒适层是否在多种情景下仍可运行，再限定富有层的风险预算，不能用高风险计划替代基础层。"
  V3_exclusivity:
    passed: true
    why_not_common: "它不是泛泛的理财规划，而是把不同目标、风险和自动化程度分层，禁止用致富赌注跳过基础保障。"
  status: 进入阶段2

- id: v09
  title: 多种赢配方的家庭学习设计
  type: framework
  merged_from: [f21, p29, p30, p31, p33, ce10, ce11, ce12]
  V1_cross_domain:
    passed: true
    evidence:
      - 《富爸爸富孩子，聪明孩子》：孩子有不同学习优势，单一成绩标准会压制天赋
      - 《富爸爸，穷爸爸》：通过工作、游戏和实践而非说教学习财务
      - 《富爸爸成功故事》：成年人也通过具体小实验重建财务自信
  V2_predictive_power:
    passed: true
    novel_question: "不擅长数学但喜欢做手工的孩子，如何学习利润概念？"
    derived_answer: "让孩子设计并售卖小作品，用实物、故事和交易记录理解成本与利润，再逐步引入数字，不用负面标签定义能力。"
  V3_exclusivity:
    passed: true
    why_not_common: "核心不是鼓励孩子，而是识别其赢配方，并把财商内容映射到其优势通道和真实实践。"
  status: 进入阶段2

- id: v10
  title: 环境—伙伴—身份塑造
  type: framework
  merged_from: [f22, p19, p27, p34, p35, ce15]
  V1_cross_domain:
    passed: true
    evidence:
      - 《富爸爸财务自由之路》：迁移象限需要改变身边人的影响与身份认同
      - 《富爸爸商学院》：网络的教育质量、导师行动记录和互助结构改变能力
      - 《富爸爸富孩子，聪明孩子》：家庭语言与标签塑造学习身份
  V2_predictive_power:
    passed: true
    novel_question: "加入创业社群后越来越焦虑、频繁跟投，问题该怎样诊断？"
    derived_answer: "检查该环境奖励的是学习与真实行动，还是炫耀与从众；核验导师行动记录，并重新配置伙伴、信息与身份承诺。"
  V3_exclusivity:
    passed: true
    why_not_common: "它把环境选择视作财务行为基础设施，并要求用成员成功机制和导师实绩审计环境。"
  status: 进入阶段2

- id: v11
  title: 销售风格—任务—客户匹配
  type: framework
  merged_from: [f23, f24, p36, p37, p38, p39, p40, p41, ce16, ce17, ce18]
  V1_cross_domain:
    passed: true
    evidence:
      - 《销售狗》：不同销售强项适合不同任务，成交是持续安排落实的过程
      - 《富爸爸商学院》：销售和沟通是创业者、投资者都需要的基本能力
      - 《富爸爸，穷爸爸》：写作能力普通但依靠销售训练成为畅销书作者
  V2_predictive_power:
    passed: true
    novel_question: "技术顾问擅长分析却不擅长热场，怎样改进销售？"
    derived_answer: "让其主导诊断和证据环节，搭配擅长建立关系的伙伴；第一次接触先了解客户，按客户决策方式约定下一步。"
  V3_exclusivity:
    passed: true
    why_not_common: "不是一句要会销售，而是按个人强项、销售任务和客户决策方式进行动态匹配。"
  status: 用户选择不制作（保留为已验证候选）

- id: v12
  title: 机会—能力赋予—主控行动杠杆
  type: framework
  merged_from: [f25, f26, p42, p43, p44, p45, p46, ce20, ce21]
  V1_cross_domain:
    passed: true
    evidence:
      - 《销售狗》：从看见机会、相信能做跨到立即采取主控行动
      - 《富爸爸年轻退休》：心智语言、计划和行动依次形成杠杆
      - 《富爸爸成功故事》：具体小胜利恢复信心并推动下一轮行动
  V2_predictive_power:
    passed: true
    novel_question: "已经学会自动化工具，却一直没把它用于业务，应怎么破局？"
    derived_answer: "先选择一个高频问题，定义能在一天内完成的最小动作并立即交付；记录具体胜利，让行动证据增强下一轮能力感。"
  V3_exclusivity:
    passed: true
    why_not_common: "它把心态与执行串成可观察的三段跃迁，并用具体行动证据而非空泛激励建立杠杆。"
  status: 用户选择不制作（保留为已验证候选）
```

## 结果统计

- 合并后的方法论单元：24
- 通过：12
- 淘汰：12
- 通过率：50%
