from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUT = "输出/任职总结融合稿/李楠任职以来工作总结及意见建议（上报融合稿）.docx"


def set_east_asia_font(run, font_name):
    run.font.name = font_name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), font_name)


def set_paragraph_format(paragraph, first_line=True, before=0, after=6, line=1.1):
    fmt = paragraph.paragraph_format
    fmt.space_before = Pt(before)
    fmt.space_after = Pt(after)
    fmt.line_spacing = line
    if first_line:
        fmt.first_line_indent = Inches(0.32)


def add_paragraph(doc, text, first_line=True, bold_prefix=None):
    paragraph = doc.add_paragraph()
    set_paragraph_format(paragraph, first_line=first_line)
    if bold_prefix and text.startswith(bold_prefix):
        run = paragraph.add_run(bold_prefix)
        set_east_asia_font(run, "宋体")
        run.font.size = Pt(11)
        run.bold = True
        rest = paragraph.add_run(text[len(bold_prefix):])
        set_east_asia_font(rest, "宋体")
        rest.font.size = Pt(11)
    else:
        run = paragraph.add_run(text)
        set_east_asia_font(run, "宋体")
        run.font.size = Pt(11)
    return paragraph


def add_heading(doc, text, level=1):
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.keep_with_next = True
    paragraph.paragraph_format.first_line_indent = None
    if level == 1:
        paragraph.paragraph_format.space_before = Pt(16)
        paragraph.paragraph_format.space_after = Pt(8)
        size = 16
        color = RGBColor(46, 116, 181)
    else:
        paragraph.paragraph_format.space_before = Pt(12)
        paragraph.paragraph_format.space_after = Pt(6)
        size = 13
        color = RGBColor(31, 77, 120)
    run = paragraph.add_run(text)
    set_east_asia_font(run, "黑体")
    run.font.size = Pt(size)
    run.font.color.rgb = color
    run.bold = True
    return paragraph


def add_footer(section):
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = footer.add_run("李楠任职以来工作总结及意见建议")
    set_east_asia_font(run, "宋体")
    run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(102, 102, 102)


def build():
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)
    section.header_distance = Inches(0.492)
    section.footer_distance = Inches(0.492)
    add_footer(section)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "宋体"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
    normal.font.size = Pt(11)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_after = Pt(6)
    title.paragraph_format.line_spacing = 1.1
    run = title.add_run("任职以来工作总结、发展建议及相关问题思考汇报")
    set_east_asia_font(run, "黑体")
    run.font.size = Pt(18)
    run.bold = True

    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle.paragraph_format.space_after = Pt(14)
    run = subtitle.add_run("李楠")
    set_east_asia_font(run, "宋体")
    run.font.size = Pt(11)

    intro = (
        "本人于2021年8月被聘任为业务部院感护理主管。任职以来，在中心领导的关心培养和业务部部长的指导帮助下，"
        "在各站点、各科室及同事们的支持配合下，我始终立足基层社区卫生服务中心工作实际，围绕医院感染防控、护理质量管理、"
        "医疗废物与污水监管、辖区民营医疗机构医废转运监管、投诉管理、咨询总机管理、每日工作简报，以及阶段性承担的医疗、"
        "医保和业务部日常事务等工作，认真履职、主动补位、持续改进，努力以稳定、细致、连续的工作保障中心安全运行和服务提升。"
    )
    add_paragraph(doc, intro)
    add_paragraph(
        doc,
        "回顾任职以来的工作，我深切体会到，基层卫生服务中心工作点多、线长、责任重，许多事项看似具体琐碎，实质上都关系到医疗安全、群众体验、单位形象和中心管理效能。现将任职以来主要工作、对中心发展的意见建议以及对妇保入户访视相关问题的个人思考汇报如下。"
    )

    add_heading(doc, "一、任职以来主要工作情况", 1)

    sections = [
        (
            "（一）坚守安全底线，推动疫情防控和院感管理由应急处置向常态治理转变。",
            [
                "任职初期正值新冠疫情防控任务繁重阶段，我参与并推动中心疫情防控和院感管理整体统筹，围绕制度建设、流程梳理、培训考核、督导检查、问题整改等关键环节开展工作。结合社区卫生服务中心点多面广、人员流动性强的实际，协助完善预检分诊、发热哨点管理、员工核酸筛查、健康监测、环境消杀、医疗废物处置和应急处置等制度流程，推动防控工作有章可循、有责可追。",
                "疫情期间，我组织并参与医护人员、护理人员、新员工、安保保洁等不同岗位人员的院感防控、个人防护、穿脱防护用品、消毒隔离和应急处置培训考核，积极参与核酸采样、疫苗接种、区域筛查和隔离点保障等任务，多次担任区域核酸采样点位组长，并为失能半失能、居家隔离人员提供上门核酸采集服务。",
                "疫情防控转段后，我将疫情期间形成的严谨流程、台账管理、闭环整改和分层培训方法转化为常态化院感管理机制。三年述职材料统计，累计开展院感防控督查340次，整改潜在问题254项；2023年开展院感督查12轮48次，整改47项问题；2024年开展督导9次，整改61项问题；2025年开展专项督导11次，整改41项问题，均实行台账管理和闭环销号。中心多年保持无医院感染暴发事件、无重大院感安全事故，医疗安全基础持续巩固。"
            ],
        ),
        (
            "（二）聚焦质量提升，推动护理管理、队伍建设和特色护理服务协同发展。",
            [
                "护理工作是基层医疗服务的重要窗口。任职以来，我从建章立制入手，参与完善护理工作制度，建立护理层级管理体系，调整护理质控结构和分工，修订护理质量考核标准，推动护理质量检查、护士长例会、问题反馈、整改追踪和再评价形成常态，努力把护理安全风险化解在日常管理中。",
                "在队伍建设方面，我坚持把培训和人才培养作为护理质量提升的基础。2021年组织35名在岗护士开展“三基”理论及操作考核，合格率均为100%；2023年开展护理理论讲座28次、技能操作培训10次、应急演练13次，组织全体护士完成老年护理和心肺复苏同质化培训；2024年选派护理人员参加技能进修、全科护士转岗培训和造口治疗师学习；2025年组织39名护理人员完成新版《护理执行手册》、优质护理服务、护理质量管理等培训，持续提升护理队伍专业水平。",
                "在特色护理建设方面，我牵头参与伤口护理门诊建设与常态化运营，制定《伤口/造口诊疗服务管理制度》，选拔10名全科医护人员组建伤口治疗专科小组，开展1.5个月系统培训，完成22次理论授课、7次实操练习、1次理论考核和2次实操考核。2025年三社区伤口护理门诊累计完成伤口处理524例，一社区新增伤口护理门诊后累计完成伤口处理62例，补齐了辖区慢性伤口、创面护理服务短板，提升了居民专科护理服务可及性。",
                "护理团队建设也取得积极成效。2025年，中心护理团队在滨海新区“金锤杯”护理专业职业技能大赛中获得三等奖1项、优秀奖1项；急救技能竞赛中参赛人员取得小组赛第二名、第四名，并有1人晋级新区总决赛；计免科普作品《麻腮风疫苗大揭秘：哪吒敖丙抗体变身记》荣获天津市三等奖、滨海新区一等奖，展现了中心医护队伍持续提升的专业能力和良好形象。"
            ],
        ),
        (
            "（三）坚持规范监管，守住医疗废物、污水排放和公共卫生环保安全底线。",
            [
                "任职以来，我负责中心医疗废物签约招标管理、医废中转站运行管理、辖区民营医疗机构医疗废物接收转运监管，以及污水监测招标和日常监管。围绕医疗废物分类、收集、暂存、交接、转运、系统上报和台账归档等环节，持续完善流程、开展督查、督促整改，保障医废管理全链条可追溯。",
                "在辖区民营医疗机构医废监管方面，2023年签约管理19家民营医疗机构，2024年续签19家，2025年与21家民营医疗机构签订医疗废物处置三方协议；每周抽查危险废物综合监管信息系统转运信息，及时协调解决转运环节问题。2025年中心顺利通过滨海新区环境局、生态城环境局专项检查，无违规问题。",
                "污水监测方面，2024年原环境检测公司无法继续履约后，我及时推进重新招标更换检测机构，保障监测工作不断档；2025年完成环境检测服务重新招标并签订正式合同，监督第三方检测单位每季度完成各站点污水检测，确保报告及时反馈、资料归档规范、排放指标稳定达标。"
            ],
        ),
        (
            "（四）强化源头治理，推动投诉管理和咨询服务从被动处置向主动服务转变。",
            [
                "2022年起，我承担中心投诉管理工作，并逐步建立投诉工单受理、登记、转办、核查、回复、整改、回访、复盘的闭环管理模式。针对12345热线中计免、儿保、妇保、体检、医保政策、云药房等咨询较多，群众因电话无人接听、咨询口径不统一、流程不清楚而转化为投诉的问题，我建议中心设立咨询总机，统一受理和回复居民咨询，减少群众多头拨打、反复转接和无人接听造成的不良体验。",
                "日常工作中，我对咨询来电、居民诉求和各类工单投诉实行常态化汇总、分类统计和定期分析，梳理高频问题、薄弱环节和群众集中关切点，针对妇保建册、儿保、预防接种、死亡医学证明办理、云药房线上开药等群众高频事项，通过公众号推送流程攻略，主动前置答疑、前置宣教、前置服务。",
                "从连续数据看，中心投诉治理成效逐步显现。2022年中心网格服务工单总量187件；2023年降至91件，较2022年下降51.3%；2024年总量125件，提示高频业务和咨询衔接仍需优化；2025年总量降至74件，较2024年下降40.8%，其中咨询下降34.8%、投诉下降44.3%，工作流程类下降78.4%、沟通问题类下降50.0%、服务态度类下降25.0%。2025年全年无重大医患纠纷、群体性上访及恶性服务投诉事件，服务矛盾得到有效化解。"
            ],
        ),
        (
            "（五）主动补位担当，保障医疗、医保和部门日常工作不断档。",
            [
                "面对岗位调整、人员休假和阶段性任务叠加等实际情况，我在完成本职工作的同时，多次承担临时代管和补位支撑工作。2023年医疗主管离职后，我协助承担部分医疗主管工作，包括医疗质量相关事务、医师注册变更、执业范围加注、校园健康保障、应急接种、医疗日报和相关材料整理等，尽力保障医疗管理工作不断层。",
                "2024年医保主管休产假期间，我临时承担医保日常管理和事务性处理，每日完成本地、异地、门诊门特等医保对账，按时完成医保点数确认、清算表下载核对、疑点数据和拒付信息核查，处理医保相关文件30余项，参加医保会议10余次并及时传达政策要求，完成专项自查和自查自纠，配合迎接医保飞行检查，所负责范围未发现问题。2025年1月继续承担医保重点事项，完成260条第三方检验检查项目医保备案，并续签糖尿病门诊慢特病按人头总额付费合作协议，保障医保工作平稳衔接。",
                "2025年部门部长长期休病假期间，我协助部门同事处理业务部日常事务，承担协调、汇总、提醒、跟进、工作简报撰写等工作，保障部门工作正常运转。同时，我长期负责中心每日工作简报，将各站、各科室每日工作量和收入情况统计汇总并上报领导，为领导及时掌握中心运行数据、研判业务变化和资源调配提供基础支撑。"
            ],
        ),
    ]

    for heading, paragraphs in sections:
        add_heading(doc, heading, 2)
        for paragraph in paragraphs:
            add_paragraph(doc, paragraph)

    add_heading(doc, "二、个人成长体会和不足", 1)
    add_paragraph(doc, "任职以来，我从单一护理岗位逐步成长为能够承担院感、护理、医废污水、投诉、医保、部分医疗管理和部门日常协调等多项工作的业务骨干。这个过程中，我进一步提升了制度建设、质量控制、数据分析、跨部门协调、群众沟通和风险管理能力，也更加理解基层卫生服务中心运行的不易。很多工作不是等条件完全具备后再做，而是在人员紧、任务急、要求高的情况下，边学习、边补位、边完善。")
    add_paragraph(doc, "同时，我也清醒认识到，自己在综合管理、政策研究、数据化分析和创新服务方面还有提升空间。下一步，我将继续加强医疗、医保、公共卫生和基层管理相关知识学习，进一步提高统筹协调能力和文字材料能力，在中心发展中继续发挥好执行者、协调者和推动者作用。")

    add_heading(doc, "三、对中心未来发展的意见和建议", 1)
    suggestions = [
        "一是持续转作风、重实效，杜绝基层工作形式化。基层社区卫生服务工作直面群众，重在真实落地、有效服务。建议持续强化全员服务意识和责任意识，坚决摒弃重台账、轻实效的工作倾向，把入户随访、公卫服务、健康管理、投诉整改等基础性工作抓实抓细，真正做到下沉服务、服务于民。",
        "二是完善责任清晰、流程闭环、数据支撑的质量管理体系。建议将院感、护理、投诉、医保、医废、污水、妇保、计免等重点工作纳入统一质量改进框架，做到有标准、有检查、有台账、有整改、有复盘，将工作真实性、群众满意度、问题整改实效纳入日常考核，以常态化监管推动工作提质。",
        "三是建立关键岗位AB角和梯队培养机制。医保、院感、投诉、妇保、计免、医废污水等岗位专业性强、风险点多，建议通过岗位备份、轮岗学习、清单化交接和定期培训，减少因人员休假、离职、调岗造成的工作断层，增强中心面对业务高峰和突发任务时的运行韧性。",
        "四是持续优化群众咨询和投诉源头治理。建议继续完善咨询总机运行机制，建立高频咨询知识库，常态化通过公众号发布计免、儿保、妇保、医保、云药房、体检等服务流程和攻略；对入托入学查验、疫苗集中补种、政策调整等季节性高峰提前研判、提前宣传、提前增配服务资源，减少因信息不对称引发的投诉。",
        "五是做强基层特色服务品牌。建议依托现有伤口护理门诊基础，围绕伤口护理、慢病护理、老年护理、家庭医生签约、妇幼保健等居民需求较高领域，探索“一站一特色”和“门诊服务+入户服务+健康指导+随访管理”的连续服务模式，提升中心服务辨识度、群众认可度和基层专科服务能力。",
        "六是提升数据化管理能力，服务领导科学决策。建议在每日工作简报基础上，进一步形成月度业务运行分析，将工作量、收入、投诉、满意度、医保拒付、重点项目进展等数据进行关联研判，为科室改进、资源调配和中心发展决策提供更加直观、连续的数据支撑。"
    ]
    for item in suggestions:
        add_paragraph(doc, item, bold_prefix=item[:2])

    add_heading(doc, "四、关于妇保入户访视问题的个人思考", 1)
    add_paragraph(doc, "关于中心妇保工作中存在未按规范开展实地入户访视、以电话访视替代入户访视并被上级约谈的问题，我认为应当客观、审慎、实事求是地看待。基层中心确实存在人员紧张、任务繁重、临时性工作多等现实困难，电话访视可以作为特殊情况下的辅助方式，用于提前沟通、健康提醒、风险初筛和后续追踪，但不能长期替代规定要求的入户访视。妇保入户访视不仅是工作指标，更是母婴安全风险识别、基本公共卫生服务质量和群众获得感的重要体现。")
    add_paragraph(doc, "从思想认识和工作作风看，入户访视是妇幼公共卫生服务的基础性、刚性工作，直接关系孕产妇康复、新生儿健康风险排查和家庭健康指导，不能停留在电话记录和表格完成上。仅满足台账达标、忽视实地服务，容易形成重痕迹、轻实效的形式主义倾向，必须从思想认识、责任落实和过程监管上认真纠偏。")
    add_paragraph(doc, "从风险防控和规范管理看，不实访视无法真实掌握辖区妇幼健康状况，容易遗漏高危风险、延误健康干预，影响群众切身利益；同时也不符合基本公共卫生服务规范和上级考核要求，存在督查扣分、影响中心整体评价和群众信任的风险。人员不足不能简单成为服务不到位的理由，更应倒逼我们优化流程、统筹资源、明确责任。")
    add_paragraph(doc, "建议中心对妇保入户访视实行风险分层和闭环管理：对高危孕产妇、新生儿、产后恢复异常、联系方式不畅、群众诉求较多等对象，必须优先安排入户；对一般对象，可采取“电话预访+预约入户+家庭医生团队协同”的方式提高效率；对因客观原因暂时无法入户的，应详细记录原因、电话访视内容、风险评估和补访安排，确保服务留痕、责任闭环。")
    add_paragraph(doc, "同时，建议从全局统筹妇保、家庭医生、护理和公共卫生人员力量，在符合职责和培训要求的前提下建立协同入户和应急替补机制。此次问题既是提醒，也是改进契机。建议以妇保入户访视为切入点，进一步梳理全中心公共卫生服务中可能存在的形式化、表面化问题，推动各项公卫服务从“完成记录”向“真实服务、有效管理、群众受益”转变。")

    add_heading(doc, "五、下一步努力方向", 1)
    add_paragraph(doc, "下一步，我将继续服从组织安排，立足岗位、主动担当，围绕中心高质量发展要求，持续做好院感护理管理、医疗废物和污水监管、投诉闭环治理、咨询服务优化、医保医疗协同补位和业务部日常支撑等工作；继续加强学习，补齐医疗、医保、公共卫生等综合管理知识短板；继续以严谨细致、务实负责的工作作风服务中心、服务同事、服务辖区居民，努力把任职以来积累的经验转化为推动中心规范运行和服务提升的实际成效。")

    closing = doc.add_paragraph()
    closing.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    closing.paragraph_format.space_before = Pt(18)
    closing.paragraph_format.space_after = Pt(0)
    for text in ["汇报人：李楠", "\n2026年6月"]:
        run = closing.add_run(text)
        set_east_asia_font(run, "宋体")
        run.font.size = Pt(11)

    for paragraph in doc.paragraphs:
        paragraph.paragraph_format.line_spacing = 1.1
        for run in paragraph.runs:
            if run.font.size is None:
                run.font.size = Pt(11)

    doc.save(OUT)


if __name__ == "__main__":
    build()
