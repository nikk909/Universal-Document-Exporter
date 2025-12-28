"""
测试 PDF 生成
"""
from pathlib import Path
from src.core.exporter import DocumentExporter

def main():
    """测试 PDF 生成"""
    print("=" * 60)
    print("测试 PDF 生成")
    print("=" * 60)
    
    exporter = DocumentExporter()
    json_file = Path("tests/test_data/test1/sample-1.json")
    
    if not json_file.exists():
        print(f"错误: 文件不存在 - {json_file}")
        return
    
    print(f"\n输入文件: {json_file}")
    print(f"模板: 默认模板（自动生成）")
    print(f"\n正在生成 PDF 文档...")
    
    result = exporter.export_document(
        data=json_file,
        template_name=None,
        output_format="pdf"
    )
    
    if result.status == "success":
        print(f"\n✓ 成功! PDF 文件: {result.result_file}")
        print(f"  大小: {result.metadata.get('file_size_formatted', 'N/A')}")
    else:
        print(f"\n✗ 失败!")
        print(f"  错误日志: {result.problems_file}")
        if result.problems_file.exists():
            print(f"\n错误详情:")
            print(result.problems_file.read_text(encoding='utf-8'))

if __name__ == "__main__":
    main()

