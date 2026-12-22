# 月度报表模板渲染指南

本文档说明如何使用Jinja2模板渲染sample-1.json格式的数据为HTML、PDF、DOCX三种格式的标准化报表。

## 一、数据格式

输入的JSON数据格式（sample-1.json）：

```json
{
  "document": {
    "title": "月度报表",
    "date": "2024-05-31"
  },
  "table_data": [
    {"部门": "销售", "销售额": 120000, "增长率": 0.12},
    {"部门": "研发", "销售额": 90000, "增长率": 0.08},
    {"部门": "运营", "销售额": 60000, "增长率": 0.05}
  ],
  "table_merge": {
    "merge_rows": [
      {"start_row": 0, "end_row": 1, "start_col": 0, "end_col": 0}
    ]
  },
  "chart_data": {
    "type": "line",
    "title": "本月销售趋势",
    "x_label": "周次",
    "y_label": "销售额",
    "series": [
      {"name": "销售额", "points": [20000, 25000, 23000, 27000, 30000, 32000, 31000]}
    ],
    "labels": ["W1", "W2", "W3", "W4", "W5", "W6", "W7"]
  },
  "images": [
    {"src": "base64:iVBORw0KGgo...", "alt": "签名", "width": 200, "height": 50},
    {"src": "/image/images.jpg", "alt": "公司徽标", "width": 100, "height": 40}
  ]
}
```

## 二、HTML模板渲染

### 模板位置
`templateFile/templates/html/monthly_report_template.html`

### 渲染逻辑说明

1. **表格合并**：
   - 使用`process_table_with_merge()`函数预处理表格数据
   - 函数返回包含`columns`、`cells`（每个单元格包含`value`、`rowspan`、`colspan`、`is_merged`）的结构
   - 模板中遍历cells，跳过`is_merged=True`的单元格，为有rowspan/colspan的单元格添加相应属性

2. **图表渲染**：
   - 引入Chart.js库（CDN）：`https://cdn.jsdelivr.net/npm/chart.js@3.9.1/dist/chart.min.js`
   - 在模板底部使用JavaScript代码渲染图表
   - 从`chart_data.series[].points`和`chart_data.labels`提取数据
   - 支持折线图（line）和柱状图（bar）类型

3. **图片处理**：
   - 使用`process_image_src()`函数处理图片源
   - `base64:`前缀的图片自动转换为`data:image/png;base64,...`格式
   - 本地路径图片读取后转换为base64 data URI
   - 图片在文档末尾右侧对齐显示

### 使用示例

```python
from pathlib import Path
from src.core.exporter import DocumentExporter
from src.core.data_processor import DataProcessor

# 初始化
exporter = DocumentExporter()
data_processor = DataProcessor()

# 处理数据
data = json.loads(Path("tests/test_data/test3/sample-1.json").read_text())
data_structure = data_processor.process(data)

# 导出HTML
result = exporter.export_document(
    data=data_structure,
    template_name="monthly_report_template",  # 模板需要先上传
    output_format="html"
)
```

## 三、PDF模板渲染

### 模板位置
`templateFile/templates/html/monthly_report_template_pdf.html`

### 渲染逻辑说明

1. **表格合并**：与HTML模板相同，使用`process_table_with_merge()`函数

2. **图表渲染**：
   - PDF使用WeasyPrint渲染，不支持JavaScript，因此Chart.js无法使用
   - 需要在后端预先生成图表图片，然后通过`chart_image`变量传递给模板
   - 如果`chart_image`不存在，则显示图表数据的文本描述

3. **图片处理**：与HTML模板相同

4. **样式适配**：
   - 使用`@page`规则设置A4纸张大小和边距
   - 移除JavaScript相关代码
   - 确保所有样式在打印时正确显示

### 使用示例

```python
# PDF导出器会自动处理图表预渲染
result = exporter.export_document(
    data=data_structure,
    template_name="monthly_report_template_pdf",
    output_format="pdf"
)
```

## 四、DOCX模板渲染

### 渲染方式

DOCX格式不使用Jinja2模板（因为Word文档是二进制格式），而是使用专门的渲染函数。

### 渲染脚本位置
`src/utils/monthly_report_renderer.py`

### 渲染逻辑说明

1. **表格合并**：
   - 使用`python-docx`的`add_table()`创建表格
   - 使用`cell1.merge(cell2)`方法合并单元格
   - 根据`table_merge.merge_rows`配置执行合并操作
   - 应用Word"专业型"样式：`Light Grid Accent 1`

2. **图表渲染**：
   - 使用`ChartProcessor.generate_chart()`生成图表图片（PNG格式）
   - 使用`run.add_picture()`将图片插入到文档
   - 图表宽度设置为6英寸

3. **图片处理**：
   - 使用`ImageProcessor.load_image()`处理Base64和本地路径
   - 图片在文档末尾右对齐显示
   - 每个图片下方添加说明文字

### 使用示例

```python
from src.utils.monthly_report_renderer import render_docx_monthly_report
import json
from pathlib import Path

# 加载数据
data = json.loads(Path("tests/test_data/test3/sample-1.json").read_text())

# 渲染DOCX
output_path = Path("templateFile/output/result/monthly_report.docx")
render_docx_monthly_report(data, output_path)
```

或者使用导出器：

```python
result = exporter.export_document(
    data=data_structure,
    template_name=None,  # DOCX使用默认模板生成器，它会调用专门的渲染函数
    output_format="word"
)
```

## 五、关键修复点

### 1. 表格合并修复

**问题**：之前表格合并逻辑在Jinja2模板中过于复杂，导致渲染错误。

**解决方案**：
- 在Python后端使用`process_table_with_merge()`函数预处理表格
- 生成包含合并信息的单元格结构，模板只需简单遍历

### 2. 图表渲染修复

**问题**：图表数据为空或显示为乱码。

**解决方案**：
- HTML：使用Chart.js，正确提取`series[].points`和`labels`数据
- PDF：后端预生成图表图片
- DOCX：使用`ChartProcessor`生成图片后插入

### 3. 图片处理修复

**问题**：Base64图片无法插入，本地路径无效。

**解决方案**：
- 创建`process_image_src()`函数统一处理图片源
- `base64:`前缀自动转换为data URI
- 本地路径自动读取并转换为base64

### 4. HTML合法性修复

**问题**：生成的HTML不完整或格式错误。

**解决方案**：
- 确保HTML包含完整的`<!DOCTYPE html>`声明
- 所有标签正确闭合
- 使用合法的HTML5结构

## 六、模板注册和使用

### 上传模板

```bash
python main.py --upload-template templateFile/templates/html/monthly_report_template.html -t monthly_report_template --format-type html

python main.py --upload-template templateFile/templates/html/monthly_report_template_pdf.html -t monthly_report_template_pdf --format-type html
```

### 使用模板生成报表

```bash
python main.py -i tests/test_data/test3/sample-1.json -t monthly_report_template -f html pdf
```

对于DOCX格式，使用默认模板生成器即可自动处理所有功能。

## 七、输出位置

所有输出文件按照`fuction.txt`要求保存在：
- **导出文件**：`templateFile/output/result/result_{timestamp}.{ext}`
- **导出报告**：`templateFile/output/log/log_{timestamp}.txt`
- **错误日志**：`templateFile/output/problems/problems_{timestamp}_{format}.txt`

