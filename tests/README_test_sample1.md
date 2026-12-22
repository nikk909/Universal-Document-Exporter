# 测试指南：使用 sample-1.json 生成文档

本指南介绍如何使用 `sample-1.json` 文件和生成的模板来生成 HTML、PDF、Word 三种格式的文档。

## 快速测试

运行测试脚本，自动完成所有格式的文档生成：

```bash
python tests/test_sample1_with_templates.py
```

## 测试结果

脚本会生成以下文件：

1. **HTML 文档**: `templateFile/output/html_version/result_YYYYMMDD_HHMMSS.html`
   - 可以直接在浏览器中打开查看
   - 文件大小约 5-12 KB

2. **PDF 文档**: `templateFile/output/pdf_version/result_YYYYMMDD_HHMMSS.pdf`
   - A4 尺寸，包含页眉页脚
   - 文件大小约 25-170 KB
   - 页数约 4-5 页

3. **Word 文档**: `templateFile/output/word_version/result_YYYYMMDD_HHMMSS.docx`
   - 包含标题层级、表格、列表
   - 文件大小约 37 KB
   - 页数约 6 页

## 手动测试（Python 代码）

如果需要自定义测试，可以使用以下代码：

```python
from pathlib import Path
from src.core.exporter import DocumentExporter

# 初始化导出器
exporter = DocumentExporter()

# 数据文件路径
json_file = Path("tests/test_data/test1/sample-1.json")

# 生成 HTML 文档
result_html = exporter.export_document(
    data=json_file,
    template_name="store_template",  # 模板名称
    output_format="html"
)
print(f"HTML 文档: {result_html.result_file}")

# 生成 PDF 文档
result_pdf = exporter.export_document(
    data=json_file,
    template_name="store_template",
    output_format="pdf"
)
print(f"PDF 文档: {result_pdf.result_file}")

# 生成 Word 文档
result_word = exporter.export_document(
    data=json_file,
    template_name="store_template",
    output_format="word"
)
print(f"Word 文档: {result_word.result_file}")
```

## 模板文件位置

生成的模板文件位于：

- **HTML 模板**: `templateFile/templates/html/store_template.html`
- **PDF 模板**: `templateFile/templates/pdf/store_template.html`
- **Word 模板**: `templateFile/templates/word/store_template.docx`

## 包含的字段

所有模板都包含 `sample-1.json` 中的全部字段：

- `store.name` - 商店名称
- `store.location` - 商店地址
- `store.contact.phone` - 联系电话
- `store.contact.email` - 邮箱地址
- `store.products[]` - 产品数组（循环展示）
  - `product.id` - 产品ID
  - `product.name` - 产品名称
  - `product.category` - 产品分类
  - `product.price` - 产品价格
  - `product.currency` - 货币单位
  - `product.inStock` - 库存状态
  - `product.ratings.average` - 平均评分
  - `product.ratings.totalReviews` - 评价总数
  - `product.details.color/material` - 颜色/材质
  - `product.details.dimensions.*` - 尺寸信息
  - `product.details.weight` - 重量
  - `product.details.features[]` - 特色功能列表
  - `product.variants[]` - 产品变体数组
  - `product.shipping.standard.*` - 标准配送信息
  - `product.shipping.express.*` - 快递配送信息

## 查看生成的文档

1. **HTML**: 直接双击文件在浏览器中打开，或使用文件路径：`file:///完整路径/result_XXXXXX.html`
2. **PDF**: 使用任何 PDF 阅读器打开
3. **Word**: 使用 Microsoft Word 或其他兼容软件打开

## 注意事项

- 如果模板加载失败，系统会自动使用默认模板生成器
- 生成的文件会自动加上时间戳，不会覆盖之前的文件
- 所有日志和错误信息会保存在 `logs/` 目录下

