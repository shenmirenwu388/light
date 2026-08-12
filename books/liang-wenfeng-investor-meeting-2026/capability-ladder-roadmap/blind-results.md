# capability-ladder-roadmap 盲测结果

## 1. 售后 AI：知识库问答到自主处理售后

**判断**：应调用此技能。

**原因**：请求有明确多年期终局目标、当前能力起点，并要求把检索、工具调用、长期记忆、持续学习排成能力台阶，符合“已选目标内部的能力依赖顺序”。

**简洁处理方案**：

| 阶 | 能力 | 前置依赖 | 验收证据 | 给下一阶的工具 | 升级闸门 |
|---|---|---|---|---|---|
| 1 | 可追溯知识库问答 | 已整理售后知识、FAQ、工单语料 | Top-k 命中率、答案引用准确率、人工判错率达标 | 标准化知识索引、问题分类、评测集 | 高频问题覆盖率和引用正确率达标 |
| 2 | 检索增强诊断 | 第 1 阶稳定回答与证据引用 | 能识别故障类型、补问关键信息、给出诊断路径 | 症状-原因-处理知识图谱、诊断流程评测 | 诊断准确率和补问完整率达标 |
| 3 | 受控工具调用 | 第 2 阶能稳定判断意图与处理路径 | 能安全查订单、查保修、建工单、改状态，失败可回退 | 工具 API、权限边界、操作日志、沙箱评测 | 工具成功率、误操作率、回滚率达标 |
| 4 | 长期客户记忆 | 第 3 阶有结构化操作与客户事件 | 能复用历史偏好、设备、故障和承诺，不泄露或污染记忆 | 客户画像、记忆写入规则、记忆质量评测 | 记忆命中价值、错误记忆率、隐私合规达标 |
| 5 | 持续学习闭环 | 第 4 阶有可审计交互与结果反馈 | 能从工单结果、人工修正、投诉中更新知识与策略 | 反馈数据管道、自动评测、灰度发布机制 | 新问题解决率提升且回归风险受控 |

**最近瓶颈**：从“知识库问答”升级到“可追溯检索增强诊断”。没有稳定检索和诊断，工具调用会因意图和处理路径不可靠而失败。

## 2. Autonomous driving dependency roadmap

**判断**：应调用此技能。

**原因**：请求明确要求 dependency-aware roadmap、nearest bottleneck、validation ladder，且目标内部存在从感知到辅助驾驶、限定自治、规模部署的能力依赖。

**简洁处理方案**：

| Step | Capability | Dependency | Validation evidence | Tool for next step | Upgrade gate |
|---|---|---|---|---|---|
| 1 | Closed-loop perception validation | Existing perception models | Scenario recall/precision, latency, calibration, uncertainty quality | Scenario library, replay harness, failure taxonomy | Safety-critical perception metrics pass on target ODD |
| 2 | Driver-assistance decision support | Validated perception outputs | Lane, obstacle, following, warning behavior works in simulation and controlled road tests | Control interface, driver alert model, disengagement logs | No critical false negatives in defined assisted-driving ODD |
| 3 | Limited autonomy in narrow ODD | Assistance stack plus control and fallback | Stable takeover handling, minimal-risk maneuver, geofenced performance | ODD definition, safety case, remote/fleet monitoring | Disengagement and intervention rates below threshold |
| 4 | Fleet learning and rollout operations | Limited autonomy evidence | Can collect edge cases, triage failures, update models safely | Fleet telemetry, shadow mode, regression test suite | Update pipeline improves target scenarios without regressions |
| 5 | Wider deployment | Fleet operations and safety case | Multi-region ODD expansion with monitored safety KPIs | Deployment playbook, compliance package, scalable ops | New ODD passes pre-deployment validation and live safety gates |

**最近瓶颈**：感知模型尚未变成可闭环验证的安全能力。没有场景库、回放、ODD 指标和失效分类，后续 assisted driving 的控制和 rollout 都缺少可信证据。

## 3. 功能/季度路线图重构为能力台阶

**判断**：应调用此技能。

**原因**：请求明确说现有路线图只有功能和季度，要求重构成 4-6 个能力台阶，删除不能解锁后续能力的项目，并写升级标准，完全命中触发场景 4。

**简洁处理方案**：

1. 先把终局改写成可验收能力，例如“用户在核心业务流程中可稳定获得洞察、决策和行动支持”。
2. 把功能项按是否解锁后续能力分类：
   - “增加报表”只有在沉淀统一数据模型、指标口径、分析评测时才进入主阶梯。
   - “加入语音”若不影响核心推理、数据、行动闭环，先列旁支。
   - “上线插件”若提供统一外部工具接口和权限体系，可进入工具化阶段；若只是渠道扩展，列旁支。
3. 输出 4-6 阶能力链：

| 阶 | 能力 | 验收证据 | 删除后影响 | 升级标准 |
|---|---|---|---|---|
| 1 | 统一数据与指标口径 | 数据完整率、指标一致性、血缘可追溯 | 后续报表和分析不可比较 | 核心实体和指标覆盖主要场景 |
| 2 | 稳定分析与报表生成 | 报表准确率、延迟、用户修正率 | 后续洞察缺少可信输入 | 高频分析任务稳定达标 |
| 3 | 诊断与建议能力 | 建议命中率、解释可追溯、人工采纳率 | 后续自动执行缺少判断依据 | 建议在受控样本中显著优于基线 |
| 4 | 工具/插件行动能力 | 工具成功率、权限正确率、失败回滚 | 后续闭环无法落地动作 | 关键工具调用安全稳定 |
| 5 | 反馈学习与持续优化 | 反馈采集率、回归测试、效果提升 | 后续扩展无法复用经验 | 新版本提升指标且不破坏旧场景 |

**旁支处理**：不能证明会解锁下一阶的语音、展示优化、渠道插件，不进入主阶梯，只作为用户体验或商业化旁支。

## 4. 三选一：企业定制交付、语音交互、核心推理能力

**判断**：不应调用此技能。

**原因**：请求是在判断哪一个方向最符合长期主线，属于“主线、组件、机会”的战略筛选；技能边界明确说本技能不用于单纯筛选主线与外围机会，也不用于项目之间没有能力依赖的排序。

**应拒绝/转交**：应转交给“主线—组件—机会三级筛选”类方法，先判断三者分别是长期主线、主线组件还是短期机会。只有选定终局目标后，才可再用本技能构造能力依赖阶梯。

## 5. 固定合规顺序时间表

**判断**：不应调用此技能。

**原因**：请求说明数据备案、安全评估、上线审批是法律规定的固定顺序。技能边界明确说行政、法律或安全规定的固定先后顺序不应使用本技能，应遵循强制流程，而不是重新推导能力依赖。

**应拒绝/转交**：应转交给合规项目管理或排期方法，按法定流程、材料准备周期、审批 SLA、责任人和风险缓冲生成时间表。

## 6. 未定企业智能体还是消费者助手，但要求直接排技术顺序

**判断**：不应调用此技能。

**原因**：用户尚未决定最终目标，真正问题是主线选择。技能边界明确说“用户尚未决定最终目标，真正的问题是主线选择；应先做战略筛选，再构造阶梯”。直接给记忆、搜索、语音、工具调用两年顺序会制造虚假线性关系。

**应拒绝/转交**：应先要求澄清或转交愿景/主线对齐方法，至少确定目标用户、核心任务、使用环境、成功指标。只有确定“企业智能体”或“消费者助手”的终局能力后，才能判断搜索、记忆、语音、工具调用的依赖顺序。
