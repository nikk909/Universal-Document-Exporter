# 库名建议

基于项目功能（将结构化数据 JSON/CSV 转换为 Word/PDF/HTML 文档），以下是推荐的库名：

## 🎯 推荐选项（Top 5）

### 1. **docxporter** ⭐⭐⭐⭐⭐
- **英文名**：`docxporter`
- **说明**：Document + Exporter 的组合，简洁明了
- **优点**：
  - 简洁易记
  - 清楚表达功能（文档导出）
  - 符合 Python 包命名规范
- **PyPI 名**：`docxporter`

### 2. **docgen** ⭐⭐⭐⭐⭐
- **英文名**：`docgen`
- **说明**：Document Generator 的缩写
- **优点**：
  - 非常简短
  - 通用性强
  - 易于记忆和输入
- **PyPI 名**：`docgen`（可能已被占用，需要检查）

### 3. **data2doc** ⭐⭐⭐⭐
- **英文名**：`data2doc`
- **说明**：Data to Document，直接表达功能
- **优点**：
  - 功能描述清晰
  - 符合"数据转文档"的定位
- **PyPI 名**：`data2doc`

### 4. **smart-export** ⭐⭐⭐⭐
- **英文名**：`smart-export`
- **说明**：智能导出工具
- **优点**：
  - 强调智能化
  - 体现模板系统的灵活性
- **PyPI 名**：`smart-export`（注意：PyPI 中通常用下划线）

### 5. **template-exporter** ⭐⭐⭐⭐
- **英文名**：`template-exporter`
- **说明**：模板导出器
- **优点**：
  - 突出模板功能
  - 功能描述准确
- **PyPI 名**：`template-exporter`

## 📝 其他选项

### 功能性命名
- `docx-builder` - 文档构建器
- `report-generator` - 报告生成器
- `data-exporter` - 数据导出器
- `format-converter` - 格式转换器

### 简洁命名
- `exportdoc` - 导出文档
- `gendoc` - 生成文档
- `docflow` - 文档流
- `dockit` - 文档工具包

### 描述性命名
- `structured-doc-exporter` - 结构化文档导出器
- `multi-format-exporter` - 多格式导出器
- `template-based-exporter` - 基于模板的导出器

## 🔍 命名检查建议

在最终确定名称前，建议检查：

1. **PyPI 可用性**：
   ```bash
   # 检查 PyPI 上是否已有同名包
   pip search <package-name>  # 或访问 https://pypi.org/project/<package-name>/
   ```

2. **GitHub 可用性**：
   - 检查 GitHub 上是否有同名仓库

3. **域名可用性**（如果未来需要）：
   - 检查相关域名是否可用

## 💡 最终推荐

基于项目的核心功能，我最推荐：

### 🥇 **docxporter**
- ✅ 简洁（9个字母）
- ✅ 功能清晰（文档导出）
- ✅ 易于记忆和拼写
- ✅ 符合 Python 包命名规范

### 🥈 **data2doc**（备选）
- ✅ 功能描述非常直观
- ✅ 短小精悍
- ✅ 符合"数据到文档"的定位

## 📦 如果选择 `docxporter`，使用示例：

```bash
# 安装
pip install docxporter

# 使用
from docxporter import DocumentExporter

exporter = DocumentExporter()
result = exporter.export_document(...)
```

---

**建议**：先检查 `docxporter` 在 PyPI 和 GitHub 上的可用性，如果可用，这是最佳选择！

