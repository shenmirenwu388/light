from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt, RGBColor


OUT = Path("/Users/liliang/Documents/New project 3/输出/电动消防车教具方案")
OUT.mkdir(parents=True, exist_ok=True)
DOCX = OUT / "航铭达电动消防车教具设备采购及定制改造方案.docx"

PRODUCT_IMAGE = Path("/Users/liliang/Documents/New project 3/tmp_yangming_pdf_images/page04_img01.jpg")
QUAL_IMAGE = Path("/Users/liliang/Documents/New project 3/tmp_yangming_pdf_images/page03_img01.jpg")


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_border(cell, color="D9E1EA"):
    tc_pr = cell._tc.get_or_add_tcPr()
    borders = tc_pr.first_child_found_in("w:tcBorders")
    if borders is None:
        borders = OxmlElement("w:tcBorders")
        tc_pr.append(borders)
    for edge in ("top", "left", "bottom", "right"):
        tag = "w:%s" % edge
        element = borders.find(qn(tag))
        if element is None:
            element = OxmlElement(tag)
            borders.append(element)
        element.set(qn("w:val"), "single")
        element.set(qn("w:sz"), "4")
        element.set(qn("w:space"), "0")
        element.set(qn("w:color"), color)


def set_table_width(table, widths_cm):
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    for row in table.rows:
        for i, cell in enumerate(row.cells):
            if i < len(widths_cm):
                cell.width = Cm(widths_cm[i])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_border(cell)
            for p in cell.paragraphs:
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.line_spacing = 1.15


def set_repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)


def style_header_row(row):
    for cell in row.cells:
        set_cell_shading(cell, "B71C1C")
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs:
                r.font.bold = True
                r.font.color.rgb = RGBColor(255, 255, 255)


def set_font(run, name="微软雅黑", size=None, bold=None, color=None):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.font.bold = bold
    if color is not None:
        run.font.color.rgb = RGBColor.from_string(color)


def add_title(doc, text, subtitle):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(8)
    run = p.add_run(text)
    set_font(run, size=22, bold=True, color="7A1010")
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(14)
    run2 = p2.add_run(subtitle)
    set_font(run2, size=12, color="555555")


def add_heading(doc, text, level=1):
    p = doc.add_paragraph()
    p.style = f"Heading {level}"
    r = p.add_run(text)
    if level == 1:
        set_font(r, size=16, bold=True, color="7A1010")
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(7)
    elif level == 2:
        set_font(r, size=13, bold=True, color="2F2F2F")
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(5)
    else:
        set_font(r, size=11.5, bold=True, color="444444")
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(3)
    return p


def add_body(doc, text, bold_prefix=None):
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0.74)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.25
    if bold_prefix and text.startswith(bold_prefix):
        r1 = p.add_run(bold_prefix)
        set_font(r1, size=11, bold=True)
        r2 = p.add_run(text[len(bold_prefix):])
        set_font(r2, size=11)
    else:
        r = p.add_run(text)
        set_font(r, size=11)
    return p


def add_bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    r = p.add_run(text)
    set_font(r, size=10.5)
    return p


def add_key_table(doc, rows, widths=(4.2, 11.2)):
    table = doc.add_table(rows=1, cols=2)
    table.style = "Table Grid"
    table.rows[0].cells[0].text = "事项"
    table.rows[0].cells[1].text = "方案响应"
    style_header_row(table.rows[0])
    set_repeat_table_header(table.rows[0])
    for k, v in rows:
        cells = table.add_row().cells
        cells[0].text = k
        cells[1].text = v
        set_cell_shading(cells[0], "F4F6F8")
        for p in cells[0].paragraphs:
            for r in p.runs:
                set_font(r, size=10.5, bold=True)
        for p in cells[1].paragraphs:
            for r in p.runs:
                set_font(r, size=10.5)
    set_table_width(table, widths)
    doc.add_paragraph()
    return table


def add_three_col_table(doc, headers, rows, widths):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    for i, h in enumerate(headers):
        table.rows[0].cells[i].text = h
    style_header_row(table.rows[0])
    set_repeat_table_header(table.rows[0])
    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = str(value)
            for p in cells[i].paragraphs:
                if i in (0, 2) and len(str(value)) < 12:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for r in p.runs:
                    set_font(r, size=9.5)
    set_table_width(table, widths)
    doc.add_paragraph()
    return table


def add_callout(doc, title, items):
    table = doc.add_table(rows=1, cols=1)
    table.style = "Table Grid"
    cell = table.rows[0].cells[0]
    set_cell_shading(cell, "FFF4E6")
    set_cell_border(cell, "F2C078")
    p = cell.paragraphs[0]
    r = p.add_run(title)
    set_font(r, size=11, bold=True, color="7A4B00")
    for item in items:
        p = cell.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.2)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(item)
        set_font(r, size=10.5, color="333333")
    set_table_width(table, [15.4])
    doc.add_paragraph()


def add_footer(section):
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = footer.add_run("航铭达电动消防车教具设备采购及定制改造方案")
    set_font(r, size=9, color="666666")


def configure_doc(doc):
    section = doc.sections[0]
    section.top_margin = Cm(2.2)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(2.5)
    section.header_distance = Cm(1.0)
    section.footer_distance = Cm(1.0)
    add_footer(section)
    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "微软雅黑"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
    normal.font.size = Pt(11)
    for name in ("Heading 1", "Heading 2", "Heading 3"):
        style = styles[name]
        style.font.name = "微软雅黑"
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
    bullet = styles["List Bullet"]
    bullet.font.name = "微软雅黑"
    bullet._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")


def main():
    doc = Document()
    configure_doc(doc)

    add_title(
        doc,
        "航铭达电动消防车教具设备采购及定制改造方案",
        "采购单位教学实训用途 | 厂商：济宁扬铭消防相关资料 | 品牌：航铭达",
    )
    if PRODUCT_IMAGE.exists():
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(PRODUCT_IMAGE), width=Inches(5.8))
    add_body(
        doc,
        "本方案在原《电动消防车教具设备采购方案》的教学化改造思路和消防器材配置基础上，结合《电动消防车参数（定制款）》的选型配置、两张微型消防车主要性能参数图片，以及与厂家技术交流后的明确回复进行完善。方案定位为用于消防教学演示、装备认知、实操训练、安全巡查和模拟处置的电动消防车教具设备。",
    )

    add_heading(doc, "一、项目整体概况", 1)
    add_body(
        doc,
        "本次拟采购设备为航铭达品牌电动消防车教具，围绕学员消防实操教学、装备认知训练、火情模拟演练和日常安全巡防等场景展开配置。车辆在保留电动消防车基础性能的同时，重点补强车顶安全防护、固定式爬梯、消防器材布置、360°全景影像、独立高压清洗系统和分水器等教学化功能。",
    )
    add_body(
        doc,
        "方案目标是形成一台可展示、可实操、可维护、可安全监管的教学专用车辆，使学员能够在相对可控的环境下完成车辆认知、器材取放、灭火器材使用、水带连接、高压水炮/手持水枪演示、现场清洗维护等训练内容。",
    )

    add_heading(doc, "二、厂商及资质情况", 1)
    add_key_table(
        doc,
        [
            ("推荐厂商", "济宁扬铭消防手册所载厂商资料；手册中显示航铭达专用车有限公司位于山东济宁，相关厂区标识为济宁扬铭环保科技有限公司。"),
            ("推荐品牌", "航铭达。"),
            ("企业基础", "手册显示企业成立于2015年12月，注册资本2000万元，占地面积约50亩，在岗职工100多人。"),
            ("经营能力", "主要经营消防车、洒水车、垃圾车、吸粪车、吸污车、清洗车、扫地车、巡逻车等专用车辆的技术研发、制造、销售与服务。"),
            ("荣誉资质", "手册列示AAA企业、守合同重信用企业、具有发展潜力企业、高新技术企业等荣誉。"),
            ("体系认证", "手册列示通过ISO9001质量管理、ISO14001环境管理、ISO45001职业健康安全管理等体系认证。"),
            ("售后与检测", "手册列示售后服务五星及专用车CMA检测报告等内容。"),
            ("市场情况", "手册描述航铭达专用车参与国内多个大型专用车招标，并出口非洲、拉丁美洲等20多个国家和地区。"),
        ],
    )

    if QUAL_IMAGE.exists():
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(QUAL_IMAGE), width=Inches(5.8))
        cap = doc.add_paragraph("厂商手册资质页摘录，具体证书有效性以正式盖章资料及采购审核结果为准。")
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in cap.runs:
            set_font(r, size=9, color="777777")

    add_heading(doc, "三、推荐车型与核心技术参数", 1)
    add_body(
        doc,
        "本次选型按《电动消防车参数（定制款）》执行，并吸收图片中微型消防车性能约束作为核心指标校核。厂家确认客户要求快充目前无法满足，实际充电方式按慢充配置落实。",
    )
    add_three_col_table(
        doc,
        ["类别", "参数/配置", "方案值或响应"],
        [
            ("整车", "车辆形式", "2座款电动消防车，纯电动驱动"),
            ("整车", "整车重量", "定制款约1300kg；图片指标为整备质量≥1500kg，最终以厂家盖章技术参数为准"),
            ("整车", "承载重量", "定制款2000kg；图片指标为额定载质量≥1500kg"),
            ("整车", "最高车速", "45km/h"),
            ("整车", "续行里程", "约50km"),
            ("整车", "外形尺寸", "长5500mm、宽1950mm、高2150mm"),
            ("整车", "接近角/离去角", "28°/26°"),
            ("电池", "电池类型", "锂电池"),
            ("电池", "电池容量", "定制款300A；图片指标电池容量≥10.8kWh"),
            ("电池", "电池电压", "60V"),
            ("电控", "输出功率", "全功率11kW交流电机，可按厂家选配能力加大"),
            ("上装", "罐体材质", "304不锈钢罐体，焊缝满焊，表面喷涂处理；外壳Q235低碳钢"),
            ("上装", "罐体容积", "定制款实际容积3m³；图片指标灭火剂/储料仓容积≥1m³"),
            ("洒水/消防", "喷水方式", "高压水炮、后洒、消防带"),
            ("洒水/消防", "消防泵", "按航铭达配套体系填写；定制参数中消防泵为重庆鑫霸龙，5.5kW直流永磁电动机"),
            ("洒水/消防", "高端电动泵", "流量55T/h，扬程75m，吸深7m，吸水口65mm，出水口65mm，引水方式为旋片真空泵"),
            ("洒水/消防", "高压水炮", "车载专用铝制合金水炮，可水平360°、上下180°调节"),
            ("性能校核", "高压射流最大压力", "≥10MPa"),
            ("性能校核", "高压水泵最大流量", "≥50L/min"),
            ("性能校核", "单次充电作业时间", "≥6h"),
            ("充电", "充电枪", "1个，支持220V交流电外接慢充"),
            ("噪声", "标准作业噪声", "≤85dB"),
        ],
        [2.4, 4.7, 8.3],
    )

    add_heading(doc, "四、教学专用定制改造方案", 1)
    add_heading(doc, "1. 安全结构升级", 2)
    add_bullet(doc, "车顶护栏加高加固，提升车顶实训和演示时的防护高度与结构稳定性。")
    add_bullet(doc, "取消活动式爬梯，改为固定式焊接爬梯，并加宽踏板和梯身，降低长期反复训练下的松动风险。")
    add_bullet(doc, "护栏预留实训固定点位，可配套防坠安全绳挂点，便于开展受控登高教学。")
    add_bullet(doc, "所有玻璃采用安全玻璃，前风挡玻璃配置清洗器和刮水器。")

    add_heading(doc, "2. 教学辅助与影像系统", 2)
    add_bullet(doc, "加装360°全景影像系统，作为车辆周边环境观察、倒车安全、学员实操监管和安全意识教学的辅助设备。")
    add_bullet(doc, "内部摄像头厂家确认不自带；如业主需要驾驶室/器材舱/训练过程内视监控，可在外部渠道另配车载摄像头、显示终端或存储模块，并纳入后续深化清单。")
    add_bullet(doc, "摄像头外部加装建议预留独立取电、线路保护、固定支架和防水防震要求，避免影响原车电气质保边界。")

    add_heading(doc, "3. 消防与维护训练系统", 2)
    add_bullet(doc, "保留高炮喷射、后洒水、外接消防水带、自吸水等功能，可用于路面洒水降尘和模拟灭火训练。")
    add_bullet(doc, "增设独立高压清洗系统，用于车辆保养、器材冲洗、现场冲洗流程演示及训练场地应急清洗。")
    add_bullet(doc, "配置一进三出稳压分水器，便于开展水带连接、分水、供水协同和规范操作教学。")
    add_bullet(doc, "灭火器安装位置应可靠、便于更换和操作；油漆与涂装方法应适合港口或盐雾腐蚀环境；车架强度和刚度应满足扭转与冲击载荷要求。")

    add_heading(doc, "五、消防器材配置清单", 1)
    add_body(doc, "消防器材按原采购方案内容进行完善，并统一按航铭达品牌配套方案描述；采购时可根据渠道价优化成本，但不得降低教学功能完整性和安全性。")
    add_three_col_table(
        doc,
        ["序号", "器材名称", "数量/单位"],
        [
            (1, "消防头盔", "2顶"),
            (2, "消防防护服", "2套"),
            (3, "消防手套", "2副"),
            (4, "消防靴", "2双"),
            (5, "灭火毯", "1条"),
            (6, "消防腰斧", "1把"),
            (7, "消防撬棍", "1根"),
            (8, "消防应急包", "1套"),
            (9, "警戒带", "1卷"),
            (10, "反光锥桶", "4个"),
            (11, "强光手电", "1个"),
            (12, "急救箱", "1个"),
            (13, "4kg ABC干粉灭火器", "2具"),
            (14, "3L手提式泡沫灭火器", "2具"),
            (15, "手持水炮", "2支"),
            (16, "消防沙锹", "1只"),
            (17, "地上消防栓扳手", "1只"),
            (18, "消防沙桶", "1只"),
            (19, "吸水管", "10米"),
            (20, "20米φ65衬胶消防水带", "2条"),
            (21, "一进三出稳压分水器", "1套"),
        ],
        [1.5, 9.0, 4.0],
    )

    add_heading(doc, "六、业主关注问题及厂家技术回复", 1)
    add_key_table(
        doc,
        [
            ("1. 充电时间落实", "厂家回复：本车型为慢充配置，慢充时间约4-6小时。业主提出快充需求，经确认目前无法满足，方案按慢充能力响应，不承诺快充。"),
            ("2. 配套品牌型号", "厂家回复：整车及配套内容按航铭达品牌体系填写。消防器材、分水器、高压清洗系统、360°全景影像等按本方案配置完善；采购执行阶段尽量采用渠道价压缩成本，但以功能完整、安全可靠为前提。"),
            ("3. 内部摄像头", "厂家回复：内部摄像头厂家不自带。如业主需要，可由外部渠道另配并加装，建议在深化阶段明确摄像头数量、安装点位、供电方式、存储方式和与360°影像系统的兼容边界。"),
            ("4. 售后问题", "厂家回复：整车及厂家提供配置质保一年。质保期内按厂家售后规则提供技术支持；外部另配摄像头等第三方设备按第三方供货商质保执行。"),
        ],
    )
    add_callout(
        doc,
        "关键确认结论",
        [
            "快充：无法满足，报告不写快充承诺。",
            "慢充：厂家确认约4-6小时。",
            "摄像头：内部摄像头需外部另配。",
            "售后：厂家质保一年，另配设备另行约定质保。",
        ],
    )

    add_heading(doc, "七、采购与实施建议", 1)
    add_body(doc, "建议采购阶段以航铭达定制款电动消防车为基础车型，按本方案确认的整车、上装、消防器材、教学化改造和售后条款形成询价/比价依据。涉及外部另配的内部摄像头，应单独列项，避免与原车配置、原车电气质保和厂家交付边界混淆。")
    add_body(doc, "在签订合同或技术协议前，建议厂家出具盖章版技术参数表、配置清单、车辆/上装改造说明、质保条款和交付周期说明；对充电方式须明确为220V交流慢充，慢充时间4-6小时，不包含快充功能。")

    add_heading(doc, "八、方案总结", 1)
    add_body(doc, "综上，本方案以航铭达品牌电动消防车为基础，结合济宁扬铭消防手册中的厂商资质、原采购方案的教学化改造内容和定制款车型参数，形成一套面向消防教学实训的专用教具设备采购方案。方案重点突出安全结构改造、消防器材完善、影像辅助监管、高压清洗维护教学和售后边界明确，能够满足学员装备认知、实操演练和日常巡防展示需求。")

    doc.save(DOCX)
    print(DOCX)


if __name__ == "__main__":
    main()
