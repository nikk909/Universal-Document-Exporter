"""
简单运行脚本 - 使用默认模板运行 sample-1.json
"""
from pathlib import Path
from src.core.exporter import DocumentExporter

def main():
    """运行 sample-1.json 生成文档"""
    print("=" * 60)
    print("使用默认模板运行 sample-1.json")
    print("=" * 60)
    
    # 初始化导出器
    exporter = DocumentExporter()
    
    # JSON 文件路径
    json_file = Path("tests/test_data/test1/sample-1.json")
    
    if not json_file.exists():
        print(f"错误: 文件不存在 - {json_file}")
        return
    
    print(f"\n输入文件: {json_file}")
    print(f"模板: 默认模板（自动生成）")
    
    # 生成 Word 文档
    print("\n[1/3] 正在生成 Word 文档...")
    result_word = exporter.export_document(
        data=json_file,
        template_name=None,  # 使用默认模板
        output_format="word"
    )
    
    if result_word.status == "success":
        print(f"  成功! 文件: {result_word.result_file}")
        print(f"  大小: {result_word.metadata.get('file_size_formatted', 'N/A')}")
        print(f"  页数: {result_word.metadata.get('page_count', 0)}")
    else:
        print(f"  失败: 查看错误日志 {result_word.problems_file}")
    
    # 生成 HTML 文档
    print("\n[2/3] 正在生成 HTML 文档...")
    result_html = exporter.export_document(
        data=json_file,
        template_name=None,
        output_format="html"
    )
    
    if result_html.status == "success":
        print(f"  成功! 文件: {result_html.result_file}")
        print(f"  大小: {result_html.metadata.get('file_size_formatted', 'N/A')}")
    else:
        print(f"  失败: 查看错误日志 {result_html.problems_file}")
    
    # 尝试生成 PDF 文档
    print("\n[3/3] 正在生成 PDF 文档...")
    result_pdf = exporter.export_document(
        data=json_file,
        template_name=None,
        output_format="pdf"
    )
    
    if result_pdf.status == "success":
        print(f"  成功! 文件: {result_pdf.result_file}")
        print(f"  大小: {result_pdf.metadata.get('file_size_formatted', 'N/A')}")
    else:
        print(f"  失败: PDF 生成需要配置 GTK+ 库")
        print(f"  错误日志: {result_pdf.problems_file}")
    
    print("\n" + "=" * 60)
    print("完成!")
    print("=" * 60)
    print("\n生成的文件位置:")
    print(f"  Word: templateFile/output/word_version/")
    print(f"  HTML: templateFile/output/html_version/")
    print(f"  PDF:  templateFile/output/pdf_version/")
    print(f"\n日志文件:")
    print(f"  导出日志: logs/export_logs/")
    print(f"  错误日志: logs/error_logs/")

if __name__ == "__main__":
    main()

