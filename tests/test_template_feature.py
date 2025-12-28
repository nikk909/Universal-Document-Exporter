"""
测试自定义模板功能
演示模板上传、版本管理、占位符替换等功能
"""
import sys
from pathlib import Path

# 添加项目根目录到路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.core.exporter import DocumentExporter
import json


def create_sample_word_template():
    """创建示例 Word 模板文件"""
    from docx import Document
    from docx.shared import Pt, Inches
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    
    # 创建文档
    doc = Document()
    
    # 设置默认样式
    style = doc.styles['Normal']
    font = style.font
    font.name = '宋体'
    font.size = Pt(12)
    
    # 1. 标题占位符
    title_para = doc.add_heading('{{title}}', level=1)
    title_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph()
    
    # 2. 内容占位符
    doc.add_paragraph('{{content}}')
    doc.add_paragraph()
    
    # 3. 表格占位符说明
    doc.add_heading('产品信息表格', level=2)
    doc.add_paragraph('{{table:products}}')
    doc.add_paragraph()
    
    # 4. 图表占位符说明
    doc.add_heading('销售趋势图', level=2)
    doc.add_paragraph('{{chart:sales:line}}')
    doc.add_paragraph()
    
    # 5. 图片占位符说明
    doc.add_heading('公司 Logo', level=2)
    doc.add_paragraph('{{image:logo}}')
    
    # 保存模板
    template_dir = Path("templateFile/templates/word")
    template_dir.mkdir(parents=True, exist_ok=True)
    template_file = template_dir / "sample_template.docx"
    doc.save(str(template_file))
    print(f"[OK] 示例 Word 模板已创建: {template_file}")
    return template_file


def create_sample_html_template():
    """创建示例 HTML 模板文件（用于 HTML 输出）"""
    html_content = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{title}}</title>
    <style>
        body {
            font-family: "Microsoft YaHei", Arial, sans-serif;
            line-height: 1.6;
            margin: 40px;
            color: #333;
        }
        h1 {
            text-align: center;
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
        }
        h2 {
            color: #34495e;
            margin-top: 30px;
            border-left: 4px solid #3498db;
            padding-left: 10px;
        }
        .content {
            margin: 20px 0;
            padding: 15px;
            background-color: #f9f9f9;
            border-left: 4px solid #3498db;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }
        th, td {
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }
        th {
            background-color: #3498db;
            color: white;
            font-weight: bold;
        }
        tr:nth-child(even) {
            background-color: #f2f2f2;
        }
        img {
            max-width: 100%;
            height: auto;
            margin: 20px 0;
        }
    </style>
</head>
<body>
    <h1>{{title}}</h1>
    
    <div class="content">
        {{content}}
    </div>
    
    <h2>产品信息表格</h2>
    {{table:products}}
    
    <h2>销售趋势图</h2>
    {{chart:sales:line}}
    
    <h2>公司 Logo</h2>
    {{image:logo}}
</body>
</html>"""
    
    # 保存 HTML 模板到 html 目录
    template_dir = Path("templateFile/templates/html")
    template_dir.mkdir(parents=True, exist_ok=True)
    template_file = template_dir / "sample_template.html"
    template_file.write_text(html_content, encoding='utf-8')
    print(f"[OK] 示例 HTML 模板已创建: {template_file}")
    return template_file


def create_sample_pdf_template():
    """创建示例 PDF 模板文件（HTML 格式，用于 PDF 输出）"""
    html_content = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <title>{{title}}</title>
    <style>
        @page {
            size: A4;
            margin: 2cm;
        }
        body {
            font-family: "Microsoft YaHei", Arial, sans-serif;
            line-height: 1.6;
            color: #333;
        }
        h1 {
            text-align: center;
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
        }
        h2 {
            color: #34495e;
            margin-top: 30px;
            border-left: 4px solid #3498db;
            padding-left: 10px;
        }
        .content {
            margin: 20px 0;
            padding: 15px;
            background-color: #f9f9f9;
            border-left: 4px solid #3498db;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }
        th, td {
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }
        th {
            background-color: #3498db;
            color: white;
            font-weight: bold;
        }
        tr:nth-child(even) {
            background-color: #f2f2f2;
        }
        img {
            max-width: 100%;
            height: auto;
            margin: 20px 0;
        }
    </style>
</head>
<body>
    <h1>{{title}}</h1>
    
    <div class="content">
        {{content}}
    </div>
    
    <h2>产品信息表格</h2>
    {{table:products}}
    
    <h2>销售趋势图</h2>
    {{chart:sales:line}}
    
    <h2>公司 Logo</h2>
    {{image:logo}}
</body>
</html>"""
    
    # 保存 PDF 模板到 pdf 目录
    template_dir = Path("templateFile/templates/pdf")
    template_dir.mkdir(parents=True, exist_ok=True)
    template_file = template_dir / "sample_template.html"
    template_file.write_text(html_content, encoding='utf-8')
    print(f"[OK] 示例 PDF 模板已创建: {template_file}")
    return template_file


def test_template_upload():
    """测试模板上传功能"""
    print("\n" + "=" * 60)
    print("测试1: 模板上传功能")
    print("=" * 60)
    
    exporter = DocumentExporter()
    
    # 上传 Word 模板
    word_template = Path("templateFile/templates/word/sample_template.docx")
    if word_template.exists():
        print(f"\n上传 Word 模板: {word_template.name}")
        result = exporter.upload_template(
            template_file=word_template,
            template_name="report_template",
            change_log="初始版本 - 包含标题、内容、表格、图表、图片占位符"
        )
        print(f"  [OK] 模板名称: {result['template_name']}")
        print(f"  [OK] 版本号: {result['version']}")
        print(f"  [OK] 时间戳: {result['timestamp']}")
        print(f"  [OK] 文件路径: {result['file_path']}")
    else:
        print(f"  [ERROR] 模板文件不存在: {word_template}")
    
    # 上传 HTML 模板（用于 HTML 输出）
    html_template = Path("templateFile/templates/html/sample_template.html")
    if html_template.exists():
        print(f"\n上传 HTML 模板: {html_template.name}")
        result = exporter.upload_template(
            template_file=html_template,
            template_name="report_template",
            change_log="HTML 模板 - 用于 HTML 输出",
            format_type="html"
        )
        print(f"  [OK] 模板名称: {result['template_name']}")
        print(f"  [OK] 版本号: {result['version']}")
        print(f"  [OK] 时间戳: {result['timestamp']}")
        print(f"  [OK] 文件路径: {result['file_path']}")
    else:
        print(f"  [ERROR] HTML 模板文件不存在: {html_template}")
    
    # 上传 PDF 模板（HTML 格式，用于 PDF 输出）
    pdf_template = Path("templateFile/templates/pdf/sample_template.html")
    if pdf_template.exists():
        print(f"\n上传 PDF 模板: {pdf_template.name}")
        result = exporter.upload_template(
            template_file=pdf_template,
            template_name="report_template",
            change_log="PDF 模板 - 用于 PDF 输出",
            format_type="pdf"
        )
        print(f"  [OK] 模板名称: {result['template_name']}")
        print(f"  [OK] 版本号: {result['version']}")
        print(f"  [OK] 时间戳: {result['timestamp']}")
        print(f"  [OK] 文件路径: {result['file_path']}")
    else:
        print(f"  [ERROR] PDF 模板文件不存在: {pdf_template}")


def test_template_version_management():
    """测试模板版本管理"""
    print("\n" + "=" * 60)
    print("测试2: 模板版本管理")
    print("=" * 60)
    
    exporter = DocumentExporter()
    
    # 获取模板版本列表
    versions = exporter.template_manager.get_template_versions("report_template")
    
    if versions:
        print(f"\n模板 'report_template' 共有 {len(versions)} 个版本:")
        for v in versions:
            print(f"  版本 {v.version}:")
            print(f"    时间戳: {v.timestamp}")
            print(f"    创建时间: {v.created_at}")
            print(f"    变更日志: {v.change_log}")
            print(f"    文件路径: {v.file_path}")
    else:
        print("  [ERROR] 未找到模板版本")


def test_template_usage():
    """测试使用模板生成文档"""
    print("\n" + "=" * 60)
    print("测试3: 使用模板生成文档")
    print("=" * 60)
    
    exporter = DocumentExporter()
    
    # 准备测试数据
    test_data = {
        "title": "2024年度销售报告",
        "content": "本报告详细介绍了2024年度的销售情况和产品信息。",
        "tables": {
            "products": [
                {"产品名称": "无线鼠标", "价格": "29.99", "库存": "120"},
                {"产品名称": "键盘", "价格": "49.99", "库存": "85"},
                {"产品名称": "显示器", "价格": "199.99", "库存": "45"}
            ]
        },
        "charts": {
            "sales": {
                "type": "line",
                "data": [
                    {"x": "1月", "y": 100},
                    {"x": "2月", "y": 150},
                    {"x": "3月", "y": 200},
                    {"x": "4月", "y": 180},
                    {"x": "5月", "y": 220}
                ]
            }
        },
        "images": {
            "logo": ""  # 如果有图片可以添加路径或 Base64
        }
    }
    
    # 使用模板生成 Word 文档
    print("\n使用模板生成 Word 文档...")
    result_word = exporter.export_document(
        data=test_data,
        template_name="report_template",
        output_format="word"
    )
    
    if result_word.status == "success":
        print(f"  [OK] 成功! 文件: {result_word.result_file}")
        print(f"  [OK] 大小: {result_word.metadata.get('file_size_formatted', 'N/A')}")
        print(f"  [OK] 页数: {result_word.metadata.get('page_count', 0)}")
    else:
        print(f"  [ERROR] 失败: 查看错误日志 {result_word.problems_file}")
    
    # 使用模板生成 PDF 文档
    print("\n使用模板生成 PDF 文档...")
    result_pdf = exporter.export_document(
        data=test_data,
        template_name="report_template",
        output_format="pdf"
    )
    
    if result_pdf.status == "success":
        print(f"  [OK] 成功! 文件: {result_pdf.result_file}")
        print(f"  [OK] 大小: {result_pdf.metadata.get('file_size_formatted', 'N/A')}")
    else:
        print(f"  [ERROR] 失败: 查看错误日志 {result_pdf.problems_file}")


def check_templates(exporter: DocumentExporter):
    """检查三个模板（Word、PDF、HTML）是否齐全"""
    versions = exporter.template_manager.get_template_versions("report_template")
    
    if not versions:
        print("  [ERROR] 未找到任何模板版本")
        return
    
    word_versions = [v for v in versions if str(v.file_path).startswith('word')]
    pdf_versions = [v for v in versions if str(v.file_path).startswith('pdf')]
    html_versions = [v for v in versions if str(v.file_path).startswith('html')]
    
    print(f"\n模板统计:")
    print(f"  Word 模板: {len(word_versions)} 个版本")
    for v in word_versions:
        print(f"    - 版本 {v.version}: {v.file_path}")
    
    print(f"  PDF 模板: {len(pdf_versions)} 个版本")
    for v in pdf_versions:
        print(f"    - 版本 {v.version}: {v.file_path}")
    
    print(f"  HTML 模板: {len(html_versions)} 个版本")
    for v in html_versions:
        print(f"    - 版本 {v.version}: {v.file_path}")
    
    if word_versions and pdf_versions and html_versions:
        print("\n  [OK] 三个模板（Word、PDF、HTML）都已齐全！")
    else:
        missing = []
        if not word_versions:
            missing.append("Word")
        if not pdf_versions:
            missing.append("PDF")
        if not html_versions:
            missing.append("HTML")
        print(f"\n  [WARNING] 缺少以下模板: {', '.join(missing)}")


def test_template_version_upgrade():
    """测试模板版本升级"""
    print("\n" + "=" * 60)
    print("测试4: 模板版本升级")
    print("=" * 60)
    
    exporter = DocumentExporter()
    
    # 上传新版本的模板（更新版本）
    word_template = Path("templateFile/templates/word/sample_template.docx")
    if word_template.exists():
        print(f"\n上传新版本的 Word 模板...")
        result = exporter.upload_template(
            template_file=word_template,
            template_name="report_template",
            change_log="版本更新 - 优化样式和布局"
        )
        print(f"  [OK] 新版本号: {result['version']}")
        
        # 使用新版本生成文档
        print(f"\n使用新版本模板生成文档...")
        test_data = {
            "title": "2024年度销售报告（新版）",
            "content": "使用新版本模板生成的报告。",
            "tables": {"products": []},
            "charts": {},
            "images": {}
        }
        
        result = exporter.export_document(
            data=test_data,
            template_name="report_template",
            output_format="word",
            template_version=result['version']  # 指定使用新版本
        )
        
        if result.status == "success":
            print(f"  [OK] 使用版本 {result.metadata.get('template_used', 'N/A')} 成功生成文档")
            print(f"  [OK] 生成文件: {result.result_file}")
        else:
            print(f"  [ERROR] 生成失败")


def main():
    """主函数"""
    print("=" * 60)
    print("自定义模板功能测试")
    print("=" * 60)
    
    # 1. 创建示例模板
    print("\n创建示例模板文件...")
    create_sample_word_template()
    create_sample_html_template()  # HTML 模板
    create_sample_pdf_template()   # PDF 模板
    
    # 2. 测试模板上传
    test_template_upload()
    
    # 3. 测试版本管理
    test_template_version_management()
    
    # 4. 测试模板使用
    test_template_usage()
    
    # 5. 测试版本升级
    test_template_version_upgrade()
    
    print("\n" + "=" * 60)
    print("测试完成！")
    print("=" * 60)
    print("\n生成的文件位置:")
    print(f"  Word: templateFile/output/word_version/")
    print(f"  PDF:  templateFile/output/pdf_version/")
    print(f"  HTML: templateFile/output/html_version/")
    print(f"\n模板文件位置:")
    print(f"  Word: templateFile/templates/word/")
    print(f"  PDF:  templateFile/templates/pdf/")
    print(f"  HTML: templateFile/templates/html/")
    print(f"\n版本元数据:")
    print(f"  位置: templateFile/templates/metadata/")
    
    # 检查三个模板是否齐全
    print("\n" + "=" * 60)
    print("检查三个模板是否齐全:")
    print("=" * 60)
    check_templates(exporter)


if __name__ == "__main__":
    main()

