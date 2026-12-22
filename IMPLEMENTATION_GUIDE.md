# 实现逻辑说明

## 一、整体架构

### 1.1 核心流程

```
输入数据 → 数据解析 → 模板加载 → 数据填充 → 文档生成 → 格式校验 → 输出保存
```

### 1.2 模块划分

- **数据层**：`data_processor.py` - 解析 JSON/CSV 数据
- **模板层**：`template_manager.py` - 管理模板版本
- **处理层**：`processors/` - 表格/图表/图片填充
- **导出层**：`exporters/` - Word/PDF/HTML 生成
- **校验层**：`validator.py` - 格式校验
- **工具层**：`utils/` - 文件操作、日志、并行处理

## 二、详细实现逻辑

### 2.1 数据输入与解析（`data_processor.py`）

**功能**：统一处理 JSON/CSV 格式的输入数据

**实现步骤**：
1. **接收输入**：支持 `dict` 或 `Path` 对象
   - 如果是 `dict`：直接使用
   - 如果是 `Path`：读取文件并自动识别格式（.json 或 .csv）

2. **数据解析**：
   - **JSON**：使用 `json.load()` 解析
   - **CSV**：使用 `pandas.read_csv()` 读取，转换为字典列表

3. **数据标准化**：
   - 转换为 `DataStructure` 对象
   - 统一数据结构：`title`, `content`, `tables`, `charts`, `images`

4. **数据验证**：
   - 检查必需字段
   - 验证数据格式（表格是否为列表，图表数据是否完整）

**关键代码逻辑**：
```python
def process(self, data_input):
    if isinstance(data_input, dict):
        return DataStructure(data_input)  # 直接使用
    else:
        file_path = Path(data_input)
        if file_path.suffix == '.json':
            return self._process_json(file_path)
        elif file_path.suffix == '.csv':
            return self._process_csv(file_path)
```

### 2.2 模板管理（`template_manager.py`）

**功能**：管理模板的上传、版本控制、加载

**实现步骤**：

1. **模板上传**：
   - 接收模板文件（Word/PDF/HTML）
   - 自动生成版本号（递增）
   - 按 "模板名_版本号_时间戳" 命名
   - 保存到 `templateFile/templates/{format}/`
   - 记录元数据到 `metadata/{模板名}_versions.json`

2. **版本管理**：
   - JSON 文件存储版本历史：
     ```json
     {
       "template_name": "report_template",
       "current_version": 2,
       "versions": [
         {
           "version": 1,
           "timestamp": "20240115_143022",
           "file_path": "word/report_template_v1_20240115_143022.docx",
           "change_log": "初始版本"
         }
       ]
     }
     ```

3. **模板加载**：
   - 根据模板名和版本号查找模板
   - 如果版本号为 `None`，使用最新版本
   - 返回模板文件路径

**关键代码逻辑**：
```python
def upload_template(self, template_file, template_name):
    # 1. 获取当前版本号
    metadata = self._get_metadata(template_name)
    new_version = metadata.current_version + 1
    
    # 2. 生成文件名
    timestamp = generate_timestamp()
    filename = f"{template_name}_v{new_version}_{timestamp}.docx"
    
    # 3. 保存文件
    shutil.copy2(template_file, template_dir / filename)
    
    # 4. 更新元数据
    metadata.versions.append(version_info)
    self._save_metadata(metadata)
```

### 2.3 数据填充处理器（`processors/`）

#### 2.3.1 表格处理器（`table_processor.py`）

**功能**：处理表格数据的填充

**实现逻辑**：

1. **占位符识别**：`{{table:data}}`
2. **数据匹配**：从 `DataStructure.tables` 中提取对应数据
3. **表格生成**：
   - **Word**：使用 `python-docx` 创建表格
     - 自动匹配列数
     - 支持合并单元格（通过 `merge_cells` 参数）
   - **HTML/PDF**：生成 HTML `<table>` 标签
4. **样式保持**：保留模板中的表格样式

**关键代码逻辑**：
```python
def process_for_word(self, doc, placeholder, table_data):
    # 1. 查找占位符段落
    for paragraph in doc.paragraphs:
        if f"{{{{table:{placeholder}}}}}" in paragraph.text:
            # 2. 创建表格
            table = doc.add_table(rows=num_rows, cols=num_cols)
            # 3. 填充数据
            for row_idx, row_data in enumerate(table_data):
                for col_idx, col_name in enumerate(columns):
                    table.rows[row_idx].cells[col_idx].text = str(row_data[col_name])
```

#### 2.3.2 图表处理器（`chart_processor.py`）

**功能**：生成折线图/柱状图并嵌入文档

**实现逻辑**：

1. **占位符识别**：`{{chart:data:line}}` 或 `{{chart:data:bar}}`
2. **数据提取**：从 `DataStructure.charts` 中提取图表数据
3. **图表生成**：
   - 使用 `matplotlib` 生成图表
   - 保存为临时 PNG 文件
   - 或转换为 Base64 编码
4. **图片插入**：
   - **Word**：插入图片对象
   - **HTML/PDF**：嵌入 `<img>` 标签（Base64）

**关键代码逻辑**：
```python
def generate_chart(self, chart_data, chart_type='line'):
    # 1. 解析数据
    x_values = [item['x'] for item in chart_data['data']]
    y_values = [item['y'] for item in chart_data['data']]
    
    # 2. 创建图表
    plt.figure(figsize=(10, 6))
    if chart_type == 'line':
        plt.plot(x_values, y_values, marker='o')
    elif chart_type == 'bar':
        plt.bar(x_values, y_values)
    
    # 3. 保存图片
    plt.savefig(output_path, dpi=150)
    plt.close()  # 释放内存
```

#### 2.3.3 图片处理器（`image_processor.py`）

**功能**：处理图片的插入

**实现逻辑**：

1. **占位符识别**：`{{image:logo}}`
2. **图片来源处理**：
   - **Base64**：解码为图片对象
   - **本地路径**：读取图片文件
3. **图片插入**：
   - **Word**：插入图片，保持尺寸
   - **HTML/PDF**：嵌入 `<img>` 标签

**关键代码逻辑**：
```python
def load_image(self, image_source):
    if isinstance(image_source, str) and image_source.startswith('data:image'):
        # Base64 字符串
        base64_str = image_source.split(',')[1]
        return base64.b64decode(base64_str)
    else:
        # 文件路径
        return Path(image_source).read_bytes()
```

### 2.4 导出器模块（`exporters/`）

#### 2.4.1 基类设计（`base_exporter.py`）

**功能**：定义统一的导出接口

**设计模式**：策略模式 + 模板方法模式

**关键方法**：
- `export()` - 导出文档（抽象方法）
- `fill_template()` - 填充模板（抽象方法）
- `parse_placeholder()` - 解析占位符（通用方法）
- `replace_text_placeholder()` - 替换文本占位符（通用方法）

#### 2.4.2 Word 导出器（`word_exporter.py`）

**实现逻辑**：

1. **加载模板**：使用 `python-docx` 打开 `.docx` 文件
2. **占位符替换**：
   - 遍历所有段落
   - 替换文本占位符：`{{title}}` → 实际标题
   - 处理表格占位符：调用 `table_processor`
   - 处理图表占位符：调用 `chart_processor`
   - 处理图片占位符：调用 `image_processor`
3. **保存文档**：保存为新的 `.docx` 文件

**关键代码逻辑**：
```python
def fill_template(self, template_path, data):
    doc = Document(str(template_path))
    
    # 处理段落
    for paragraph in doc.paragraphs:
        # 替换文本
        paragraph.text = self.replace_text_placeholder(paragraph.text, data)
        
        # 处理表格
        if "{{table:data}}" in paragraph.text:
            self.table_processor.process_for_word(doc, "data", data.tables["data"])
    
    return doc
```

#### 2.4.3 PDF 导出器（`pdf_exporter.py`）

**实现逻辑**：

1. **模板处理**：PDF 模板实际是 HTML 模板（weasyprint 需要 HTML）
2. **数据填充**：使用 `HTMLExporter` 填充数据
3. **PDF 生成**：使用 `weasyprint` 将 HTML 转换为 PDF
4. **保存文件**

**关键代码逻辑**：
```python
def export(self, template_path, data, output_path):
    # 1. 填充 HTML 模板
    html_content = self.fill_template(template_path, data)
    
    # 2. 转换为 PDF
    HTML(string=html_content).write_pdf(str(output_path))
    
    return output_path
```

#### 2.4.4 HTML 导出器（`html_exporter.py`）

**实现逻辑**：

1. **读取模板**：读取 HTML 模板文件
2. **数据填充**：
   - 替换文本占位符
   - 处理表格、图表、图片占位符
3. **模板渲染**：使用 `jinja2` 进行最终渲染
4. **保存文件**

### 2.5 格式校验（`validator.py`）

**功能**：检查文档完整性、链接有效性、样式一致性

**实现逻辑**：

1. **数据填充校验**：
   - 检查表格行数是否匹配
   - 检查必需字段是否填充
   - 检查数据类型是否正确

2. **链接有效性校验**：
   - 提取文档中的所有链接
   - 检查外部链接（可选）
   - 检查锚点链接目标是否存在

3. **样式一致性校验**：
   - 检查字体是否统一
   - 检查页眉页脚是否一致
   - 检查内联样式数量（过多可能表示样式不统一）

**关键代码逻辑**：
```python
def validate(self, document_path, data, file_format):
    problems = []
    
    # 1. 检查文件是否存在
    if not document_path.exists():
        problems.append({'type': 'error', 'message': '文件不存在'})
    
    # 2. 检查数据填充
    problems.extend(self.validate_data_filling(data, document_path, file_format))
    
    # 3. 检查链接
    if self.check_links:
        problems.extend(self.validate_links(document_path, file_format))
    
    return problems
```

### 2.6 主导出接口（`exporter.py`）

**功能**：统一入口，协调各个模块

**实现流程**：

```
1. 初始化组件
   ↓
2. 处理输入数据（DataProcessor）
   ↓
3. 加载模板（TemplateManager）
   ↓
4. 选择导出器（根据 output_format）
   ↓
5. 生成文档（Exporter）
   ↓
6. 格式校验（Validator）
   ↓
7. 生成日志（ExportLogger）
   ↓
8. 返回结果（ExportResult）
```

**关键代码逻辑**：
```python
def export_document(self, data, template_name, output_format):
    # 1. 处理数据
    data_structure = self.data_processor.process(data)
    
    # 2. 加载模板
    template_path = self.template_manager.load_template(template_name)
    
    # 3. 选择导出器
    exporter = self.exporters[output_format]
    
    # 4. 生成文档
    result_file = exporter.export(template_path, data_structure, output_path)
    
    # 5. 格式校验
    problems = self.validator.validate(result_file, data_structure, output_format)
    
    # 6. 生成日志
    log_file = self.logger.create_export_log(...)
    problems_file = self.logger.create_error_log(problems)
    
    # 7. 返回结果
    return ExportResult(...)
```

## 三、占位符系统

### 3.1 占位符格式

- **文本**：`{{title}}`、`{{content}}`
- **表格**：`{{table:data}}`
- **图表**：`{{chart:data:line}}`、`{{chart:data:bar}}`
- **图片**：`{{image:logo}}`

### 3.2 解析逻辑

```python
def parse_placeholder(self, text):
    pattern = r'\{\{(\w+)(?::([\w:]+))?\}\}'
    matches = re.findall(pattern, text)
    # 返回：('table', 'data', '') 或 ('chart', 'data', 'line')
```

## 四、文件命名规范

### 4.1 输入文件
- 格式：`{timestamp}_{original_filename}.{ext}`
- 示例：`20240115_143022_report_data.csv`

### 4.2 输出文件
- **导出文件**：`result_{timestamp}.{ext}`
- **导出报告**：`log_{timestamp}.txt`
- **错误日志**：`problems_{timestamp}.txt`

### 4.3 模板文件
- 格式：`{template_name}_v{version}_{timestamp}.{ext}`
- 示例：`report_template_v1_20240115_143022.docx`

## 五、错误处理策略

1. **数据解析错误**：记录到 problems 文件，返回失败状态
2. **模板加载错误**：抛出异常，提示模板不存在
3. **数据填充错误**：记录缺失字段，继续处理（或根据配置决定是否失败）
4. **格式校验错误**：记录到 problems 文件，但不阻止文档生成
5. **文件保存错误**：抛出异常，确保数据不丢失

## 六、性能优化

1. **模板缓存**：已加载的模板缓存到内存（可选）
2. **并行处理**：批量导出使用多进程（`parallel.py`）
3. **大文件处理**：分块读取和写入
4. **资源释放**：及时关闭文件句柄，释放内存（matplotlib 图表生成后立即关闭）

## 七、扩展性设计

1. **新增格式**：继承 `BaseExporter`，实现新的导出器
2. **新增处理器**：在 `processors/` 目录添加新的处理器
3. **自定义校验**：扩展 `validator` 模块
4. **插件机制**：预留接口，支持自定义处理逻辑

## 八、使用示例

```python
from src.core.exporter import DocumentExporter

# 初始化
exporter = DocumentExporter()

# 导出文档
result = exporter.export_document(
    data=Path("data.json"),
    template_name="report_template",
    output_format="word"
)

# 检查结果
if result.status == 'success':
    print(f"导出成功: {result.result_file}")
    print(f"文件大小: {result.metadata['file_size_formatted']}")
    print(f"页数: {result.metadata['page_count']}")
else:
    print(f"导出失败，查看错误日志: {result.problems_file}")
```

