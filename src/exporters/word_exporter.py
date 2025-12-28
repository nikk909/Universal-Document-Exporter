"""
Word 导出器
使用 python-docx 生成 Word 文档
支持 Jinja2 模板渲染（当模板包含 Jinja2 语法时）
"""
from pathlib import Path
from typing import Optional
from docx import Document
from docx.shared import Pt
from jinja2 import Environment
from src.processors.table_processor import TableProcessor
from src.processors.chart_processor import ChartProcessor
from src.processors.image_processor import ImageProcessor
from src.models.data_models import DataStructure
from src.exporters.base_exporter import BaseExporter


class WordExporter(BaseExporter):
    """
    Word 文档导出器
    使用 python-docx 库操作 Word 文档
    """
    
    def __init__(self):
        """初始化 Word 导出器"""
        super().__init__()
        self.table_processor = TableProcessor()
        self.chart_processor = ChartProcessor()
        self.image_processor = ImageProcessor()
        # 创建 Jinja2 环境（用于支持 Jinja2 模板语法）
        self.jinja2_env = Environment(
            trim_blocks=True,
            lstrip_blocks=True,
            keep_trailing_newline=True
        )
    
    def export(
        self,
        template_path: Optional[Path],
        data: DataStructure,
        output_path: Path
    ) -> Path:
        """
        导出 Word 文档
        
        Args:
            template_path: Word 模板文件路径（.docx），如果为 None 则使用默认模板
            data: 标准化的数据结构
            output_path: 输出文件路径
        
        Returns:
            生成的文档路径
        """
        # 如果没有模板，使用默认模板生成器
        if template_path is None or not template_path.exists():
            from src.core.default_template_generator import DefaultTemplateGenerator
            doc = DefaultTemplateGenerator.generate_word_template(data)
        else:
            # 加载模板
            doc = self.fill_template(template_path, data)
        
        # 保存文档
        output_path.parent.mkdir(parents=True, exist_ok=True)
        doc.save(str(output_path))
        
        return output_path
    
    def fill_template(
        self,
        template_path: Path,
        data: DataStructure
    ) -> Document:
        """
        填充 Word 模板数据
        支持 Jinja2 模板语法（如果模板包含 {% for %} 等语法）
        
        Args:
            template_path: 模板文件路径
            data: 数据结构
        
        Returns:
            填充后的 Document 对象
        """
        # 加载模板
        doc = Document(str(template_path))
        
        # 检查模板是否包含 Jinja2 语法
        template_text = '\n'.join([para.text for para in doc.paragraphs])
        has_jinja2 = '{%' in template_text or '{{' in template_text and '.' in template_text
        
        if has_jinja2 and hasattr(data, 'data'):
            # 使用 Jinja2 渲染
            return self._fill_template_with_jinja2(template_path, data)
        
        # 使用原有的简单占位符替换
        # 处理所有段落
        for paragraph in doc.paragraphs:
            # 替换文本占位符
            paragraph.text = self.replace_text_placeholder(paragraph.text, data)
            
            # 处理表格占位符
            for table_name, table_data in data.tables.items():
                if f"{{{{table:{table_name}}}}}" in paragraph.text:
                    self.table_processor.process_for_word(
                        doc, table_name, table_data
                    )
            
            # 处理图表占位符
            for chart_name, chart_info in data.charts.items():
                if f"{{{{chart:{chart_name}}}}}" in paragraph.text:
                    chart_type = chart_info.get('type', 'line')
                    chart_data = chart_info.get('data', {})
                    self.chart_processor.process_for_word(
                        doc, chart_name, chart_data, chart_type
                    )
            
            # 处理图片占位符
            for image_name, image_source in data.images.items():
                if f"{{{{image:{image_name}}}}}" in paragraph.text:
                    self.image_processor.process_for_word(
                        doc, image_name, image_source
                    )
        
        # 处理表格中的占位符（如果模板中有表格）
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    # 替换文本占位符
                    cell.text = self.replace_text_placeholder(cell.text, data)
        
        return doc
    
    def _fill_template_with_jinja2(
        self,
        template_path: Path,
        data: DataStructure
    ) -> Document:
        """
        使用 Jinja2 渲染 Word 模板
        
        Args:
            template_path: 模板文件路径
            data: 数据结构
        
        Returns:
            填充后的 Document 对象
        """
        # 加载模板文档
        doc = Document(str(template_path))
        
        # 提取所有段落文本
        template_lines = [para.text for para in doc.paragraphs]
        template_text = '\n'.join(template_lines)
        
        # 准备 Jinja2 模板变量（使用原始数据）
        template_vars = {}
        
        # 添加常用Jinja2全局变量（先添加，确保不会被覆盖）
        from datetime import datetime as dt_class
        # 提供now作为datetime对象（用于显示当前时间）
        template_vars['now'] = dt_class.now()
        # 提供datetime类（用于模板中使用datetime.now()）
        template_vars['datetime'] = dt_class
        # 提供一个now函数（用于模板中使用now()）
        template_vars['now_func'] = lambda: dt_class.now()
        
        # 如果数据包含原始 JSON 数据（data.data），先展开它
        if hasattr(data, 'data') and isinstance(data.data, dict):
            # 直接展开 data.data 中的所有键到模板变量（包括 tasks_by_assignee 等）
            # 这样可以访问所有模板需要的变量
            for key, value in data.data.items():
                # 避免覆盖重要的全局变量
                if key not in ['title', 'content', 'tables', 'charts', 'images', 'datetime', 'now', 'now_func']:
                    template_vars[key] = value
            
            # 如果 data.data 中有嵌套的 'data' 键，也展开它
            if 'data' in data.data and isinstance(data.data['data'], dict):
                for key, value in data.data['data'].items():
                    # 避免覆盖重要的全局变量
                    if key not in ['title', 'content', 'tables', 'charts', 'images', 'datetime', 'now', 'now_func']:
                        template_vars[key] = value
            
            # 同时保留整个 data.data 结构，以防需要访问其他字段
            template_vars['_data'] = data.data
        
        # 添加标准字段（最后添加，确保优先级）
        template_vars['title'] = getattr(data, 'title', '')
        template_vars['content'] = getattr(data, 'content', '')
        template_vars['tables'] = getattr(data, 'tables', {})
        template_vars['charts'] = getattr(data, 'charts', {})
        template_vars['images'] = getattr(data, 'images', {})
        
        # 使用 Jinja2 渲染
        try:
            jinja2_template = self.jinja2_env.from_string(template_text)
            rendered_text = jinja2_template.render(**template_vars)
        except Exception as e:
            print(f"Jinja2 渲染错误: {e}")
            import traceback
            traceback.print_exc()
            # 渲染失败，返回原始文档
            return doc
        
        # 从渲染后的文本创建新文档
        new_doc = self._create_doc_from_rendered_text(rendered_text, doc)
        
        return new_doc
    
    def _create_doc_from_rendered_text(self, text: str, reference_doc: Document = None) -> Document:
        """
        从渲染后的文本创建 Word 文档
        
        Args:
            text: 渲染后的文本内容
            reference_doc: 参考文档（用于复制样式）
        
        Returns:
            Word 文档对象
        """
        doc = Document()
        
        # 设置默认样式
        style = doc.styles['Normal']
        font = style.font
        font.name = '宋体'
        font.size = Pt(12)
        
        lines = text.split('\n')
        in_table = False
        table_rows = []
        
        for i, line in enumerate(lines):
            line_stripped = line.strip()
            
            if not line_stripped:
                if in_table and table_rows:
                    # 结束表格
                    self._create_table_from_rows(doc, table_rows)
                    table_rows = []
                    in_table = False
                doc.add_paragraph()
                continue
            
            # 检查是否是表格行（Markdown 表格格式）
            if line_stripped.startswith('|') and '|' in line_stripped[1:]:
                if not in_table:
                    in_table = True
                    table_rows = []
                
                # 解析表格行（使用 | 分割，去掉首尾空元素）
                parts = line_stripped.split('|')
                # 去掉首尾空字符串
                if parts and not parts[0].strip():
                    parts = parts[1:]
                if parts and not parts[-1].strip():
                    parts = parts[:-1]
                
                # 提取单元格内容
                cells = [cell.strip() for cell in parts if cell.strip() or True]  # 保留空单元格
                table_rows.append(cells)
                
                # 检查下一行是否是表格行
                if i < len(lines) - 1:
                    next_line = lines[i + 1].strip()
                    # 如果下一行不是表格行，或者下一行是空行，结束当前表格
                    if not (next_line.startswith('|') and '|' in next_line[1:]):
                        # 下一行不是表格，处理当前表格
                        if table_rows:
                            self._create_table_from_rows(doc, table_rows)
                            table_rows = []
                            in_table = False
            else:
                if in_table and table_rows:
                    # 结束表格
                    self._create_table_from_rows(doc, table_rows)
                    table_rows = []
                    in_table = False
                
                # 处理不同类型的段落
                if line_stripped.startswith('#### '):
                    doc.add_heading(line_stripped.replace('#### ', ''), level=4)
                elif line_stripped.startswith('##### '):
                    doc.add_heading(line_stripped.replace('##### ', ''), level=5)
                elif line_stripped.startswith('### '):
                    doc.add_heading(line_stripped.replace('### ', ''), level=3)
                elif line_stripped.startswith('## '):
                    doc.add_heading(line_stripped.replace('## ', ''), level=2)
                elif line_stripped.startswith('# '):
                    doc.add_heading(line_stripped.replace('# ', ''), level=1)
                elif line_stripped.startswith('- '):
                    doc.add_paragraph(line_stripped[2:], style='List Bullet')
                elif line_stripped.startswith('▶'):
                    doc.add_paragraph(line_stripped)
                elif line_stripped.startswith('---'):
                    doc.add_paragraph('─' * 50)
                else:
                    doc.add_paragraph(line_stripped)
        
        # 处理最后的表格
        if in_table and table_rows:
            self._create_table_from_rows(doc, table_rows)
        
        return doc
    
    def _create_table_from_rows(self, doc: Document, rows: list):
        """
        从行数据创建 Word 表格
        
        Args:
            doc: Word 文档对象
            rows: 表格行数据（每行是一个单元格列表）
        """
        if not rows or len(rows) < 1:
            return
        
        # 过滤掉 Markdown 表格分隔行（只包含 - 的行）
        filtered_rows = []
        for row in rows:
            # 检查是否是分隔行（所有单元格都只包含 - 和空格）
            is_separator = True
            for cell in row:
                cell_clean = cell.replace('-', '').replace('|', '').replace(':', '').strip()
                if cell_clean:
                    is_separator = False
                    break
            
            if not is_separator:
                filtered_rows.append(row)
        
        if len(filtered_rows) < 1:
            return
        
        # 确定列数（使用第一行作为参考）
        if len(filtered_rows) > 0:
            num_cols = len(filtered_rows[0])
        else:
            num_cols = max(len(row) for row in filtered_rows) if filtered_rows else 0
        
        if num_cols == 0:
            return
        
        num_rows = len(filtered_rows)
        
        # 创建表格
        table = doc.add_table(rows=num_rows, cols=num_cols)
        table.style = 'Light Grid Accent 1'
        
        # 填充数据
        for row_idx, row_data in enumerate(filtered_rows):
            for col_idx in range(num_cols):
                if col_idx < len(row_data):
                    cell_text = str(row_data[col_idx]).strip()
                else:
                    cell_text = ''
                table.rows[row_idx].cells[col_idx].text = cell_text
        
        # 设置表头样式（第一行加粗）
        if num_rows > 0:
            header_cells = table.rows[0].cells
            for cell in header_cells:
                for paragraph in cell.paragraphs:
                    for run in paragraph.runs:
                        run.bold = True

