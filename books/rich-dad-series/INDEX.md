# 《富爸爸穷爸爸》系列合集 — Skill Index

> 本合集由 cangjie-skill 蒸馏，用户从 12 个通过验证的单元中选择了前 **10** 个制作。
> 处理时间：2026-07-24

## 关于这套书

- **作者**：罗伯特·T·清崎、莎伦·L·莱希特等
- **出版时期**：主要为 1997—2002 年前后
- **一句话主旨**：读懂现金流、积累可控资产，并用商业、投资与学习能力逐步降低对单一工资和外部保障的依赖。
- **整书理解**：[BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md)
- **精华长文**：[DIGEST.md](./DIGEST.md)
- **术语词典**：[GLOSSARY.md](./GLOSSARY.md)

## Skill 列表

### 诊断财务现状

- [`emotion-cashflow-loop`](./emotion-cashflow-loop/SKILL.md) — 识别恐惧与欲望如何形成自我强化的工作—消费循环。
- [`cashflow-asset-diagnosis`](./cashflow-asset-diagnosis/SKILL.md) — 用真实现金流而非名称判断资产、负债与项目质量。

### 建设资产与收入系统

- [`career-business-dual-track`](./career-business-dual-track/SKILL.md) — 保留职业安全的同时建设个人资产与系统。
- [`cashflow-quadrant-migration`](./cashflow-quadrant-migration/SKILL.md) — 诊断 E/S/B/I 收入结构并设计渐进迁移。
- [`pay-yourself-first`](./pay-yourself-first/SKILL.md) — 用有缓冲的支付顺序持续投入资产。

### 规划、风险与学习

- [`three-layer-financial-plan`](./three-layer-financial-plan/SKILL.md) — 分开安全、舒适与富有三层目标及风险预算。
- [`financial-risk-control`](./financial-risk-control/SKILL.md) — 从知识、控制权、退出与应变拆解风险。
- [`small-bet-learning-loop`](./small-bet-learning-loop/SKILL.md) — 用可承受的小额实验购买真实反馈。

### 教育与环境

- [`family-winning-formula`](./family-winning-formula/SKILL.md) — 按孩子的学习优势设计适龄财商实践。
- [`environment-identity-design`](./environment-identity-design/SKILL.md) — 审计伙伴、导师、社群奖励和身份语言。

## 引用图

```mermaid
graph LR
    ECL["emotion-cashflow-loop"] ===>|composes-with| CAD["cashflow-asset-diagnosis"]
    TFP["three-layer-financial-plan"] -->|depends-on| CAD
    PYF["pay-yourself-first"] -->|depends-on| TFP
    PYF ===>|composes-with| ECL
    CBD["career-business-dual-track"] -->|depends-on| CAD
    CQM["cashflow-quadrant-migration"] ===>|composes-with| CBD
    CQM -->|depends-on| SBL["small-bet-learning-loop"]
    FRC["financial-risk-control"] -->|depends-on| CAD
    SBL -->|depends-on| FRC
    FWF["family-winning-formula"] ===>|composes-with| SBL
    EID["environment-identity-design"] ===>|composes-with| FWF
    EID ===>|composes-with| CQM
```

图例：

- `-->` depends-on
- `===>` composes-with

## 推荐学习顺序

1. **cashflow-asset-diagnosis** — 先建立全套方法的数字底座。
2. **emotion-cashflow-loop** — 看懂数字背后的情绪反馈。
3. **three-layer-financial-plan** — 定义安全、舒适与富有的边界。
4. **pay-yourself-first** — 把计划变成支付顺序。
5. **financial-risk-control** — 学会审查具体机会。
6. **small-bet-learning-loop** — 用受控实验获得经验。
7. **career-business-dual-track** — 建立工作之外的资产轨。
8. **cashflow-quadrant-migration** — 逐步改变收入系统。
9. **family-winning-formula** — 把财商学习转成适龄实践。
10. **environment-identity-design** — 持续优化伙伴、导师与身份语言。

## 安装与使用

本目录是构建产物。阶段 5 只会安装通过压力测试的 skills；安装位置需由用户确认。

## 审计轨迹

- [原始候选池](./candidates/)
- [三重验证结果](./verified.md)
- [淘汰清单](./rejected/)
- [整书理解](./BOOK_OVERVIEW.md)
