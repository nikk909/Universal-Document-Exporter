"""
检查三个模板（Word、PDF、HTML）是否齐全
"""
import sys
from pathlib import Path

# 添加项目根目录到路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.core.exporter import DocumentExporter


def check_templates():
    """检查三个模板是否齐全"""
    print("=" * 60)
    print("检查三个模板（Word、PDF、HTML）是否齐全")
    print("=" * 60)
    
    exporter = DocumentExporter()
    
    # 获取模板版本列表
    versions = exporter.template_manager.get_template_versions("report_template")
    
    if not versions:
        print("\n[ERROR] 未找到任何模板版本")
        return
    
    word_versions = [v for v in versions if str(v.file_path).startswith('word')]
    pdf_versions = [v for v in versions if str(v.file_path).startswith('pdf')]
    html_versions = [v for v in versions if str(v.file_path).startswith('html')]
    
    print(f"\n模板统计:")
    print(f"  Word 模板: {len(word_versions)} 个版本")
    for v in word_versions[-3:]:  # 显示最新的3个版本
        print(f"    - 版本 {v.version}: {v.file_path}")
    
    print(f"\n  PDF 模板: {len(pdf_versions)} 个版本")
    for v in pdf_versions[-3:]:  # 显示最新的3个版本
        print(f"    - 版本 {v.version}: {v.file_path}")
    
    print(f"\n  HTML 模板: {len(html_versions)} 个版本")
    for v in html_versions[-3:]:  # 显示最新的3个版本
        print(f"    - 版本 {v.version}: {v.file_path}")
    
    # 检查文件是否存在
    print(f"\n文件存在性检查:")
    
    all_exist = True
    for v in word_versions:
        file_path = exporter.template_manager.template_dir / v.file_path
        exists = file_path.exists()
        if not exists:
            all_exist = False
            print(f"  [ERROR] Word 版本 {v.version} 文件不存在: {file_path}")
    
    for v in pdf_versions:
        file_path = exporter.template_manager.template_dir / v.file_path
        exists = file_path.exists()
        if not exists:
            all_exist = False
            print(f"  [ERROR] PDF 版本 {v.version} 文件不存在: {file_path}")
    
    for v in html_versions:
        file_path = exporter.template_manager.template_dir / v.file_path
        exists = file_path.exists()
        if not exists:
            all_exist = False
            print(f"  [ERROR] HTML 版本 {v.version} 文件不存在: {file_path}")
    
    # 总结
    print(f"\n" + "=" * 60)
    if word_versions and pdf_versions and html_versions:
        print("[OK] 三个模板（Word、PDF、HTML）都已齐全！")
        print(f"\n目录结构:")
        print(f"  Word: templateFile/templates/word/ ({len(word_versions)} 个版本)")
        print(f"  PDF:  templateFile/templates/pdf/  ({len(pdf_versions)} 个版本)")
        print(f"  HTML: templateFile/templates/html/ ({len(html_versions)} 个版本)")
    else:
        missing = []
        if not word_versions:
            missing.append("Word")
        if not pdf_versions:
            missing.append("PDF")
        if not html_versions:
            missing.append("HTML")
        print(f"[WARNING] 缺少以下模板: {', '.join(missing)}")
    
    print("=" * 60)


if __name__ == "__main__":
    check_templates()

