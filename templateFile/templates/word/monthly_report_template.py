"""
Word模板渲染器入口
用于从HTML格式的Jinja2模板生成Word文档
"""
from pathlib import Path
from src.utils.word_template_renderer import render_word_from_template


def generate_word_document(data: dict, output_path: Path) -> Path:
    """
    生成Word文档
    
    Args:
        data: 数据字典
        output_path: 输出路径
    
    Returns:
        生成的文档路径
    """
    doc = render_word_from_template(data)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(output_path))
    return output_path

