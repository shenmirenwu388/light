# 《富爸爸穷爸爸》系列核心术语候选（阶段 1）

> 提取范围：合集 9 册。定义按作者在书中的特定用法归纳；`source_quote` 均不超过 150 字。工作文本行号用于审计定位，不代表原出版物页码。

```yaml
- id: g01
  title: 资产
  term: 资产
  type: term
  source_chapter: "《富爸爸，穷爸爸》第二课：为什么要教授财务知识（工作文本 L900-L906）"
  source_quote: |
    “资产就是能把钱放进你口袋里的东西。”
  author_definition: |
    能持续产生正向现金流、把钱放进所有者口袋的东西；判断重点是实际现金流方向。
  key_distinction: |
    ≠ 会计、银行或日常语言中凡“拥有且有价值”的财产。自住房、汽车等若持续造成现金流出，不能仅凭名称算作本书意义的资产。
  why_it_matters: |
    这是全系列判断投资、经营“自己的事业”和实现财务自由的基础定义；若按名称而非现金流判断，后续方法会整体失真。
  summary: |
    作者把资产操作化为现金流入口，刻意舍弃复杂的会计定义。
  tags: [term, core-concept, cash-flow, book-1]

- id: g02
  title: 负债
  term: 负债
  type: term
  source_chapter: "《富爸爸，穷爸爸》第二课：为什么要教授财务知识（工作文本 L908）"
  source_quote: |
    “负债是把钱从你口袋里取走的东西。”
  author_definition: |
    会持续造成利息、维护、税费或其他净现金流出的东西。
  key_distinction: |
    ≠ 只按法律债务或资产负债表右栏认定。一个被销售人员称作“投资”的项目，只要持续抽走个人现金，也按本书的负债逻辑审视。
  why_it_matters: |
    它与“资产”构成二元诊断尺，防止把消费、住房情结或升值预期误当成当期财务能力。
  summary: |
    负债的核心不是标签，而是它对个人现金流的净影响。
  tags: [term, core-concept, cash-flow, book-1]

- id: g03
  title: 现金流
  term: 现金流
  type: term
  source_chapter: "《富爸爸，穷爸爸》第五课：富人的投资（工作文本 L1425-L1447）"
  source_quote: |
    “‘现金流’游戏设计的目的，是为了帮助人们了解金钱是如何运动的。”
  author_definition: |
    钱在收入表、支出、资产栏和负债栏之间流动的方向与模式；作者尤其关注资产带来的月现金流能否超过月支出。
  key_distinction: |
    ≠ 某一时点的存款余额，也不只是企业财报中的现金流量表；它是观察个人财务行为回路的动态地图。
  why_it_matters: |
    系列所有“资产—负债”“象限”“投资者”和“退休”判断最终都要落到现金流是否进入个人口袋。
  summary: |
    现金流把收入多少的问题改写为钱从哪里来、往哪里去以及是否可持续的问题。
  tags: [term, core-concept, cash-flow, book-1, series-wide]

- id: g04
  title: 老鼠赛跑
  term: 老鼠赛跑
  type: term
  source_chapter: "《富爸爸，穷爸爸》第一课：富人不为钱工作（工作文本 L587）；第二课（L976-L1064）"
  source_quote: |
    “起床，上班，付账，再起床，再上班，再付账……钱挣得越多，他们就会以更高的开支重复这种循环。”
  author_definition: |
    由恐惧失去收入与欲望升级消费共同驱动的“工作—收入—支出/负债—更需工作”的自我强化循环。
  key_distinction: |
    ≠ 单纯工作忙碌或收入低。高薪者若支出和负债同步膨胀，同样处在老鼠赛跑中。
  why_it_matters: |
    它是系列所要摆脱的核心问题状态，也为现金流审计提供清晰的失败模式。
  summary: |
    老鼠赛跑描述的是对劳动收入依赖不断加深的财务反馈回路。
  tags: [term, failure-pattern, cash-flow, book-1]

- id: g05
  title: 财商
  term: 财商（财务智商）
  type: term
  source_chapter: "《富爸爸，穷爸爸》第四课/第五课（工作文本 L1343-L1371、L1545-L1565）"
  source_quote: |
    “财商是由四个方面的专门知识所构成的：第一是会计……”
  author_definition: |
    会计/财务知识、投资、市场理解和法律（含税务）四类技能的综合，用来识别、创造并保护财务机会。
  key_distinction: |
    ≠ 工资、净资产、学历、数学成绩或一般意义的聪明；它强调多种知识在真实金钱决策中的组合运用。
  why_it_matters: |
    作者把风险差异和机会识别能力主要归因于财商；下游内容若把它泛化为“懂理财”，会丢掉四项能力结构。
  summary: |
    财商是一个跨会计、投资、市场和法律的应用能力组合。
  tags: [term, core-concept, capability, book-1, series-wide]

- id: g06
  title: 自己的事业
  term: 自己的事业
  type: term
  source_chapter: "《富爸爸，穷爸爸》第三课：关注自己的事业（工作文本 L1170-L1231）"
  source_quote: |
    “当我说关注自己的事业时，我的意思是建立自己强大的资产。”
  author_definition: |
    个人持续建设的资产栏及能产生收入的系统，而非他为雇主承担的职业职责。
  key_distinction: |
    ≠ 立刻辞职创业，也 ≠ 当前专业或职位。雇员可以保留职业，同时经营自己的资产栏。
  why_it_matters: |
    该区分连接劳动收入与资产收入，避免把“关注事业”误解为高风险裸辞。
  summary: |
    职业解决当前收入，自己的事业积累未来不依赖本人出勤的资产。
  tags: [term, asset-building, career, book-1]

- id: g07
  title: 现金流象限
  term: 现金流象限（E/S/B/I）
  type: term
  source_chapter: "《富爸爸财务自由之路》第二部分：不同的象限，不同的人们（工作文本 L2743-L3026）"
  source_quote: |
    “正是对这些情感问题的反应方式决定了我们会选择从什么象限中取得收入。”
  author_definition: |
    按主要收入系统区分的四象限：E 雇员、S 自雇者、B 企业所有者、I 投资者。
  key_distinction: |
    ≠ 四种职业或人格标签。同一人可同时从多个象限取得收入；迁移改变的是收入来源、控制方式以及对风险和自由的反应。
  why_it_matters: |
    它是系列从个人理财扩展到创业与投资的总地图，也是讨论收入结构迁移时的共同语言。
  summary: |
    象限描述钱如何产生：依靠个人劳动、个人专业、商业系统或投资资产。
  tags: [term, framework-vocabulary, quadrant, book-2]

- id: g08
  title: 商业系统
  term: 商业系统
  type: term
  source_chapter: "《富爸爸财务自由之路》第三部分：商业系统的三种类型（工作文本 L3203-L3289）"
  source_quote: |
    “你的目标是拥有一个系统，并让人们通过这个系统为你工作。”
  author_definition: |
    能把营销、销售、财会、人员、法律等子系统组织起来，在企业主不持续亲自操作时仍创造收入的整体。
  key_distinction: |
    ≠ 产品、好点子、小企业或老板本人亲力亲为。若离开本人就停转，更接近 S 象限而非作者所说的 B 象限系统。
  why_it_matters: |
    这是 B 象限与自雇的关键分界，也约束“企业所有者”不能只凭营业执照认定。
  summary: |
    系统的价值在可重复运行和降低对所有者个人时间的依赖。
  tags: [term, business-system, quadrant, book-2]

- id: g09
  title: 投资者等级
  term: 投资者的 7 个等级
  type: term
  source_chapter: "《富爸爸财务自由之路》第四部分：投资者的7个等级（工作文本 L3290-L3428）"
  source_quote: |
    “如果你还不是一位长期投资者，那么你应尽快地成为这种人。”
  author_definition: |
    从没有钱投资、借钱消费、储蓄者、“聪明”投资者、长期投资者、老练投资者到资本家，用行为和能力区分投资成熟度的阶梯。
  key_distinction: |
    ≠ 按财富金额或购买产品多少排名；作者强调财务习惯、知识、控制力及创造交易的能力。
  why_it_matters: |
    它防止对所有“买了投资品的人”使用同一种建议，并给能力升级提供阶段语言。
  summary: |
    等级模型用来诊断投资行为成熟度，而不是授予身份优越感。
  tags: [term, investor, maturity-model, book-2]

- id: g10
  title: 投资计划
  term: 投资是计划
  type: term
  source_chapter: "《富爸爸投资指南》第二部分：投资是计划，不是产品或过程（工作文本 L4009-L4050）"
  source_quote: |
    “投资是一个计划，不是一种产品或程序。”
  author_definition: |
    投资是把个人从当前财务位置带到目标位置的个人化方案；股票、债券、房地产等只是计划可选用的工具。
  key_distinction: |
    ≠ 购买某种产品，也 ≠ 追逐当下热门技巧。适合与否取决于目标、资源、时限和所处阶段。
  why_it_matters: |
    该定义阻止下游内容把投资建议简化为产品推荐，并要求先澄清目的。
  summary: |
    先设计目的地和路径，再选择投资工具。
  tags: [term, investment-plan, planning, book-3]

- id: g11
  title: 三层财务计划
  term: 安全、舒适、富有三层计划
  type: term
  source_chapter: "《富爸爸投资指南》第三部分：计划使你致富/怎样设计适合你的方案（工作文本 L4134-L4251）"
  source_quote: |
    “要想成为富人，你需要有三个计划：一个保障安全的计划、一个达到舒适水平的计划和一个致富的计划。”
  author_definition: |
    按生存保障、生活舒适和财富增长递进配置的三套财务目标与投资安排。
  key_distinction: |
    ≠ 用一个高收益方案同时承担全部目标；基础层要先降低生存风险，富有层才承受更高的不确定性。
  why_it_matters: |
    它为风险分层提供系列内部最明确的计划结构，避免用“快速致富”跳过保障基础。
  summary: |
    不同目标需要不同风险预算，三层计划不能混为一谈。
  tags: [term, investment-plan, risk-layering, book-3]

- id: g12
  title: 赢配方
  term: 赢配方
  type: term
  source_chapter: "《富爸爸富孩子，聪明孩子》第二、三部分（工作文本 L4744-L4750、L4992-L5028）"
  source_quote: |
    “一个孩子要在一生中达到职业和财务的成功，需要学习3种基本的赢配方：学习赢配方；职业赢配方；财务赢配方。”
  author_definition: |
    个体反复采用并相信能够获得结果的学习、职业或财务行动模式。
  key_distinction: |
    ≠ 永久有效的成功公式，也 ≠ 父母可直接复制给孩子的标准答案；配方因人而异，并可能随环境变化而过时。
  why_it_matters: |
    该词是本册连接学习方式、自我认知、职业适应和财务教育的核心，必须保留其“可更新模式”含义。
  summary: |
    赢配方是一套暂时有效的个人成功模式，需要被发现、验证和更新。
  tags: [term, education, adaptation, book-4]

- id: g13
  title: 学习赢配方
  term: 学习赢配方
  type: term
  source_chapter: "《富爸爸富孩子，聪明孩子》第三部分：你的孩子需要多少种赢配方（工作文本 L5024-L5040）"
  source_quote: |
    “每个孩子都有自己独立的、独一无二的学习赢配方。”
  author_definition: |
    个体最能保持信心、理解新事物并持续适应变化的学习方式组合。
  key_distinction: |
    ≠ 学校成绩或统一的读写考试路径。成绩不佳可能代表教学方式不匹配，而不等于孩子缺乏智力。
  why_it_matters: |
    家庭财商教育若忽略学习差异，容易把训练变成标签和说教，反而损害学习自信。
  summary: |
    教育重点不是强迫统一方法，而是帮助孩子识别能持续奏效的学习方式。
  tags: [term, education, learning, book-4]

- id: g14
  title: 网络财富
  term: 网络的价值
  type: term
  source_chapter: "《富爸爸商学院》第三部分：人际网络的价值（工作文本 L5719-L5768）"
  source_quote: |
    “一个网络的经济价值是按照指数级上升的，而不是按照算术级上升的。”
  author_definition: |
    由长期关系、信任、信息传播与协作能力形成、可放大个人触达和商业机会的网络资产。
  key_distinction: |
    ≠ 通讯录人数或短期求人办事。作者讨论的是能通过培养他人、分享机会而扩展的关系系统。
  why_it_matters: |
    它说明《商学院》为何把网络营销视为商业教育载体；若只理解成拉人头，会遗漏作者声称的能力训练逻辑。
  summary: |
    网络被视为一种通过关系和协作产生杠杆的无形资产。
  tags: [term, network, relationship-capital, book-5]

- id: g15
  title: 商业教育
  term: 商业教育
  type: term
  source_chapter: "《富爸爸商学院》第二部分：改变人生的商业教育（工作文本 L5453-L5562）"
  source_quote: |
    “虽然诱人的回报计划和产品非常重要，但是，却并不是企业所要考虑的最重要的方面。”
  author_definition: |
    在实际商业环境中训练销售、沟通、领导、团队、财务和承受拒绝等综合能力的教育。
  key_distinction: |
    ≠ 商学院学历，也 ≠ 单一产品知识或销售话术；作者强调通过实践改变人的能力和心态。
  why_it_matters: |
    这是作者评价网络营销机会时的标准：重点不是产品承诺，而是系统究竟能否提供可迁移的教育。
  summary: |
    商业教育在本册中是一种实践性能力训练，而非文凭。
  tags: [term, business-education, capability, book-5]

- id: g16
  title: 销售狗
  term: 销售狗
  type: term
  source_chapter: "《销售狗》第一部分：你是一只销售狗吗/干吗管人叫销售狗（工作文本 L6066-L6185）"
  source_quote: |
    “许多销售人员私底下常说，销售行业的生活简直就是‘狗一样的生活’。”
  author_definition: |
    把销售人员按可观察的动机、沟通和成交风格拟成不同犬种的训练隐喻。
  key_distinction: |
    ≠ 贬称，也 ≠ 不可改变的人格测验。作者意在用类型识别优势、弱点和训练方向。
  why_it_matters: |
    若把犬种当固定身份，下游建议会强化刻板印象；正确用法是形成情境化的销售策略。
  summary: |
    销售狗是一套便于记忆的行为风格语言，重点在训练而非贴标签。
  tags: [term, sales, behavioral-style, book-6]

- id: g17
  title: 五种销售犬型
  term: 五种销售犬型
  type: term
  source_chapter: "《销售狗》第一、二部分：识别狗种/各有各的强项（工作文本 L6186-L6288、L6489-L6535）"
  source_quote: |
    “哪一个品种的销售狗能推销得最多，赚到最多的钱呢？正确的答案是：所有的品种。”
  author_definition: |
    斗犬型重结果和控制，贵宾犬型重形象与关系，吉娃娃型重信息与细节，猎犬型重追踪和坚持，杂种/大狗型重适应与综合。
  key_distinction: |
    ≠ 由生理人格决定的终身类别。一个人可有主导风格，也需借用其他风格或组建互补团队。
  why_it_matters: |
    术语用于选择沟通、跟进和成交方式；不澄清会把模型误用为招聘淘汰或人格判决。
  summary: |
    犬型模型用差异化优势解释为什么不存在唯一正确的销售方式。
  tags: [term, sales, style-model, book-6]

- id: g18
  title: 杠杆
  term: 杠杆
  type: term
  source_chapter: "《富爸爸年轻退休》第二部分：心智的杠杆；第三部分：怎样才能少工作多赚钱（工作文本 L7120-L7207、L7378-L7471）"
  source_quote: |
    “如果想年轻富有地退休，你就需要寻找为自己工作的最好的杠杆。”
  author_definition: |
    用心智、计划、教育、时间、系统、网络或资本，放大个人投入所能产生的结果。
  key_distinction: |
    ≠ 只指借款或保证金等金融杠杆。作者把语言、知识和商业系统也视作杠杆。
  why_it_matters: |
    它是本册“少工作、多赚钱、早退休”的机制词；若只理解成负债，会误读整个论证。
  summary: |
    杠杆泛指让结果不再与个人工时一比一绑定的放大机制。
  tags: [term, leverage, time-freedom, book-7]

- id: g19
  title: 提早退休
  term: 提早退休
  type: term
  source_chapter: "《富爸爸年轻退休》第一部分：为什么要提早退休/我怎样做到提早退休（工作文本 L6857-L7010）"
  source_quote: |
    “那时我47岁，金37岁，我们已经完全获得了财务自由，剩下的时间可以充分享受生活了。”
  author_definition: |
    当资产和系统收入足以支持生活后，从“必须为钱工作”中退出，重新取得时间与选择权。
  key_distinction: |
    ≠ 永久闲置、达到法定退休年龄或仅有一大笔账面净值；核心是持续现金流覆盖生活并拥有选择。
  why_it_matters: |
    该定义把系列终点从财富数字校正为时间自由，也限定衡量进展要看现金流而非年龄。
  summary: |
    提早退休是劳动选择权，而不是停止一切有生产性的活动。
  tags: [term, retirement, financial-freedom, book-7]

- id: g20
  title: 财务自信
  term: 财务自信
  type: term
  source_chapter: "《富爸爸成功故事》第二部分：通过投资树立自信心（工作文本 L7901-L8027）"
  source_quote: |
    “我知道我的收入不依赖任何人，完全掌握在自己手里。在我眼里，没有什么比这个更能树立一个人的自信心了。”
  author_definition: |
    通过小额真实决策、看到现金流结果并复盘而形成的“我能处理金钱问题”的行动信念。
  key_distinction: |
    ≠ 乐观口号、读完一本书后的兴奋或对收益的过度确信；它必须来自可验证的实践反馈。
  why_it_matters: |
    本册以读者故事说明观念如何转为行动；该词能防止把成功故事只当鼓舞性见证。
  summary: |
    财务自信是实践产生的可校准能力感，而不是无证据的自信。
  tags: [term, confidence, practice, book-8]

- id: g21
  title: 真正的投资者
  term: 真正的投资者
  type: term
  source_chapter: "《富爸爸大预言》第二部分：投资与投资者（工作文本 L8955-L9026）"
  source_quote: |
    “投资者通常都是从其投资中获取收益……我必须向他证明资金是在流入，而不是在流出。”
  author_definition: |
    能让投资产生可见资金回流、并具备理解与管理资产能力的人。
  key_distinction: |
    ≠ 参加退休计划、买过基金股票或持续缴款的人。“进行投资”是行为，“成为投资者”在作者用法中要求现金回流与能力。
  why_it_matters: |
    这是《大预言》批评退休制度的关键语义区分，也能阻止把持有产品直接等同于投资能力。
  summary: |
    作者以实际现金流入而非购买动作来检验投资者身份。
  tags: [term, investor, cash-flow, book-9]

- id: g22
  title: 收益确定型与缴费确定型退休金
  term: 收益确定型退休金计划 / 缴费确定型退休金计划
  type: term
  source_chapter: "《富爸爸大预言》第一部分：改变了世界的法案；第二部分：噩梦的开始（工作文本 L8477-L8590、L8756-L8840）"
  source_quote: |
    “DB退休金计划与DC退休金计划的区别主要就在‘收益’与‘缴费’两个词上面，前者明确了收入，而后者则由员工自己投入资金的数额确定。”
  author_definition: |
    前者承诺退休后的给付结果并由雇主承担主要管理责任；后者只确定投入规则，投资表现与退休可用金额风险更多转给个人。
  key_distinction: |
    ≠ 两种名称相近的储蓄账户。核心差异是“承诺收益”与“只规定缴费”，以及风险由谁承担。
  why_it_matters: |
    它是本册制度论证的事实底座；若混淆二者，就无法理解作者为何强调普通雇员被迫承担投资者责任。
  summary: |
    退休制度的改变把部分长期投资和寿命风险从机构转移给个人。
  tags: [term, retirement-system, risk-transfer, book-9]

- id: g23
  title: 金融狂热与金融恐慌
  term: 金融狂热 / 金融恐慌
  type: term
  source_chapter: "《富爸爸大预言》第二部分：投资与投资者（工作文本 L8955-L9027）"
  source_quote: |
    “金融狂热就是失去理智地将现金转换成……资产。”“金融恐慌……是丧失理智地将金融资产套换成现金。”
  author_definition: |
    群体在贪婪驱动下无视价值把现金换成资产，或在恐惧驱动下无视价格把资产集中换回现金的两个极端。
  key_distinction: |
    ≠ 一切上涨或下跌，也不等于可精确预测的时间点；作者描述的是群体判断失灵和资金流向反转。
  why_it_matters: |
    该术语可保留本册有用的行为风险框架，同时避免把作者具体股灾年份预测当作定义的一部分。
  summary: |
    狂热与恐慌是同一群体失智机制在相反现金流方向上的表现。
  tags: [term, market-psychology, risk, book-9]
```

## 覆盖与自检

- 9 册均有至少 1 条可追溯术语：第 1 册 g01–g06；第 2 册 g07–g09；第 3 册 g10–g11；第 4 册 g12–g13；第 5 册 g14–g15；第 6 册 g16–g17；第 7 册 g18–g19；第 8 册 g20；第 9 册 g21–g23。
- 共 23 条，低于“超过 30 条可能收录一般词汇”的警戒线。
- 每条均含 `author_definition`、`key_distinction`、`why_it_matters`、不超过 150 字的 `source_quote`、分册章节及工作文本行号。
- 本文件只建立共享词典候选，不进行三重验证、不构造 skill、不建立跨 skill 链接。
