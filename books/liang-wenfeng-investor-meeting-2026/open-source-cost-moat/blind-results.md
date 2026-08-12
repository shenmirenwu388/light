# Blind Test Results

## 1

- id: 1
- selected_skill: `open-source-cost-moat`
- would_trigger_target: true
- reason: 核心代码准备开放，问题直接检验客户自部署是否会替代托管收入，以及托管业务是否仍有难复制的执行成本壁垒。
- if_triggered_action: 定义开放单元与托管收入目标，拆分代码可复制性和部署、可靠性、运维等执行能力；在同等 SLA 下比较自部署与托管的全生命周期成本，再给出开放、条件开放或暂不开放的结论与可逆试验。

## 2

- id: 2
- selected_skill: `open-source-cost-moat`
- would_trigger_target: true
- reason: 语言信号与目标 skill 的典型触发语高度一致，并明确指出 optimization 与 reliability 可能是开源后仍难复制的护城河。
- if_triggered_action: 将 inference engine、托管收入和客户任务映射，量化性能优化、可靠性、复制时间及运营风险差，设置 hosted revenue 留存与自部署转化阈值后开展小范围开放试验。

## 3

- id: 3
- selected_skill: `open-source-cost-moat`
- would_trigger_target: true
- reason: 问题要求区分“拿到权重后能运行”和“以相同 SLA、相同总成本持续运行”，正是该 skill 判断信息可复制性与执行成本差的核心。
- if_triggered_action: 建立同质量总成本基线，纳入算力、人力、迁移、监控、故障、安全、升级与机会成本，比较客户自部署和 API 服务的单位成本区间、敏感假设及替代阈值。

## 4

- id: 4
- selected_skill: `none (legal/licensing review)`
- would_trigger_target: false
- reason: 用户只询问 Apache-2.0、MIT、GPLv3 的专利授权与传染性差异，属于许可证和法律合规比较，明确落在目标 skill 的边界之外。
- if_triggered_action: 不执行开源成本壁垒检验；改做许可证条款与兼容性审查，并在实际选型时建议法律顾问确认。

## 5

- id: 5
- selected_skill: `vision-action-alignment`
- would_trigger_target: false
- reason: 核心任务是用奖金激励与资源行为审计“AI 普惠”承诺是否可信，而不是判断开放核心信息后商业模式能否持续。
- if_triggered_action: 把普惠承诺改写为可证伪行为，收集跨周期的奖金、预算、排期和主动放弃机会，反推真实优化目标并输出宣称—证据—冲突—修正表。

## 6

- id: 6
- selected_skill: `open-source-cost-moat`
- would_trigger_target: true
- reason: 用户在设计 open-core 加订阅模式，并明确区分易复制的旧算法与难复制的实时威胁数据、云端运营和响应团队，符合信息资产与执行能力拆分场景。
- if_triggered_action: 映射旧版引擎开放范围与订阅收入，验证实时数据、响应速度和云端运营的复制时间、同等质量总成本及风险差；以限定版本或客户群做可逆开放试验，跟踪订阅留存、支持负担和外部采用。
