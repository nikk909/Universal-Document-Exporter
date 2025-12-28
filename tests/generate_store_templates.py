"""
基于 sample-1.json 生成三个业务场景模板
1. HTML模板 - 后台管理系统数据预览页
2. PDF模板 - 客户交付正式报告  
3. Word模板 - 内部数据核对文档
"""
import json
from pathlib import Path
from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT


def analyze_json_structure(json_file: Path):
    """分析JSON文件结构，提取所有字段"""
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data


def create_html_template():
    """创建HTML模板 - 后台管理系统数据预览页"""
    html_content = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>商店数据管理系统 - 数据预览</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            font-family: "Microsoft YaHei", "Segoe UI", Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            min-height: 100vh;
        }
        .container {
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 10px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
            overflow: hidden;
        }
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }
        .header h1 {
            font-size: 32px;
            margin-bottom: 10px;
        }
        .header .subtitle {
            font-size: 16px;
            opacity: 0.9;
        }
        .content {
            padding: 30px;
        }
        .section {
            margin-bottom: 30px;
            border: 1px solid #e0e0e0;
            border-radius: 8px;
            overflow: hidden;
        }
        .section-header {
            background: #f5f5f5;
            padding: 15px 20px;
            border-bottom: 2px solid #667eea;
            font-size: 18px;
            font-weight: bold;
            color: #333;
        }
        .section-content {
            padding: 20px;
        }
        .info-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-bottom: 20px;
        }
        .info-item {
            display: flex;
            flex-direction: column;
        }
        .info-label {
            font-weight: bold;
            color: #666;
            margin-bottom: 5px;
            font-size: 14px;
        }
        .info-value {
            color: #333;
            font-size: 16px;
            padding: 8px;
            background: #f9f9f9;
            border-radius: 4px;
            border-left: 3px solid #667eea;
        }
        .products-container {
            display: grid;
            gap: 20px;
        }
        .product-card {
            border: 1px solid #ddd;
            border-radius: 8px;
            padding: 20px;
            background: #fafafa;
            transition: transform 0.2s, box-shadow 0.2s;
        }
        .product-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }
        .product-header {
            display: flex;
            justify-content: space-between;
            align-items: start;
            margin-bottom: 15px;
            padding-bottom: 15px;
            border-bottom: 2px solid #e0e0e0;
        }
        .product-title {
            font-size: 20px;
            font-weight: bold;
            color: #333;
        }
        .product-id {
            background: #667eea;
            color: white;
            padding: 5px 12px;
            border-radius: 15px;
            font-size: 12px;
        }
        .product-details {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin-bottom: 15px;
        }
        .detail-group {
            background: white;
            padding: 12px;
            border-radius: 6px;
            border: 1px solid #e0e0e0;
        }
        .detail-group h4 {
            color: #667eea;
            margin-bottom: 8px;
            font-size: 14px;
        }
        .detail-item {
            display: flex;
            justify-content: space-between;
            margin-bottom: 5px;
            font-size: 14px;
        }
        .detail-label {
            color: #666;
            font-weight: 500;
        }
        .detail-value {
            color: #333;
            font-weight: 600;
        }
        .badge {
            display: inline-block;
            padding: 4px 10px;
            border-radius: 12px;
            font-size: 12px;
            font-weight: bold;
        }
        .badge-success {
            background: #4caf50;
            color: white;
        }
        .badge-warning {
            background: #ff9800;
            color: white;
        }
        .badge-info {
            background: #2196f3;
            color: white;
        }
        .features-list {
            list-style: none;
            padding: 0;
        }
        .features-list li {
            padding: 5px 0;
            padding-left: 20px;
            position: relative;
        }
        .features-list li:before {
            content: "✓";
            position: absolute;
            left: 0;
            color: #4caf50;
            font-weight: bold;
        }
        .variants-table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 10px;
        }
        .variants-table th,
        .variants-table td {
            padding: 8px;
            text-align: left;
            border: 1px solid #ddd;
        }
        .variants-table th {
            background: #667eea;
            color: white;
        }
        .variants-table tr:nth-child(even) {
            background: #f5f5f5;
        }
        .shipping-options {
            display: flex;
            gap: 15px;
            flex-wrap: wrap;
        }
        .shipping-option {
            flex: 1;
            min-width: 150px;
            padding: 12px;
            background: white;
            border: 2px solid #e0e0e0;
            border-radius: 6px;
        }
        .shipping-option.standard {
            border-color: #2196f3;
        }
        .shipping-option.express {
            border-color: #ff9800;
        }
        .shipping-type {
            font-weight: bold;
            margin-bottom: 5px;
            color: #333;
        }
        .shipping-cost {
            font-size: 18px;
            color: #667eea;
            font-weight: bold;
        }
        .shipping-time {
            font-size: 12px;
            color: #666;
        }
        .footer {
            background: #333;
            color: white;
            padding: 20px;
            text-align: center;
            font-size: 14px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏪 商店数据管理系统</h1>
            <div class="subtitle">后台数据预览页面 | 实时数据展示</div>
        </div>
        
        <div class="content">
            <!-- 商店基本信息 -->
            <div class="section">
                <div class="section-header">📋 商店基本信息</div>
                <div class="section-content">
                    <div class="info-grid">
                        <div class="info-item">
                            <div class="info-label">商店名称</div>
                            <div class="info-value">{{store.name}}</div>
                        </div>
                        <div class="info-item">
                            <div class="info-label">商店地址</div>
                            <div class="info-value">{{store.location}}</div>
                        </div>
                        <div class="info-item">
                            <div class="info-label">联系电话</div>
                            <div class="info-value">{{store.contact.phone}}</div>
                        </div>
                        <div class="info-item">
                            <div class="info-label">联系邮箱</div>
                            <div class="info-value">{{store.contact.email}}</div>
                        </div>
                    </div>
                </div>
            </div>
            
            <!-- 产品列表 -->
            <div class="section">
                <div class="section-header">🛍️ 产品列表（共 {{products_count}} 个产品）</div>
                <div class="section-content">
                    <div class="products-container">
                        {{table:products_detail}}
                    </div>
                </div>
            </div>
        </div>
        
        <div class="footer">
            <p>生成时间：{{generation_time}} | 系统版本：v1.0 | 仅供内部使用</p>
        </div>
    </div>
</body>
</html>"""
    
    # 保存HTML模板
    template_dir = Path("templateFile/templates/html")
    template_dir.mkdir(parents=True, exist_ok=True)
    template_file = template_dir / "store_data_preview.html"
    template_file.write_text(html_content, encoding='utf-8')
    print(f"[OK] HTML模板已创建: {template_file}")
    return template_file


def create_pdf_template():
    """创建PDF模板 - 客户交付正式报告"""
    html_content = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <title>商店数据正式报告</title>
    <style>
        @page {
            size: A4;
            margin: 2.5cm 2cm;
            @top-center {
                content: "商店数据正式报告";
                font-size: 10pt;
                color: #666;
            }
            @bottom-center {
                content: "第 " counter(page) " 页 / 共 " counter(pages) " 页";
                font-size: 9pt;
                color: #666;
            }
        }
        body {
            font-family: "SimSun", "Times New Roman", serif;
            font-size: 11pt;
            line-height: 1.6;
            color: #333;
        }
        .report-header {
            text-align: center;
            border-bottom: 3px solid #2c3e50;
            padding-bottom: 20px;
            margin-bottom: 30px;
        }
        .report-title {
            font-size: 24pt;
            font-weight: bold;
            color: #2c3e50;
            margin-bottom: 10px;
        }
        .report-subtitle {
            font-size: 12pt;
            color: #666;
        }
        .section {
            margin-bottom: 25px;
            page-break-inside: avoid;
        }
        .section-title {
            font-size: 14pt;
            font-weight: bold;
            color: #2c3e50;
            border-left: 4px solid #3498db;
            padding-left: 10px;
            margin-bottom: 15px;
            margin-top: 20px;
        }
        .info-table {
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 20px;
        }
        .info-table th,
        .info-table td {
            border: 1px solid #ddd;
            padding: 10px;
            text-align: left;
        }
        .info-table th {
            background-color: #34495e;
            color: white;
            font-weight: bold;
            width: 25%;
        }
        .info-table td {
            background-color: #f9f9f9;
        }
        .products-table {
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 20px;
            font-size: 10pt;
        }
        .products-table th,
        .products-table td {
            border: 1px solid #ddd;
            padding: 8px;
            text-align: left;
        }
        .products-table th {
            background-color: #34495e;
            color: white;
            font-weight: bold;
        }
        .products-table tr:nth-child(even) {
            background-color: #f5f5f5;
        }
        .product-detail {
            background: #f9f9f9;
            padding: 15px;
            margin-bottom: 15px;
            border: 1px solid #ddd;
            border-radius: 5px;
        }
        .product-header-row {
            background: #ecf0f1;
            font-weight: bold;
        }
        .detail-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 15px;
            margin-top: 10px;
        }
        .detail-item {
            padding: 8px;
            background: white;
            border: 1px solid #e0e0e0;
        }
        .detail-label {
            font-weight: bold;
            color: #666;
            font-size: 9pt;
        }
        .detail-value {
            color: #333;
            margin-top: 3px;
        }
        .footer-note {
            margin-top: 30px;
            padding: 15px;
            background: #ecf0f1;
            border-left: 4px solid #3498db;
            font-size: 10pt;
            color: #666;
        }
    </style>
</head>
<body>
    <div class="report-header">
        <div class="report-title">商店数据正式报告</div>
        <div class="report-subtitle">Store Data Official Report</div>
    </div>
    
    <!-- 商店基本信息 -->
    <div class="section">
        <div class="section-title">一、商店基本信息</div>
        <table class="info-table">
            <tr>
                <th>字段名称</th>
                <th>字段值</th>
                <th>数据类型</th>
                <th>说明备注</th>
            </tr>
            <tr>
                <td>商店名称</td>
                <td>{{store.name}}</td>
                <td>String</td>
                <td>商店的注册名称</td>
            </tr>
            <tr>
                <td>商店地址</td>
                <td>{{store.location}}</td>
                <td>String</td>
                <td>商店的完整物理地址</td>
            </tr>
            <tr>
                <td>联系电话</td>
                <td>{{store.contact.phone}}</td>
                <td>String</td>
                <td>商店官方联系电话</td>
            </tr>
            <tr>
                <td>联系邮箱</td>
                <td>{{store.contact.email}}</td>
                <td>String</td>
                <td>商店官方联系邮箱</td>
            </tr>
        </table>
    </div>
    
    <!-- 产品数据 -->
    <div class="section">
        <div class="section-title">二、产品详细信息</div>
        <p style="margin-bottom: 15px;">本报告包含 <strong>{{products_count}}</strong> 个产品的完整数据信息。</p>
        {{table:products_full}}
    </div>
    
    <div class="footer-note">
        <strong>报告说明：</strong><br>
        1. 本报告包含商店的所有产品和相关信息<br>
        2. 报告生成时间：{{generation_time}}<br>
        3. 数据来源：商店管理系统数据库<br>
        4. 本报告仅供客户内部使用，请妥善保管
    </div>
</body>
</html>"""
    
    # 保存PDF模板
    template_dir = Path("templateFile/templates/pdf")
    template_dir.mkdir(parents=True, exist_ok=True)
    template_file = template_dir / "store_data_report.html"
    template_file.write_text(html_content, encoding='utf-8')
    print(f"[OK] PDF模板已创建: {template_file}")
    return template_file


def create_word_template():
    """创建Word模板 - 内部数据核对文档"""
    doc = Document()
    
    # 设置默认样式
    style = doc.styles['Normal']
    font = style.font
    font.name = '宋体'
    font.size = Pt(12)
    
    # 文档标题
    title = doc.add_heading('商店数据内部核对文档', level=1)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # 副标题
    subtitle = doc.add_paragraph('Store Data Internal Verification Document')
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle_run = subtitle.runs[0]
    subtitle_run.font.size = Pt(10)
    subtitle_run.font.color.rgb = RGBColor(128, 128, 128)
    
    doc.add_paragraph()  # 空行
    
    # 说明段落
    note_para = doc.add_paragraph()
    note_para.add_run('文档说明：').bold = True
    note_para.add_run('本文档用于内部数据核对，包含商店的所有字段和数据结构信息。请仔细核对每个字段的数据类型、示例值和说明备注。')
    note_para_format = note_para.paragraph_format
    note_para_format.first_line_indent = Cm(0.74)
    
    doc.add_paragraph()  # 空行
    
    # 一、商店基本信息
    doc.add_heading('一、商店基本信息', level=2)
    
    # 创建商店信息表格
    store_table = doc.add_table(rows=5, cols=4)
    store_table.style = 'Light Grid Accent 1'
    store_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    # 表头
    header_cells = store_table.rows[0].cells
    header_cells[0].text = '字段名称'
    header_cells[1].text = '字段值/占位符'
    header_cells[2].text = '数据类型'
    header_cells[3].text = '说明备注'
    
    # 设置表头样式
    for cell in header_cells:
        cell.paragraphs[0].runs[0].font.bold = True
        cell.paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
        shading = cell._element.get_or_add_tcPr()
        shading_shd = shading.get_or_add_shd()
        shading_shd.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}fill', '4472C4')
    
    # 填充数据行
    store_data = [
        ['商店名称', '{{store.name}}', 'String', '商店的注册名称'],
        ['商店地址', '{{store.location}}', 'String', '商店的完整物理地址'],
        ['联系电话', '{{store.contact.phone}}', 'String', '商店官方联系电话'],
        ['联系邮箱', '{{store.contact.email}}', 'String', '商店官方联系邮箱'],
    ]
    
    for i, row_data in enumerate(store_data, start=1):
        row_cells = store_table.rows[i].cells
        for j, value in enumerate(row_data):
            row_cells[j].text = value
    
    doc.add_paragraph()  # 空行
    
    # 二、产品列表
    doc.add_heading('二、产品列表', level=2)
    doc.add_paragraph('本文档包含商店的所有产品信息。产品数量：{{products_count}} 个')
    
    # 产品数据占位符说明
    doc.add_paragraph()
    doc.add_paragraph('产品数据表格（每个产品包含以下字段）：', style='List Bullet')
    
    product_fields = [
        '产品ID (id): String类型，唯一标识符',
        '产品名称 (name): String类型',
        '产品类别 (category): String类型',
        '价格 (price): Number类型，货币单位见currency字段',
        '货币 (currency): String类型，如USD、CNY等',
        '库存状态 (inStock): Boolean类型，true表示有库存',
        '平均评分 (ratings.average): Number类型，0-5分',
        '总评论数 (ratings.totalReviews): Number类型',
        '产品颜色 (details.color): String类型，可选字段',
        '产品材质 (details.material): String类型，可选字段',
        '尺寸-长度 (details.dimensions.length): String类型',
        '尺寸-宽度 (details.dimensions.width): String类型',
        '尺寸-高度 (details.dimensions.height): String类型',
        '产品重量 (details.weight): String类型',
        '产品特性 (details.features): Array类型，特性列表',
        '产品变体 (variants): Array类型，包含颜色和价格',
        '标准配送费用 (shipping.standard.cost): Number类型',
        '标准配送时间 (shipping.standard.deliveryTime): String类型',
        '快递配送费用 (shipping.express.cost): Number类型',
        '快递配送时间 (shipping.express.deliveryTime): String类型',
    ]
    
    for field_desc in product_fields:
        doc.add_paragraph(field_desc, style='List Bullet 2')
    
    doc.add_paragraph()  # 空行
    
    # 产品表格占位符
    doc.add_paragraph('详细产品数据表格：')
    doc.add_paragraph('{{table:products_verification}}')
    
    doc.add_paragraph()  # 空行
    
    # 三、数据核对清单
    doc.add_heading('三、数据核对清单', level=2)
    
    checklist_items = [
        '□ 商店名称是否正确',
        '□ 商店地址信息是否完整',
        '□ 联系方式（电话、邮箱）是否有效',
        '□ 产品ID是否唯一且格式正确',
        '□ 产品价格是否为正数',
        '□ 库存状态是否正确',
        '□ 评分数据是否在0-5范围内',
        '□ 产品尺寸和重量数据是否完整',
        '□ 产品特性列表是否完整',
        '□ 产品变体价格是否正确',
        '□ 配送费用和时效是否合理',
    ]
    
    for item in checklist_items:
        doc.add_paragraph(item, style='List Bullet')
    
    doc.add_paragraph()  # 空行
    
    # 页脚信息
    doc.add_paragraph('生成时间：{{generation_time}}')
    doc.add_paragraph('核对人员：_________________    日期：_________________')
    
    # 保存Word模板
    template_dir = Path("templateFile/templates/word")
    template_dir.mkdir(parents=True, exist_ok=True)
    template_file = template_dir / "store_data_verification.docx"
    doc.save(str(template_file))
    print(f"[OK] Word模板已创建: {template_file}")
    return template_file


def main():
    """主函数"""
    print("=" * 60)
    print("生成商店数据业务场景模板")
    print("=" * 60)
    
    # 1. HTML模板 - 后台管理系统数据预览页
    print("\n[1/3] 创建HTML模板（后台管理系统数据预览页）...")
    html_template = create_html_template()
    
    # 2. PDF模板 - 客户交付正式报告
    print("\n[2/3] 创建PDF模板（客户交付正式报告）...")
    pdf_template = create_pdf_template()
    
    # 3. Word模板 - 内部数据核对文档
    print("\n[3/3] 创建Word模板（内部数据核对文档）...")
    word_template = create_word_template()
    
    print("\n" + "=" * 60)
    print("模板生成完成！")
    print("=" * 60)
    print("\n生成的模板文件：")
    print(f"  1. HTML模板: {html_template}")
    print(f"     用途：后台管理系统的数据预览页")
    print(f"     场景：系统管理员查看商店和产品数据的可视化界面")
    print(f"\n  2. PDF模板: {pdf_template}")
    print(f"     用途：客户交付的正式报告")
    print(f"     场景：向客户提供商店数据的正式文档，包含页眉页脚和页码")
    print(f"\n  3. Word模板: {word_template}")
    print(f"     用途：内部数据核对文档")
    print(f"     场景：内部员工核对数据完整性和准确性的工作文档")
    
    print("\n" + "=" * 60)
    print("测试方法说明")
    print("=" * 60)
    print("\n1. HTML模板测试：")
    print("   - 直接在浏览器中打开HTML文件查看渲染效果")
    print("   - 检查所有占位符是否正确显示")
    print("   - 验证响应式布局在不同屏幕尺寸下的表现")
    print("\n2. PDF模板测试：")
    print("   - 使用测试脚本生成PDF，检查字段排版是否溢出")
    print("   - 验证页眉页脚和页码是否正确显示")
    print("   - 确认A4页面布局是否合理")
    print("\n3. Word模板测试：")
    print("   - 使用测试脚本生成Word文档")
    print("   - 检查表格与JSON字段的对应性")
    print("   - 验证所有字段是否都已包含在模板中")


if __name__ == "__main__":
    main()

