"""
测试无模板导出功能
验证根据 JSON/CSV 文件直接生成 Word/PDF/HTML 文档
"""
from pathlib import Path
from src.core.exporter import DocumentExporter


def test_no_template_export():
    """测试无模板导出"""
    print("=" * 60)
    print("测试无模板导出功能")
    print("=" * 60)
    
    # 初始化导出器
    exporter = DocumentExporter()
    
    # 测试1：从 JSON 文件导出 Word（无模板）
    print("\n测试1：从 JSON 文件导出 Word（无模板）")
    json_file = Path("tests/test_data/test1/sample-1.json")
    
    if json_file.exists():
        result = exporter.export_document(
            data=json_file,
            template_name=None,  # 无模板，使用默认模板生成器
            output_format="word"
        )
        
        print(f"✓ 导出状态: {result.status}")
        print(f"✓ 导出文件: {result.result_file}")
        print(f"✓ 文件大小: {result.metadata.get('file_size_formatted', 'N/A')}")
        print(f"✓ 页数: {result.metadata.get('page_count', 0)}")
        print(f"✓ 生成耗时: {result.metadata.get('generation_time', 0):.2f} 秒")
        print(f"✓ 使用的模板: {result.metadata.get('template_used', 'N/A')}")
        
        # 验证文件是否存在
        if result.result_file.exists():
            print(f"✓ 文件已成功生成: {result.result_file}")
        else:
            print(f"✗ 文件生成失败")
    else:
        print(f"✗ 测试文件不存在: {json_file}")
    
    # 测试2：从 JSON 文件导出 PDF（无模板）
    print("\n测试2：从 JSON 文件导出 PDF（无模板）")
    if json_file.exists():
        result = exporter.export_document(
            data=json_file,
            template_name=None,
            output_format="pdf"
        )
        
        print(f"✓ 导出状态: {result.status}")
        print(f"✓ 导出文件: {result.result_file}")
        print(f"✓ 文件大小: {result.metadata.get('file_size_formatted', 'N/A')}")
        
        if result.result_file.exists():
            print(f"✓ 文件已成功生成: {result.result_file}")
    
    # 测试3：从 JSON 文件导出 HTML（无模板）
    print("\n测试3：从 JSON 文件导出 HTML（无模板）")
    if json_file.exists():
        result = exporter.export_document(
            data=json_file,
            template_name=None,
            output_format="html"
        )
        
        print(f"✓ 导出状态: {result.status}")
        print(f"✓ 导出文件: {result.result_file}")
        print(f"✓ 文件大小: {result.metadata.get('file_size_formatted', 'N/A')}")
        
        if result.result_file.exists():
            print(f"✓ 文件已成功生成: {result.result_file}")
            # 读取并显示部分内容
            content = result.result_file.read_text(encoding='utf-8')
            print(f"✓ HTML 内容长度: {len(content)} 字符")
    
    # 测试4：从 CSV 文件导出（无模板）
    print("\n测试4：从 CSV 文件导出 Word（无模板）")
    csv_file = Path("tests/test_data/test2/sample-1.csv")
    
    if csv_file.exists():
        result = exporter.export_document(
            data=csv_file,
            template_name=None,
            output_format="word"
        )
        
        print(f"✓ 导出状态: {result.status}")
        print(f"✓ 导出文件: {result.result_file}")
        
        if result.result_file.exists():
            print(f"✓ 文件已成功生成: {result.result_file}")
    else:
        print(f"✗ 测试文件不存在: {csv_file}")
    
    print("\n" + "=" * 60)
    print("测试完成！")
    print("=" * 60)
    print("\n生成的文件位置：")
    print(f"- Word: templateFile/output/word_version/")
    print(f"- PDF: templateFile/output/pdf_version/")
    print(f"- HTML: templateFile/output/html_version/")
    print(f"- 日志: logs/export_logs/ 和 logs/error_logs/")


if __name__ == "__main__":
    test_no_template_export()




