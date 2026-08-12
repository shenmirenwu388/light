# 阶段 1.5：通过三重验证的方法论单元

> 验证对象是阶段 1 的框架级候选。原则、案例、反例和术语作为证据池，不单独计为 Skill 候选。
>
> 来源提示：主文本为未经梁文锋本人确认的公开录音整理稿；以下结论是对该文本中方法论的蒸馏，不代表对其中事实预测的背书。

## v01 愿景—行动一致性审计

```yaml
id: v01
merged_from: [f01, p01]
title: 愿景—行动一致性审计
type: framework
V1_cross_domain:
  passed: true
  evidence:
    - 公司愿景：用实际运行而非书面口号定义愿景
    - 开源与定价：开放同等强度模型、主动降价体现愿景
    - 组织管理：限制正式任务占比、减少非主线工作体现愿景
V2_predictive_power:
  passed: true
  novel_question: 一家公司宣称重视长期创新，但奖金只奖励季度收入，真实愿景是什么？
  derived_answer: 以持续性的资源和激励行为为准，其真实愿景更接近季度收入；需调整激励或修改口号。
V3_exclusivity:
  passed: true
  why_not_common: 不是泛泛要求“使命清晰”，而是把可观察的取舍当作愿景的操作性定义。
```

## v02 克制型成功概率策略

```yaml
id: v02
merged_from: [f02, f09, p02, p03, p11, p21]
title: 克制型成功概率策略
type: framework
V1_cross_domain:
  passed: true
  evidence:
    - 开源战略：限制价值捕获，换取生态支持与更少阻力
    - API 定价：放弃需求无弹性区间的利润最大化
    - 用户与产品：不争抢超级 App 机会
    - 组织利益：把团队稳定设为不可交换项，其他利益可让步
V2_predictive_power:
  passed: true
  novel_question: 一个行业标准的发起者应收取高许可费还是低费开放？
  derived_answer: 若标准价值来自广泛采用且无法独占，应先识别不可交换利益，再限制收费以提高成为事实标准的概率。
V3_exclusivity:
  passed: true
  why_not_common: 反直觉地把“主动少拿”定义为竞争策略，并用做成概率而非份额最大化作为目标函数。
```

## v03 开源—执行成本壁垒检验

```yaml
id: v03
merged_from: [f03, p04, p05]
title: 开源—执行成本壁垒检验
type: framework
V1_cross_domain:
  passed: true
  evidence:
    - 模型开放：开源版本与自部署版本保持一致
    - 商业模式：第三方即使拿到模型也难达到同等部署成本
    - 社区支持：主动帮助部署，价值捕获仍来自效率与服务
    - 编译器实践：TileLang 用于降低对 CUDA 生态的依赖
V2_predictive_power:
  passed: true
  novel_question: 一家开发者工具公司是否能开放核心代码？
  derived_answer: 先拆分可复制信息与难复制的托管、性能、集成和运营能力；若后者才是成本优势，开放可扩大采用而不必摧毁收入。
V3_exclusivity:
  passed: true
  why_not_common: 不把“开源/闭源”当价值观二选一，而是用优势所在地判断开放后的可持续性。
```

## v04 存续约束—需求弹性定价

```yaml
id: v04
merged_from: [f04, p06, p07, p21]
title: 存续约束—需求弹性定价
type: framework
V1_cross_domain:
  passed: true
  evidence:
    - API 定价：以约十个月设备回本作为当时的内部存续约束
    - DDCP 案例：高价后主动降至四分之一
    - 降价边界：需求和社会价值不再增长时停止继续降价
    - 行业判断：利润太少无法存续，太多会被更克制者替代
V2_predictive_power:
  passed: true
  novel_question: 公益型 SaaS 应免费还是收费？
  derived_answer: 先计算维持服务与改进所需的回本边界，再测试降价是否显著扩大有效使用；免费不是默认答案。
V3_exclusivity:
  passed: true
  why_not_common: 同时拒绝利润最大化和无底线低价，用“可存续下限 + 需求弹性上限”夹出合理价格区间。
```

## v05 能力依赖阶梯路线图

```yaml
id: v05
merged_from: [f05, p08]
title: 能力依赖阶梯路线图
type: framework
V1_cross_domain:
  passed: true
  evidence:
    - 技术路线：语言模型、CoT、Agent、持续学习逐级依赖
    - 研发杠杆：先做持续学习和自我迭代，再让前层能力帮助开发具身智能
    - Scaling 策略：先在可承担规模充分研究，再随资源升级
V2_predictive_power:
  passed: true
  novel_question: 小团队应先做完整自动驾驶产品还是先做高质量感知工具？
  derived_answer: 选择能被后续步骤复用的最近能力瓶颈，先把感知和闭环验证做成下一层的研发工具。
V3_exclusivity:
  passed: true
  why_not_common: 不只是“分阶段”，而是要求每一阶成为下一阶的工具，以降低远端目标的边际开发成本。
```

## v06 主线—组件—机会三级筛选

```yaml
id: v06
merged_from: [f07, f08, p09, p10, p14, p15]
title: 主线—组件—机会三级筛选
type: framework
V1_cross_domain:
  passed: true
  evidence:
    - 多模态与搜索：产品重要但属于组件，不等于智能主线
    - 3D、视频与世界模型：不直接推进所定义的智能上限，因此不投入主线资源
    - C 端用户机会：低成本保留，但不升级为超级 App 战略
    - 工作负荷：通过少做非主线事项而非加班消化全部机会
V2_predictive_power:
  passed: true
  novel_question: 教育 AI 团队收到企业定制项目、语音功能和核心推理研究三个机会，应如何排？
  derived_answer: 核心推理若改变能力上限进入主线；语音作为组件排期；定制项目只在低成本且不打断主线时承接。
V3_exclusivity:
  passed: true
  why_not_common: 把“很重要”拆成改变能力上限、改善体验、可顺手捕获三种不同优先级，避免机会等于战略。
```

## v07 双轨研究组织与摸奖组合

```yaml
id: v07
merged_from: [f10, f11, p12, p13, p22]
title: 双轨研究组织与摸奖组合
type: framework
V1_cross_domain:
  passed: true
  evidence:
    - 模型发布：确定性交付采用自上而下分工
    - 自主探索：正式任务原则上不超过约一半时间
    - 未解决研究：低算力、低人力问题由多人独立“摸奖”
    - 研究文化：以松弛环境支持兴趣驱动的长期思考
V2_predictive_power:
  passed: true
  novel_question: 生物科技团队如何同时交付监管里程碑并探索未知靶点？
  derived_answer: 把监管里程碑放入正式轨，限制其占满全部时间；对低成本未知靶点建立多人小额独立期权池。
V3_exclusivity:
  passed: true
  why_not_common: 不是普通的“创新时间”，而是按确定性与单次资源成本决定集中交付或广泛摸奖。
```

## v08 表层差距—底层瓶颈溯源

```yaml
id: v08
merged_from: [f12, p16, p17, p23]
title: 表层差距—底层瓶颈溯源
type: framework
V1_cross_domain:
  passed: true
  evidence:
    - 人才差距：被解释为算力不足导致实验和培养机会不足
    - 模型规模：资源不足时先在可研究规模做充分实验
    - 资本配置：融资优先转化为被识别出的算力瓶颈
    - 数据标注：高质量标注受时间与成本约束，先做低成本部分
V2_predictive_power:
  passed: true
  novel_question: 客服团队响应慢，是不是应该多招聘？
  derived_answer: 先追溯工单量、知识可得性、工具等待和培训反馈，找到同时限制产出与人成长的共同瓶颈后再投资。
V3_exclusivity:
  passed: true
  why_not_common: 明确警惕把可见的人才差距当根因，并要求寻找同时塑造成果与人才能力的底层资源。
```

## v09 技术剧变期的战略折旧评估

```yaml
id: v09
merged_from: [f13, p19, p20]
title: 技术剧变期的战略折旧评估
type: framework
V1_cross_domain:
  passed: true
  evidence:
    - C 端产品：没有在用户激增时重兵建设超级 App
    - 商业化路径：三年内多次判断半年前的复杂规划会快速失效
    - 产品线：广告、电商、本地生活等方案生命周期短
    - 收入策略：保留 C/B 端收入以支持研究，但不替代长期目标
V2_predictive_power:
  passed: true
  novel_question: 新模型能力每季度变化时，企业应否建设两年期垂直工作流平台？
  derived_answer: 比较建设周期与底层范式半衰期；若完成前关键假设大概率失效，应先做短周期可逆试验和持久核心能力。
V3_exclusivity:
  passed: true
  why_not_common: 把商业方案视为会随底层技术变化而折旧的资产，用“方案寿命/建设周期”决定投入时机。
```

## 汇总

- 去重后的框架级候选：15 个
- 通过三重验证：9 个
- 合并或淘汰：6 个
- 通过率：60%

