# 测试说明

## 测试文件说明

### test_sample1_export.py

针对 `sample-1.json` 的完整导出测试，验证三种格式（Word/PDF/HTML）的输出结果。

## 测试内容

### 1. Word 格式导出测试 (`test_word_export`)
- ✅ 验证 Word 文件成功生成
- ✅ 验证文件大小合理
- ✅ 验证文件扩展名为 `.docx`
- ✅ 验证生成 log 和 problems 文件
- ✅ 验证元数据完整性

### 2. PDF 格式导出测试 (`test_pdf_export`)
- ✅ 验证 PDF 文件成功生成
- ✅ 验证文件大小合理
- ✅ 验证文件扩展名为 `.pdf`
- ✅ 验证生成 log 和 problems 文件
- ✅ 验证元数据完整性

### 3. HTML 格式导出测试 (`test_html_export`)
- ✅ 验证 HTML 文件成功生成
- ✅ 验证 HTML 结构完整性（DOCTYPE、html、head、body 标签）
- ✅ 验证包含 JSON 数据中的关键信息（商店名称、产品信息）
- ✅ 验证包含表格结构
- ✅ 验证包含 CSS 样式
- ✅ 验证生成 log 和 problems 文件

### 4. 数据完整性测试 (`test_data_integrity`)
- ✅ 验证生成的文件包含源 JSON 文件中的所有关键数据
- ✅ 验证商店信息完整性
- ✅ 验证产品信息完整性

### 5. 文件命名规范测试 (`test_file_naming_convention`)
- ✅ 验证 result 文件命名：`result_{timestamp}.{ext}`
- ✅ 验证 log 文件命名：`log_{timestamp}.txt`
- ✅ 验证 problems 文件命名：`problems_{timestamp}.txt`
- ✅ 验证时间戳格式：`YYYYMMDD_HHMMSS`

### 6. 输出目录结构测试 (`test_output_directory_structure`)
- ✅ 验证 Word 文件保存在 `templateFile/output/word_version/`
- ✅ 验证 PDF 文件保存在 `templateFile/output/pdf_version/`
- ✅ 验证 HTML 文件保存在 `templateFile/output/html_version/`

### 7. 元数据完整性测试 (`test_metadata_completeness`)
- ✅ 验证元数据包含所有必需字段
- ✅ 验证元数据值的合理性

## 运行测试

### 方法1：使用 run_tests.py（推荐）

```bash
python run_tests.py
```

### 方法2：使用 unittest 模块

```bash
python -m unittest tests.test_sample1_export
```

### 方法3：使用 pytest（如果已安装）

```bash
pytest tests/test_sample1_export.py -v
```

### 方法4：运行单个测试方法

```bash
python -m unittest tests.test_sample1_export.TestSample1Export.test_word_export
```

## 测试数据

测试使用的数据文件：
- `tests/test_data/test1/sample-1.json`

该文件包含：
- 商店信息（名称、位置、联系方式）
- 产品列表（2个产品，包含详细信息）
- 嵌套的 JSON 结构（产品详情、变体、配送信息等）

## 预期输出

测试成功后会生成以下文件：

### Word 格式
- `templateFile/output/word_version/result_{timestamp}.docx`
- `logs/export_logs/log_{timestamp}.txt`
- `logs/error_logs/problems_{timestamp}.txt`

### PDF 格式
- `templateFile/output/pdf_version/result_{timestamp}.pdf`
- `logs/export_logs/log_{timestamp}.txt`
- `logs/error_logs/problems_{timestamp}.txt`

### HTML 格式
- `templateFile/output/html_version/result_{timestamp}.html`
- `logs/export_logs/log_{timestamp}.txt`
- `logs/error_logs/problems_{timestamp}.txt`

## 测试验证点

### 文件生成验证
- ✅ 文件存在性检查
- ✅ 文件大小合理性检查（> 0 且 < 10MB）
- ✅ 文件扩展名正确性检查

### 内容验证（HTML）
- ✅ HTML 结构完整性
- ✅ 包含源数据的关键信息
- ✅ 表格结构正确
- ✅ CSS 样式存在

### 文件命名验证
- ✅ 遵循时间戳命名规范
- ✅ 文件前缀正确（result/log/problems）

### 目录结构验证
- ✅ 文件保存在正确的输出目录
- ✅ 目录结构符合规范

### 元数据验证
- ✅ 包含所有必需字段
- ✅ 数值合理性检查

## 注意事项

1. **依赖安装**：运行测试前需要安装所有依赖
   ```bash
   pip install -r requirements.txt
   ```

2. **配置文件**：确保 `config/config.yaml` 配置正确

3. **输出目录**：测试会自动创建输出目录，无需手动创建

4. **测试隔离**：每次测试都会生成新的文件，使用时间戳确保唯一性

## 测试结果示例

```
============================================================
开始测试: sample-1.json
============================================================

测试 Word 格式导出...
  ✓ Word 文件生成成功: templateFile/output/word_version/result_20240115_143022.docx
  ✓ 文件大小: 15.23 KB
  ✓ 页数: 3
  ✓ 生成耗时: 0.45 秒
  ✓ 日志文件生成成功: logs/export_logs/log_20240115_143022.txt
  ✓ 错误日志文件生成成功: logs/error_logs/problems_20240115_143022.txt
  ✓ 使用的模板: default

测试 PDF 格式导出...
  ✓ PDF 文件生成成功: templateFile/output/pdf_version/result_20240115_143023.pdf
  ...

测试 HTML 格式导出...
  ✓ HTML 文件生成成功: templateFile/output/html_version/result_20240115_143024.html
  ✓ HTML 内容长度: 15234 字符
  ...

============================================================
测试总结
============================================================
运行测试: 7
成功: 7
失败: 0
错误: 0
```

## 故障排查

### 问题1：ModuleNotFoundError
**原因**：未安装依赖或路径问题
**解决**：
```bash
pip install -r requirements.txt
```

### 问题2：FileNotFoundError: 测试数据文件不存在
**原因**：测试数据文件路径不正确
**解决**：检查 `tests/test_data/test1/sample-1.json` 是否存在

### 问题3：导出失败
**原因**：配置问题或依赖缺失
**解决**：
1. 检查 `config/config.yaml` 配置
2. 确保所有依赖已安装
3. 查看错误日志文件了解详细错误信息








