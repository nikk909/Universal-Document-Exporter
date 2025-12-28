# 无模板导出功能说明

## 功能概述

当没有指定模板时，系统会根据输入的 JSON/CSV 文件自动生成格式规范的 Word/PDF/HTML 文档。

## 实现逻辑

### 1. 数据智能解析

**JSON 文件处理**：
- 自动识别标题（从 `title`、`name`、`store` 等字段）
- 自动提取表格数据（识别列表结构，转换为表格）
- 递归查找嵌套的表格数据
- 保留原始 JSON 数据用于详细展示

**CSV 文件处理**：
- 使用 pandas 读取 CSV
- 自动转换为表格格式
- 使用文件名作为标题

### 2. 默认模板生成器

**Word 文档生成**：
- 自动创建格式规范的 Word 文档
- 包含标题、内容、表格等元素
- 使用标准样式（宋体、12号字体）
- 表格使用 "Light Grid Accent 1" 样式
- 支持嵌套 JSON 数据的展示

**HTML 文档生成**：
- 生成完整的 HTML5 文档
- 包含 CSS 样式（响应式设计）
- 表格样式美观（斑马纹、悬停效果）
- 支持嵌套数据的层次展示

**PDF 文档生成**：
- 通过 HTML 转换为 PDF（使用 weasyprint）
- 保持 HTML 的样式和格式

### 3. 文件生成流程

```
输入 JSON/CSV
    ↓
数据解析（DataProcessor）
    ↓
智能提取结构化数据
    ↓
默认模板生成器（DefaultTemplateGenerator）
    ↓
导出器生成文档（WordExporter/PDFExporter/HTMLExporter）
    ↓
格式校验（Validator）
    ↓
生成三个文件：
  - result_{timestamp}.{ext}  (导出文件)
  - log_{timestamp}.txt      (导出报告)
  - problems_{timestamp}.txt (错误日志)
```

## 使用方法

### 基本用法（无模板）

```python
from pathlib import Path
from src.core.exporter import DocumentExporter

# 初始化导出器
exporter = DocumentExporter()

# 从 JSON 文件导出 Word（无模板）
result = exporter.export_document(
    data=Path("tests/test_data/test1/sample-1.json"),
    template_name=None,  # None 表示无模板，使用默认模板生成器
    output_format="word"
)

print(f"导出状态: {result.status}")
print(f"导出文件: {result.result_file}")
print(f"文件大小: {result.metadata['file_size_formatted']}")
print(f"页数: {result.metadata['page_count']}")
```

### 导出不同格式

```python
# 导出 Word
result = exporter.export_document(
    data=Path("data.json"),
    template_name=None,
    output_format="word"
)

# 导出 PDF
result = exporter.export_document(
    data=Path("data.json"),
    template_name=None,
    output_format="pdf"
)

# 导出 HTML
result = exporter.export_document(
    data=Path("data.json"),
    template_name=None,
    output_format="html"
)
```

### 从 CSV 导出

```python
result = exporter.export_document(
    data=Path("data.csv"),
    template_name=None,
    output_format="word"
)
```

## 生成的文件

每次导出会在 `templateFile/output/{format}_version/` 目录下生成三个文件：

1. **result_{timestamp}.{ext}**
   - Word: `.docx` 格式
   - PDF: `.pdf` 格式
   - HTML: `.html` 格式
   - 包含完整的数据内容，格式规范

2. **log_{timestamp}.txt**
   - 导出报告
   - 包含：文件大小、页数、生成耗时、处理数据量等

3. **problems_{timestamp}.txt**
   - 错误日志
   - 记录格式错误、数据缺失等提示

## 数据格式要求

### JSON 文件格式

支持任意 JSON 结构，系统会智能识别：

```json
{
  "store": {
    "name": "商店名称",
    "products": [
      {
        "id": "P001",
        "name": "产品名称",
        "price": 29.99
      }
    ]
  }
}
```

系统会自动：
- 提取 `store.name` 作为标题
- 将 `products` 列表转换为表格
- 保留完整的 JSON 结构用于详细展示

### CSV 文件格式

标准 CSV 格式，第一行为列名：

```csv
姓名,年龄,城市
张三,25,北京
李四,30,上海
```

## 格式规范保证

### Word 文档
- ✅ 标准字体（宋体，12号）
- ✅ 标题居中显示
- ✅ 表格样式统一（Light Grid Accent 1）
- ✅ 表头加粗
- ✅ 数据对齐规范

### HTML 文档
- ✅ HTML5 标准格式
- ✅ 响应式 CSS 样式
- ✅ 表格样式美观（斑马纹、悬停效果）
- ✅ 层次结构清晰

### PDF 文档
- ✅ 基于 HTML 转换，保持样式
- ✅ 标准 PDF 格式
- ✅ 可打印、可分享

## 数据完整性验证

系统会自动验证：
- ✅ 文件是否成功生成
- ✅ 文件大小是否正常
- ✅ 数据是否完整填充
- ✅ 表格行数是否匹配
- ✅ 必需字段是否存在

## 目录结构检查

生成的文件会保存在：

```
templateFile/
└── output/
    ├── word_version/
    │   ├── result_20240115_143022.docx
    │   └── ...
    ├── pdf_version/
    │   ├── result_20240115_143022.pdf
    │   └── ...
    └── html_version/
        ├── result_20240115_143022.html
        └── ...

logs/
├── export_logs/
│   ├── log_20240115_143022.txt
│   └── ...
└── error_logs/
    ├── problems_20240115_143022.txt
    └── ...
```

## 测试验证

运行测试脚本：

```bash
python test_no_template.py
```

测试会验证：
- ✅ JSON 文件导出 Word/PDF/HTML
- ✅ CSV 文件导出 Word
- ✅ 文件生成成功
- ✅ 文件格式正确
- ✅ 数据完整

## 注意事项

1. **依赖安装**：需要先安装依赖
   ```bash
   pip install -r requirements.txt
   ```

2. **模板优先级**：如果指定了 `template_name`，会优先使用模板；如果模板不存在，会自动降级到默认模板生成器

3. **数据格式**：复杂的嵌套 JSON 会被完整保留，在文档中以层次结构展示

4. **文件命名**：所有文件使用时间戳命名，确保唯一性

## 总结

✅ **功能完整**：支持无模板导出 Word/PDF/HTML  
✅ **格式规范**：自动生成格式规范的文档  
✅ **数据完整**：完整保留源文件内容  
✅ **智能识别**：自动识别标题、表格等结构化数据  
✅ **文件齐全**：每次导出生成 result、log、problems 三个文件  
✅ **验证完善**：自动检查文件格式和数据完整性




