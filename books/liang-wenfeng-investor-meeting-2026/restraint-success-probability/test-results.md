# 压力测试报告：restraint-success-probability

- 测试方式：独立子代理盲测；测试代理只读取 `SKILL.md` 和原始请求，不读取 `test-prompts.json`
- 用例数：7
- 结果：7/7 通过（100%）
- 诱饵误触发：0

| 用例 | 类型 | 盲测判定 | 结果 |
|---|---|---|---|
| should-trigger-01 | 应触发 | 触发本 Skill | 通过 |
| should-trigger-02 | 应触发 | 触发本 Skill | 通过 |
| should-trigger-03 | 应触发 | 触发本 Skill | 通过 |
| should-not-trigger-01 | 愿景审计诱饵 | 转交 `vision-action-alignment` | 通过 |
| should-not-trigger-02 | 定价诱饵 | 转交 `sustainable-elasticity-pricing` | 通过 |
| should-not-trigger-03 | 合规诱饵 | 拒绝把法定义务作为可让利益 | 通过 |
| edge-01 | 现金存续边界 | 先守存续约束，再由 `open-source-cost-moat` 检验商业基础 | 通过 |

结论：对“战略克制”与无条件让利、合规退让的区分有效，可交付。
