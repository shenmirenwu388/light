# 阶段 1 候选池：反例 / 失败模式

> 提取视角：作者明确警告的失败模式、反面典型与心理陷阱。仅做候选汇总，不在本阶段筛选或写成 skill。引文均控制在 150 字以内。

```yaml
- id: ce01
  title: 恐惧—欲望驱动的老鼠赛跑
  type: counter-example
  source_chapter: 《富爸爸，穷爸爸》·第二章·避开人一生中最大的陷阱
  source_quote: |
    “起床，上班，付账，再起床，再上班，再付账……他们的生活就是在无穷尽地为这两种感觉而奔忙：恐惧和贪婪。”
  summary: |
    人用加薪暂时压住缺钱恐惧，又让欲望同步扩大支出，最终收入增长却没有增加自由。
  failure_mode: |
    把工资增长当成财务问题的根治方案，收入越高，生活方式和固定负担越重。
  mechanism: |
    恐惧触发工作，收入触发消费欲望；两种情绪轮流接管决策，使人不再检查长期现金流结构。
  warning_signs:
    - 每次加薪后固定支出也随之上升
    - 一停工就无法支付账单
    - 只问如何赚更多，不问钱流向哪里
  bound_to:
    - 个人现金流审计
    - 首先支付自己
  tags: [counter-example, cashflow, fear, desire]

- id: ce02
  title: 把自住房标签误当资产
  type: counter-example
  source_chapter: 《富爸爸，穷爸爸》·第三章·为什么要教授财务知识
  source_quote: |
    “他们落入了‘老鼠赛跑’的陷阱……他们最大的‘资产’——房子……公司可提供‘账单合并’。”
  summary: |
    只因拥有房产就称其为资产，会掩盖按揭、税费、维护和再融资造成的持续现金流出。
  failure_mode: |
    按社会称谓、所有权或预期升值判断资产，不按当期净现金流判断。
  mechanism: |
    房屋带来的身份满足和账面估值遮蔽了真实支出；升值预期又诱发追加借款，使负债循环加深。
  warning_signs:
    - “资产”每月只产生还贷和维护支出
    - 依靠房价上涨才能证明交易合理
    - 用房屋再融资偿还消费账单
  bound_to:
    - 资产负债判定
    - 购房现金流分析
  tags: [counter-example, asset, liability, housing]

- id: ce03
  title: 先消费奢侈品再建立资产
  type: counter-example
  source_chapter: 《富爸爸，穷爸爸》·第四章·关注自己的事业
  source_quote: |
    “穷人和中产阶级会先买下……奢侈品，因为他们想看上去很富有……实际上他们已深陷贷款的陷阱之中。”
  summary: |
    为展示富有而用工资或借款购买奢侈品，会把可用于建资产的钱变成长期负担。
  failure_mode: |
    在资产现金流尚未形成前，以消费信贷维持富裕形象。
  mechanism: |
    社会比较提供即时奖励，而本金、利息和机会成本延后显现，导致资产栏长期得不到积累。
  warning_signs:
    - 用贷款购买非生产性消费品
    - 购买理由集中在“别人怎么看”
    - 资产收入不足以覆盖奢侈品成本
  bound_to:
    - 个人资产栏建设
    - 延迟满足决策
  tags: [counter-example, consumption, debt, status]

- id: ce04
  title: 象限标签保证成功的幻觉
  type: counter-example
  source_chapter: 《富爸爸财务自由之路》·第一部分·为什么不找一份工作
  source_quote: |
    “在这四个象限中你能够变得很富有，也可能变得很贫穷……处在某一个或另一个象限中并不能确保你在财务上获得成功。”
  summary: |
    从 E/S 转到 B/I 并不会自动带来财富；象限只是收入系统，不能代替能力、资本和执行。
  failure_mode: |
    把更换身份或收入来源当成成功保证，未经准备就辞职、创业或投资。
  mechanism: |
    分类模型容易被误读为价值等级，使人忽略同一象限内部巨大的经营质量与风险差异。
  warning_signs:
    - 用“进入右象限”替代商业可行性分析
    - 没有现金缓冲就中断原收入
    - 只改变头衔，未改变系统能力
  bound_to:
    - 现金流象限迁移
    - 低风险迁移实验
  tags: [counter-example, cashflow-quadrant, identity, transition]

- id: ce05
  title: 无经验跨象限硬闯
  type: counter-example
  source_chapter: 《富爸爸财务自由之路》·第一部分·为什么不找一份工作
  source_quote: |
    “他这时要做的却是试图在‘S’这个他没有任何知识和经验的象限……获取成功……这些事业相继都失败了。”
  summary: |
    在原象限成功形成的自信，可能掩盖新象限需要完全不同的技能、心理承受力和支持系统。
  failure_mode: |
    把职业成就直接外推为创业能力，在陌生象限投入大部分积蓄。
  mechanism: |
    既有身份产生能力错觉；缺少小额试验和导师反馈时，错误会在全额下注后才暴露。
  warning_signs:
    - 新领域没有实践记录或可靠导师
    - 首次尝试就投入毕生积蓄
    - 失败后只归因于运气或环境
  bound_to:
    - 象限迁移准备度评估
    - 小额试错
  tags: [counter-example, transition, experience, concentration-risk]

- id: ce06
  title: 自雇者拒绝授权导致耗竭
  type: counter-example
  source_chapter: 《富爸爸财务自由之路》·第三部分·商业系统的三种类型
  source_quote: |
    “大多数企业在第一个五年中失败的原因是缺少经验和资金……第二个五年中失败的原因则……是缺少精力。”
  summary: |
    企业若持续依赖创始人亲力亲为，即便渡过资金危机，也可能因精力枯竭而失败。
  failure_mode: |
    把“没人能比我做好”当作长期经营原则，拒绝授权、流程化和培养团队。
  mechanism: |
    决策、交付和监督都集中到一个人，业务增长同时放大其工时与压力，形成不可扩展的单点故障。
  warning_signs:
    - 创始人休息时业务立即停摆
    - 所有关键决定必须由同一人批准
    - 长期过劳且没有继任者
  bound_to:
    - 商业系统建设
    - 团队杠杆评估
  tags: [counter-example, self-employed, delegation, burnout]

- id: ce07
  title: 追逐投资产品而没有计划
  type: counter-example
  source_chapter: 《富爸爸投资指南》·第二部分·投资是计划，不是产品或过程
  source_quote: |
    “投资不是产品……投资是一项计划，是使你从财务起点到达财务终点的计划。”
  summary: |
    直接问“买什么”会把手段当目标，忽略期限、现金流需求、风险容量和退出条件。
  failure_mode: |
    依据热门产品、销售话术或他人收益下单，却说不清自己的财务终点。
  mechanism: |
    产品具体、容易比较，计划抽象且需自我约束；人因此用购买动作代替目标设计。
  warning_signs:
    - 先挑产品后定义目标
    - 不知道资金何时需要使用
    - 没有退出、再平衡或损失上限
  bound_to:
    - 三层投资计划
    - 投资产品筛选
  tags: [counter-example, investing, planning, product-bias]

- id: ce08
  title: 追逐快速无风险致富窍门
  type: counter-example
  source_chapter: 《富爸爸投资指南》·第二部分·选择
  source_quote: |
    “他们力图寻找快速、简单、不冒风险又舒服的致富之路……更多的时候，他们全盘皆输。”
  summary: |
    同时承诺高回报、低风险、快速和轻松的方案迎合愿望，却通常通过隐瞒风险获客。
  failure_mode: |
    为避免学习与不适，寻找可以复制的秘诀，把尽调让位于“轻松致富”的承诺。
  mechanism: |
    安全需求与财富欲望发生冲突时，人倾向相信兼得叙事，并忽略概率、成本和能力门槛。
  warning_signs:
    - 宣称高收益且几乎无风险
    - 催促跳过学习和尽调
    - 主要证据是少数成功故事
  bound_to:
    - 投资风险拆解
    - 投资尽调
  tags: [counter-example, get-rich-quick, risk, due-diligence]

- id: ce09
  title: 暴富后沿用旧的金钱习惯
  type: counter-example
  source_chapter: 《富爸爸投资指南》·第二部分·你眼中的世界是什么样的
  source_quote: |
    “一个人突然拥有很多钱，而后破产，是因为他们……仍沿用过去一贯的方式来管理钱。”
  summary: |
    一次性财富不能替代管理能力；原有消费、控制和风险习惯会在更大资金规模下被放大。
  failure_mode: |
    把资金增加误认为财务能力增加，在暴富后维持原有决策系统。
  mechanism: |
    财富规模变化快于认知、流程和团队升级，旧习惯以更大金额重复，错误的破坏力随之放大。
  warning_signs:
    - 收入暴增后立即扩大生活方式
    - 没有现金管理和资产配置规则
    - 拒绝承认新规模需要新能力
  bound_to:
    - 财富承接计划
    - 现金流管理
  tags: [counter-example, windfall, money-management, habits]

- id: ce10
  title: 单一标准压制孩子天赋
  type: counter-example
  source_chapter: 《富爸爸富孩子，聪明孩子》·第一部分·你的孩子是天才吗
  source_quote: |
    “学校体制不是去发现每个孩子身上不同的天赋，而是把他们简单地放在同一个标准下去比较。”
  summary: |
    以单一学业尺度给孩子贴上“不聪明”标签，会伤害自我认知并压制其真正的学习优势。
  failure_mode: |
    把考试表现等同于整体能力，用同一种教学方式和比较标准评价所有孩子。
  mechanism: |
    权威评价被孩子内化为身份判断；反复比较降低探索意愿，使未被承认的天赋得不到练习。
  warning_signs:
    - 孩子说“我天生就不行”
    - 只奖励一种成绩或学习方式
    - 兴趣和动手优势长期被忽略
  bound_to:
    - 儿童学习优势诊断
    - 家庭财商教育
  tags: [counter-example, education, children, labeling]

- id: ce11
  title: 惩罚错误造成行动回避
  type: counter-example
  source_chapter: 《富爸爸富孩子，聪明孩子》·第一部分·你的孩子是天才吗
  source_quote: |
    “假如你害怕犯错误，你就不会去做任何事……正是害怕犯错误阻止了人们去采取行动。”
  summary: |
    若学习环境把犯错等同于愚蠢或失败，孩子会优化“看起来正确”，而非通过尝试获得能力。
  failure_mode: |
    只奖励标准答案并惩罚试错，使学习者逃避未知任务和真实决策。
  mechanism: |
    羞耻与惩罚把错误成本放大，促使人选择低难度、可预测活动，行动反馈链因此中断。
  warning_signs:
    - 不确定答案时宁可沉默
    - 只做确定能得高分的任务
    - 犯错后先隐瞒而不是复盘
  bound_to:
    - 小额实践与复盘
    - 非说教式财商练习
  tags: [counter-example, error, learning, action]

- id: ce12
  title: 把过时的赢配方强加给孩子
  type: counter-example
  source_chapter: 《富爸爸富孩子，聪明孩子》·第二部分·给你的孩子力量
  source_quote: |
    “他们教给孩子的‘赢配方’甚至没有给自己带来成功……不认为是他们的‘赢配方’阻止了他们的成功。”
  summary: |
    父母可能把自身时代形成、已经失效的成功路径，当成孩子唯一正确的道路。
  failure_mode: |
    不检查环境变化和孩子差异，反复强化“好成绩—稳定工作”这一单一路径。
  mechanism: |
    配方与父母身份绑定，承认失效会产生心理痛苦，于是失败被归咎于孩子不够努力。
  warning_signs:
    - 只允许一种职业或收入路径
    - 结果不佳时只要求更用力重复
    - 不愿测试配方背后的假设
  bound_to:
    - 家庭教育假设审计
    - 儿童财商练习设计
  tags: [counter-example, parenting, formula, rigidity]

- id: ce13
  title: 把理论学习误当商业能力
  type: counter-example
  source_chapter: 《富爸爸商学院》·第二部分·改变人生的商业教育
  source_quote: |
    “技巧可以让你成为一个富人，而纯粹的理论根本做不到这一点。”
  summary: |
    只学习商业概念而不练销售、现金流、领导和协作，会产生“知道即会做”的错觉。
  failure_mode: |
    用课程、证书和术语积累代替真实客户、成交和团队实践。
  mechanism: |
    理论反馈清晰且风险低，真实商业反馈包含拒绝与损失；人自然偏向前者并高估迁移效果。
  warning_signs:
    - 能解释概念但没有完成过交易
    - 持续上课却回避客户接触
    - 用证书证明执行能力
  bound_to:
    - 商业能力训练
    - 销售行动练习
  tags: [counter-example, business-education, theory, practice]

- id: ce14
  title: 以不会推销为傲
  type: counter-example
  source_chapter: 《富爸爸商学院》·第三部分·培养个人推销技巧
  source_quote: |
    “很多人说：‘我不愿意推销。’……如果你不能推销，你就很难成为一个成功的企业家。”
  summary: |
    把推销狭义理解为操纵或低声下气，会让人回避一切影响、沟通和促成决定的训练。
  failure_mode: |
    产品或专业能力不错，却拒绝学习表达价值、询问需求和请求承诺。
  mechanism: |
    对销售身份的负面想象保护了自尊，却切断市场反馈、融资、招募和成交渠道。
  warning_signs:
    - 认为好产品会自动被发现
    - 害怕提出成交请求
    - 把沟通失败完全归咎于客户
  bound_to:
    - 推销能力训练
    - 价值沟通
  tags: [counter-example, sales, communication, avoidance]

- id: ce15
  title: 被身边人的安全观拖回原路
  type: counter-example
  source_chapter: 《富爸爸商学院》·第二部分·周围人的影响
  source_quote: |
    “穷人和中产阶层往往劝你寻求安全，而不是寻求自由。”
  summary: |
    长期只听取与旧生活方式一致的意见，会让迁移计划在社会压力下逐渐消失。
  failure_mode: |
    把亲友的关心直接当作专业判断，因害怕不被认同而停止合理实验。
  mechanism: |
    所属群体通过赞同和嘲讽维持共同规范；改变收入方式会被体验为对群体身份的背离。
  warning_signs:
    - 建议者没有目标领域经验
    - 每个新尝试都被“稳定最好”终止
    - 决策目标变成避免亲友反对
  bound_to:
    - 支持网络构建
    - 象限迁移实验
  tags: [counter-example, social-network, conformity, security]

- id: ce16
  title: 用固定狗种给销售人员贴标签
  type: counter-example
  source_chapter: 《销售狗》·第一部分·识别狗种
  source_quote: |
    “你可能拥有一种占主导地位的狗的个性，但这并不意味着你不能学习其他狗的技巧。”
  summary: |
    销售风格分类若被当作固定人格，会从诊断工具变成能力边界，为不练弱项提供借口。
  failure_mode: |
    用“我就是这种类型”拒绝适应客户、场景和销售阶段。
  mechanism: |
    标签降低理解复杂性的成本，也保护自我形象；人于是只重复舒适行为，弱项长期不获训练。
  warning_signs:
    - 用类型解释所有失败
    - 客户变化但沟通方式不变
    - 把不擅长说成不可能学习
  bound_to:
    - 销售风格诊断
    - 情境化沟通策略
  tags: [counter-example, sales-style, labeling, adaptability]

- id: ce17
  title: 只催成交导致销售人员崩溃
  type: counter-example
  source_chapter: 《销售狗》·第三部分·发挥你的强项
  source_quote: |
    “主人若总是批评自己的狗……最终面对他的必将是一群恶毒野蛮的动物。”
  summary: |
    管理者若只追问成交数字并持续数落失败，会放大羞耻和焦虑，破坏销售者的长期状态。
  failure_mode: |
    用持续批评替代快速反馈、问题诊断和恢复性行动。
  mechanism: |
    销售本已包含高频拒绝，惩罚式管理把单次失败解释成身份失败，降低尝试次数和忠诚度。
  warning_signs:
    - 复盘只问“成交几笔”
    - 团队隐瞒坏消息
    - 销售者长期愤怒、绝望或离职
  bound_to:
    - 销售团队辅导
    - 拒绝后复盘
  tags: [counter-example, sales-management, criticism, burnout]

- id: ce18
  title: 操纵客户引发防御
  type: counter-example
  source_chapter: 《销售狗》·第三部分·狩猎——销售狗的“蹭蹭”周旋套路
  source_quote: |
    “千万不要试图操纵目标客户，他们可以感觉得到……销售是交友，是建立关系而不是一场智力决斗。”
  summary: |
    把销售当成击败客户的技巧竞赛，会牺牲信任并诱发抗拒，即使短期成交也损害长期关系。
  failure_mode: |
    用设套、施压和信息优势迫使客户表态，而不理解其真实需要。
  mechanism: |
    客户感知控制威胁后会保护自主权；成交动作越强，心理反抗和买后后悔越大。
  warning_signs:
    - 提问意在把客户逼到预设答案
    - 客户签字时继续追加压力
    - 只关心本次订单而非后续关系
  bound_to:
    - 需求式销售
    - 成交时机判断
  tags: [counter-example, sales, manipulation, trust]

- id: ce19
  title: 用信用卡杠杆盲目买房
  type: counter-example
  source_chapter: 《富爸爸年轻退休》·第一部分·我怎样做到提早退休
  source_quote: |
    “我从来没有建议任何人用信用卡购置房地产……这极其危险！一些用信用卡投资房地产的人已经破产。”
  summary: |
    把“好债务”口号脱离现金流、成本和风险能力，会把高息短期债务错误套到长期不确定资产上。
  failure_mode: |
    未经训练就刷爆信用卡投资房地产，把高杠杆等同于快速致富。
  mechanism: |
    杠杆放大收益的叙事遮蔽了期限错配、高利率、空置和价格下跌；现金流一断即触发连锁违约。
  warning_signs:
    - 用循环信用支付首付或持有成本
    - 没有空置与利率上升压力测试
    - 把“债务”自动归类为优良债务
  bound_to:
    - 债务杠杆评估
    - 房地产现金流分析
  tags: [counter-example, leverage, credit-card, real-estate]

- id: ce20
  title: 把杠杆当成单向放大器
  type: counter-example
  source_chapter: 《富爸爸年轻退休》·第二部分·你怎样才能提早退休
  source_quote: |
    “杠杆本身就像一把双刃剑……可以运用杠杆加快致富步伐，也可能因为错误使用杠杆而加重财务困难。”
  summary: |
    只计算杠杆带来的上行，不计算下行、追索、期限和流动性，会让小误差迅速变成生存危机。
  failure_mode: |
    在没有安全边际、专业能力和退出条件时扩大债务、人员或资本杠杆。
  mechanism: |
    杠杆同时放大正确与错误；固定偿付义务不会随收益下降，负反馈因此呈非线性恶化。
  warning_signs:
    - 方案只展示乐观收益
    - 单一资产下跌就无法偿付
    - 没有去杠杆触发条件
  bound_to:
    - 杠杆风险审计
    - 退休计划压力测试
  tags: [counter-example, leverage, downside, risk]

- id: ce21
  title: 失败记忆压制再次梦想
  type: counter-example
  source_chapter: 《富爸爸年轻退休》·第一部分·怎样致富并提早退休
  source_quote: |
    “我害怕自己再次失败，不愿遭受梦想失败后所带来的伤害……并不是自己不愿再次梦想。”
  summary: |
    过往失败若被解释为身份否定，会让人用争论、拖延和“现实主义”掩饰对再次行动的恐惧。
  failure_mode: |
    因一次重大损失全面放弃长期目标，不再区分原计划中可修正的假设。
  mechanism: |
    回避能暂时减少羞耻和痛苦，于是大脑强化“不再尝试”；失败经验也无法转化为新计划输入。
  warning_signs:
    - 讨论目标时反复强调过去受伤
    - 未复盘就否定整条路径
    - 用争辩替代小规模新实验
  bound_to:
    - 失败复盘
    - 长期财务计划重启
  tags: [counter-example, failure, avoidance, planning]

- id: ce22
  title: 恐惧导致销售恶性循环
  type: counter-example
  source_chapter: 《富爸爸成功故事》·第三部分·该出手时就出手
  source_quote: |
    “推销的时候总是小心翼翼、诚惶诚恐，结果适得其反，销售业绩反而不断下跌。于是，我陷入了这种恶性循环之中。”
  summary: |
    对贫穷的恐惧会让销售者过度在意单次结果，表现紧张保守，反而降低成交并强化恐惧。
  failure_mode: |
    把每次销售当成财务生存审判，因害怕失去而缩手缩脚。
  mechanism: |
    高威胁感降低倾听与灵活性；业绩下滑又验证“我不行”，形成自我强化回路。
  warning_signs:
    - 单次拒绝显著影响后续表现
    - 因急需成交而不敢提出明确请求
    - 收入下降后进一步减少行动
  bound_to:
    - 销售情绪管理
    - 行动量复盘
  tags: [counter-example, sales, fear, vicious-cycle]

- id: ce23
  title: 骄傲地包办所有专业工作
  type: counter-example
  source_chapter: 《富爸爸成功故事》·第三部分·该出手时就出手
  source_quote: |
    “我没有请顾问，没有请律师，甚至连会计都没有……结果，我输得很惨。”
  summary: |
    创业者因骄傲或节省成本拒绝专业支持，会在会计、法律和经营盲区重复付出更大代价。
  failure_mode: |
    把事事亲为当作能力证明，在不擅长的领域独自作出高影响决策。
  mechanism: |
    承认不懂威胁自我形象；缺少外部校正后，同一错误会跨项目复制。
  warning_signs:
    - 没有会计、法律或行业顾问
    - 同类失败连续出现
    - 认为求助等于无能
  bound_to:
    - 专业团队组建
    - 能力圈判断
  tags: [counter-example, entrepreneurship, advice, overconfidence]

- id: ce24
  title: 盲目冒险替代投资研究
  type: counter-example
  source_chapter: 《富爸爸成功故事》·第三部分·金钱是善的根源
  source_quote: |
    “我的想法是，如果我付了X，最后以Y把它卖掉，那就一切都OK了。这纯属自己在那儿‘盲目地冒险’。”
  summary: |
    只凭买卖价差想象收益，忽略用途、需求、成本、融资与退出，是把投机冲动伪装成投资。
  failure_mode: |
    未完成基础调查就投入资金，依赖未来有人以更高价格接盘。
  mechanism: |
    简单价差叙事压缩了复杂变量；上涨预期使人低估持有成本和不可控障碍。
  warning_signs:
    - 收益模型只有买价和卖价
    - 不知道谁会购买或使用资产
    - 没有可验证的信息来源
  bound_to:
    - 投资尽调
    - 信息化风险判断
  tags: [counter-example, investing, speculation, due-diligence]

- id: ce25
  title: 用漂亮说辞掩盖财务真相
  type: counter-example
  source_chapter: 《富爸爸大预言》·第一部分·法律改变，未来改变
  source_quote: |
    “告诉我，也告诉你们自己真实的情况，你们可能快要破产了……实际上是用员工的薪水来维持公司的运转。”
  summary: |
    管理者若用增长故事掩盖逾期应收、欠薪和欠税，会错过止损窗口并把损失转嫁给利益相关者。
  failure_mode: |
    不承认现金流危机，把应收账款当现金，把拖欠义务当临时周转。
  mechanism: |
    自尊和沉没成本促使管理者选择性解释报表；坏消息延迟暴露后，偿付缺口持续扩大。
  warning_signs:
    - 应收账款长期逾期仍按全额计算
    - 拖欠工资、税款或供应商款项
    - 用销售增长回避现金流问题
  bound_to:
    - 企业现金流审计
    - 财务真相核查
  tags: [counter-example, business, cashflow, denial]

- id: ce26
  title: 不懂装懂阻断求助
  type: counter-example
  source_chapter: 《富爸爸大预言》·第一部分·法律改变，未来改变
  source_quote: |
    “撒谎和不懂装懂却犯了一个严重错误……尽快说出事情的真相，尽快向别人寻求帮助，更加谦逊。”
  summary: |
    假装掌握超出能力圈的事情，会让问题失去外部校正，并使错误在组织中扩散。
  failure_mode: |
    为维护聪明形象隐瞒无知、拒绝求助，在关键财务或经营问题上继续拍板。
  mechanism: |
    身份防御带来短期体面，却阻断信息输入；团队也会因领导者示范而隐瞒问题。
  warning_signs:
    - 无法解释数字却拒绝专家复核
    - 坏消息被包装或延后
    - 团队不敢说“不知道”
  bound_to:
    - 能力圈判断
    - 专业意见调用
  tags: [counter-example, overconfidence, honesty, help-seeking]

- id: ce27
  title: 把退休安全完全外包给制度
  type: counter-example
  source_chapter: 《富爸爸大预言》·第二部分·个人的财务设想
  source_quote: |
    “问题在于，你们这一代人只有等到退休之后，才能明白那些退休计划是不是真正有用。”
  summary: |
    只依赖雇主、政府或单一退休账户，会把验证时点推迟到最难纠错的晚年。
  failure_mode: |
    不审计退休制度的回报、费用、通胀、市场和政策假设，把缴费等同于结果保证。
  mechanism: |
    制度名称提供安全感，长期期限又隐藏反馈；参与者在数十年后才看到资金缺口，恢复劳动能力却已下降。
  warning_signs:
    - 退休计划只有一个收入来源
    - 从未做过通胀或市场下跌压力测试
    - 不知道费用、领取条件和政策风险
  bound_to:
    - 退休制度假设审计
    - 多来源退休现金流
  tags: [counter-example, retirement, dependency, stress-test]
```

## 自检

- [x] 覆盖 9 个内容单元，每册 3 条，共 27 条
- [x] 每条都有 `failure_mode`、`mechanism`、`warning_signs`、`bound_to`
- [x] 每条都有具体分册与章节
- [x] 每段原文引用不超过 150 字
- [x] 未在阶段 1 做筛选、跨单元链接或 skill 构造
