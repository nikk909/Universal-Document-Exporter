# 自定义模板功能使用指南

## 功能概述

自定义模板功能允许用户上传 Word/PDF/HTML 模板，通过占位符定义内容位置和样式，并支持模板版本管理。

## 功能特性

### 1. 支持的模板格式

- **Word 模板**：`.docx` 格式
  - 用于生成 Word 文档
  - 支持文本、表格、图表、图片占位符

- **HTML 模板**：`.html` 格式
  - 用于生成 PDF 和 HTML 文档
  - PDF 通过 HTML 模板转换生成
  - 支持所有占位符类型

### 2. 占位符系统

#### 文本占位符
```
{{title}}        - 文档标题
{{content}}      - 文档内容
```

#### 表格占位符
```
{{table:table_name}}    - 表格占位符
```
示例：`{{table:products}}` 会在该位置插入名为 `products` 的表格数据

#### 图表占位符
```
{{chart:chart_name:chart_type}}    - 图表占位符
```
支持的类型：
- `line` - 折线图
- `bar` - 柱状图

示例：
- `{{chart:sales:line}}` - 折线图
- `{{chart:sales:bar}}` - 柱状图

#### 图片占位符
```
{{image:image_name}}    - 图片占位符
```
示例：`{{image:logo}}` 会在该位置插入名为 `logo` 的图片

### 3. 版本管理

模板支持版本管理功能：

- **自动版本递增**：每次上传新模板时自动递增版本号
- **版本命名规则**：`模板名_v版本号_时间戳.扩展名`
- **版本元数据**：记录每个版本的创建时间、变更日志、文件路径
- **版本查询**：可以查询模板的所有历史版本
- **指定版本使用**：可以使用指定版本号生成文档

## 使用方法

### 1. 上传模板

```python
from pathlib import Path
from src.core.exporter import DocumentExporter

# 初始化导出器
exporter = DocumentExporter()

# 上传 Word 模板
result = exporter.upload_template(
    template_file=Path("my_template.docx"),
    template_name="report_template",
    change_log="初始版本 - 包含标题、内容、表格占位符"
)

print(f"模板名称: {result['template_name']}")
print(f"版本号: {result['version']}")
print(f"时间戳: {result['timestamp']}")
print(f"文件路径: {result['file_path']}")
```

### 2. 使用模板生成文档

```python
# 准备数据
data = {
    "title": "2024年度报告",
    "content": "这是报告内容...",
    "tables": {
        "products": [
            {"产品名称": "产品A", "价格": "100", "库存": "50"},
            {"产品名称": "产品B", "价格": "200", "库存": "30"}
        ]
    },
    "charts": {
        "sales": {
            "type": "line",
            "data": [
                {"x": "1月", "y": 100},
                {"x": "2月", "y": 150},
                {"x": "3月", "y": 200}
            ]
        }
    },
    "images": {
        "logo": "path/to/logo.png"  # 或 Base64 字符串
    }
}

# 使用模板生成 Word 文档
result = exporter.export_document(
    data=data,
    template_name="report_template",  # 使用已上传的模板
    output_format="word"
)

if result.status == "success":
    print(f"生成成功: {result.result_file}")
else:
    print(f"生成失败: {result.problems_file}")
```

### 3. 查询模板版本

```python
# 获取模板的所有版本
versions = exporter.template_manager.get_template_versions("report_template")

for v in versions:
    print(f"版本 {v.version}:")
    print(f"  创建时间: {v.created_at}")
    print(f"  变更日志: {v.change_log}")
    print(f"  文件路径: {v.file_path}")
```

### 4. 使用指定版本

```python
# 使用特定版本号生成文档
result = exporter.export_document(
    data=data,
    template_name="report_template",
    output_format="word",
    template_version=2  # 指定使用版本 2
)
```

### 5. 上传新版本

```python
# 上传新版本的模板（自动递增版本号）
result = exporter.upload_template(
    template_file=Path("updated_template.docx"),
    template_name="report_template",
    change_log="版本更新 - 优化样式和布局"
)

print(f"新版本号: {result['version']}")
```

## 完整示例

参考 `test_template_feature.py` 文件，包含以下测试：

1. **模板上传测试**：演示如何上传 Word 和 HTML 模板
2. **版本管理测试**：演示如何查询模板版本信息
3. **模板使用测试**：演示如何使用模板生成文档
4. **版本升级测试**：演示如何上传新版本和使用新版本

## 文件结构

```
templateFile/
├── templates/
│   ├── word/              # Word 模板目录
│   │   └── report_template_v1_20251122_073251.docx
│   ├── pdf/               # PDF/HTML 模板目录
│   │   └── report_template_v2_20251122_073251.html
│   └── metadata/          # 版本元数据目录
│       └── report_template_versions.json
└── output/                # 输出文件目录
    ├── word_version/
    ├── pdf_version/
    └── html_version/
```

## 版本元数据格式

版本元数据存储在 `templateFile/templates/metadata/{模板名}_versions.json`：

```json
{
  "template_name": "report_template",
  "current_version": 2,
  "versions": [
    {
      "version": 1,
      "timestamp": "20251122_073251",
      "file_path": "word/report_template_v1_20251122_073251.docx",
      "change_log": "初始版本 - 包含标题、内容、表格占位符",
      "created_at": "2025-11-22 07:32:51"
    },
    {
      "version": 2,
      "timestamp": "20251122_073251",
      "file_path": "pdf/report_template_v2_20251122_073251.html",
      "change_log": "HTML 版本 - 用于 PDF 生成",
      "created_at": "2025-11-22 07:32:51"
    }
  ]
}
```

## 注意事项

1. **模板格式**：
   - Word 模板必须使用 `.docx` 格式
   - PDF 模板使用 `.html` 格式（PDF 通过 HTML 转换生成）
   - HTML 模板也使用 `.html` 格式

2. **占位符格式**：
   - 必须使用双花括号：`{{placeholder}}`
   - 占位符名称区分大小写
   - 表格、图表、图片占位符使用冒号分隔：`{{type:name}}`

3. **数据格式**：
   - 表格数据必须是字典列表格式
   - 图表数据需要包含 `type` 和 `data` 字段
   - 图片可以是文件路径或 Base64 字符串

4. **版本管理**：
   - 版本号自动递增，不能手动指定
   - 每个版本都会保留历史记录
   - 可以随时查询和使用历史版本

## 测试脚本

运行完整的功能测试：

```bash
python test_template_feature.py
```

测试脚本会自动：
1. 创建示例模板文件
2. 上传模板
3. 查询版本信息
4. 使用模板生成文档
5. 测试版本升级功能

## 故障排除

### 模板加载失败

如果模板加载失败，系统会自动回退到默认模板生成器。检查：
- 模板文件是否存在
- 模板名称是否正确
- 版本号是否存在

### 占位符未替换

检查：
- 占位符格式是否正确（双花括号）
- 数据中是否包含对应的字段
- 字段名称是否匹配

### 版本查询为空

如果查询不到版本，说明模板还未上传。需要先使用 `upload_template` 上传模板。

