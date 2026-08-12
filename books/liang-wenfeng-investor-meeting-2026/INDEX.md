# 可执行 Skills 索引

> 来源提示：以下 Skills 蒸馏自公开视频信息及网络流传的长篇录音整理稿。整理稿未经梁文锋本人确认，不应视为官方逐字稿。Skills 是对可复用决策框架的二次提炼，不代表原发言者背书。

| Skill | 一句话用途 | 核心输出 | 测试 |
|---|---|---|---|
| [`vision-action-alignment`](./vision-action-alignment/SKILL.md) | 用高代价、跨周期行动审计宣称愿景是否真实 | 可证伪承诺、证据账本、一致性判断、最小修正 | 6/6 |
| [`restraint-success-probability`](./restraint-success-probability/SKILL.md) | 判断少拿一部分价值能否降低阻力、提高长期成功概率 | 不可交换项、阻力账本、三档策略、克制承诺 | 7/7 |
| [`open-source-cost-moat`](./open-source-cost-moat/SKILL.md) | 判断代码开放后，执行成本与服务能力能否继续构成壁垒 | 可复制性拆分、同质量成本比较、壁垒证据、可逆试验 | 6/6 |
| [`sustainable-elasticity-pricing`](./sustainable-elasticity-pricing/SKILL.md) | 在存续底线与有效需求弹性之间确定可持续价格 | 单位经济、价格区间、实验设计、复核触发器 | 6/6 |
| [`capability-ladder-roadmap`](./capability-ladder-roadmap/SKILL.md) | 把功能日历重构为前后依赖、逐级复用的能力路线图 | 终局能力、依赖图、最近瓶颈、升级闸门 | 6/6 |

## 组合关系

```mermaid
flowchart LR
  V["vision-action-alignment<br/>先确认真实主线"]
  R["restraint-success-probability<br/>决定哪些价值少拿"]
  O["open-source-cost-moat<br/>验证开放后的商业基础"]
  P["sustainable-elasticity-pricing<br/>确定可持续价格"]
  C["capability-ladder-roadmap<br/>把主线拆成能力阶梯"]

  V --> R
  V --> O
  V --> P
  V --> C
  R --> O
  R --> P
  O --> P
```

典型顺序是：先用愿景—行动一致性确认组织真正愿意付出什么；再判断应否通过克制、开放或降价降低生态阻力；随后验证开放后的执行成本壁垒和价格存续线；最后把选定主线转成能力依赖阶梯。实际任务不必全链调用，按问题边界选择最小组合。

## 质量门槛

- 五个 Skill 都采用 RIA++ 结构，包含角色、输入、动作、激活条件、示例和边界。
- 每个 Skill 都有至少 6 条压力测试。
- 测试由独立子代理盲测，测试代理不可读取预期答案。
- 总计 31/31 通过，跨 Skill 诱饵误触发为 0。
