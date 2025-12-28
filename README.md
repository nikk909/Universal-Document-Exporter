# 通用内容导出工具集

[English](README_EN.md) | 中文

## 项目简介

开发多格式内容导出组件，支持将结构化数据（JSON/CSV）转化为可交付的文档格式（Word/PDF/HTML），并保持样式一致性，解决结果交付的标准化问题。可迁移至科研文献处理、简历解析等场景。

## 快速开始

### 安装

```bash
# 1. 克隆项目
git clone <repository-url>
cd final_work1

# 2. 创建虚拟环境（推荐）
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. 安装依赖
pip install -r requirements.txt
```

### 基本使用

```bash
# 使用默认模板生成所有格式
python main.py -i tests/test_data/test1/sample-1.json

# 使用指定模板生成 Word 文档
python main.py -i data.json -t my_template -f word

# 生成多种格式
python main.py -i data.json -t my_template -f word pdf html
```

更多使用示例请参考：[详细使用文档](main_使用文档.md)

## 文档导航

- 📖 [详细使用指南](main_使用文档.md) - 完整的使用示例和功能介绍
- 📝 [模板注册说明](模板注册说明.md) - 模板管理系统使用说明
- 🏗️ [项目结构说明](descriptionFile/struction_description.md) - 完整的项目目录结构
- 🔧 [PDF 环境配置](WeasyPrint%20_config/PDF环境配置说明.md) - WeasyPrint/PDF 生成环境配置
- 💻 [实现逻辑说明](descriptionFile/guide1.md) - 技术实现细节
- 🧪 [测试说明](tests/README.md) - 测试相关文档

## 功能特性

### 核心功能

1. **多格式支持**
   - 输入格式：JSON、CSV
   - 输出格式：Word (.docx)、PDF (.pdf)、HTML (.html)

2. **自定义模板**
   - 支持 Word/PDF/HTML 模板
   - 占位符系统：`{{title}}`、`{{table:data}}`、`{{chart:data:line}}`、`{{image:logo}}`
   - 模板版本管理（按 "模板名_版本号_时间戳" 命名）

3. **动态数据填充**
   - 表格：自动匹配列数，支持合并单元格
   - 图表：基于数据生成折线图/柱状图
   - 图片：支持 Base64 和本地路径

4. **批量导出**
   - 支持并行处理，避免内存溢出
   - 大文件分块处理

5. **格式校验**
   - 数据填充完整性检查
   - 链接有效性验证
   - 样式一致性检查

## 配置

编辑 `config/config.yaml` 配置文件，设置路径和参数：

```yaml
# 路径配置
paths:
  input_dir: "templateFile/input"
  output_dir: "templateFile/output"
  template_dir: "templateFile/templates"

# 导出配置
export:
  default_format: "word"
  max_parallel_tasks: 4
  chunk_size: 1024

# 模板配置
template:
  default_version: "latest"
  auto_increment_version: true
```

## 命令行使用

### 基本用法

```bash
# 使用默认模板生成所有格式（Word、PDF、HTML）
python main.py -i tests/test_data/test1/sample-1.json

# 指定输出格式
python main.py -i data.json -f word
python main.py -i data.json -f word pdf html

# 使用已注册的模板
python main.py -i data.json -t my_template -f word

# 上传模板
python main.py --upload-template template.docx -t my_template --format-type word --change-log "初始版本"
```

### Python API 使用

```python
from pathlib import Path
from src.core.exporter import DocumentExporter

# 初始化导出器
exporter = DocumentExporter()

# 从文件导出
result = exporter.export_document(
    data=Path("data.json"),
    template_name="my_template",  # 或 None 使用默认模板
    output_format="word"
)

print(f"导出状态: {result.status}")
print(f"导出文件: {result.result_file}")
```

详细使用示例请参考：[详细使用文档](main_使用文档.md)

## 项目结构

```
final_work1/
├── config/                      # 配置文件
│   └── config.yaml             # 主配置文件
├── src/                         # 源代码
│   ├── core/                   # 核心功能模块
│   │   ├── exporter.py         # 主导出接口
│   │   ├── data_processor.py   # 数据处理器
│   │   ├── template_manager.py # 模板管理器
│   │   └── validator.py        # 格式校验器
│   ├── exporters/              # 导出器（Word/PDF/HTML）
│   ├── processors/             # 数据处理器（表格/图表/图片）
│   ├── utils/                  # 工具函数
│   └── models/                 # 数据模型
├── templateFile/                # 数据存储
│   ├── input/                  # 输入数据（JSON/CSV）
│   ├── output/                 # 输出结果
│   │   ├── result/            # 生成的文档
│   │   ├── log/               # 导出日志
│   │   └── problems/          # 错误日志
│   └── templates/             # 模板文件
│       ├── word/              # Word 模板
│       ├── html/              # HTML 模板
│       ├── pdf/               # PDF 模板（HTML）
│       └── metadata/          # 模板元数据
├── tests/                      # 测试代码和数据
├── descriptionFile/            # 项目说明文档
├── WeasyPrint _config/         # PDF 环境配置文档
├── main.py                     # 命令行入口
├── requirements.txt            # Python 依赖
└── README.md                   # 项目说明
```

详细结构说明请参考：[项目结构说明](descriptionFile/struction_description.md)

## 占位符说明

### 文本占位符
- `{{title}}` - 标题
- `{{content}}` - 内容

### 表格占位符
- `{{table:data}}` - 表格数据

### 图表占位符
- `{{chart:data:line}}` - 折线图
- `{{chart:data:bar}}` - 柱状图

### 图片占位符
- `{{image:logo}}` - 图片

## 输出文件

每次导出会生成三个文件（保存在 `output/{format}_version/` 目录）：

1. **result_{timestamp}.{ext}** - 导出的文档文件
2. **log_{timestamp}.txt** - 导出报告（文件大小、页数、生成耗时）
3. **problems_{timestamp}.txt** - 错误日志（格式错误、数据缺失提示）

## 技术栈

- **Python 3.8+**
- **python-docx** - Word 文档生成
- **weasyprint** - HTML 转 PDF
- **jinja2** - 模板渲染
- **pandas** - CSV 数据处理
- **matplotlib** - 图表生成

## 核心特性

### 1. 多格式支持
- **输入格式**：JSON、CSV
- **输出格式**：Word (.docx)、PDF (.pdf)、HTML (.html)
- 支持批量生成多种格式

### 2. 模板系统
- 支持自定义 Word/PDF/HTML 模板
- 模板版本管理（自动版本控制）
- 占位符系统：`{{title}}`、`{{table:data}}`、`{{chart:data:line}}`、`{{image:logo}}`
- 支持默认模板（无模板模式）

### 3. 动态数据填充
- **表格**：自动匹配列数，支持合并单元格
- **图表**：基于数据自动生成折线图/柱状图（matplotlib）
- **图片**：支持 Base64 编码和本地文件路径

### 4. 高级功能
- 批量导出（并行处理，避免内存溢出）
- 文档加密（PDF/Word 密码保护）
- 格式校验（数据完整性、链接有效性、样式一致性）
- 大文件分块处理

## 技术栈

- **Python 3.8+**
- **python-docx** - Word 文档生成
- **weasyprint** - HTML 转 PDF
- **jinja2** - 模板渲染引擎
- **pandas** - CSV 数据处理
- **matplotlib** - 图表生成
- **pillow** - 图片处理
- **PyPDF2** - PDF 文件处理

## 输出文件

每次导出会生成三个文件：

1. **result_{timestamp}.{ext}** - 导出的文档文件
2. **log_{timestamp}.txt** - 导出报告（文件大小、页数、生成耗时）
3. **problems_{timestamp}.txt** - 错误日志（格式错误、数据缺失提示）

文件保存在 `templateFile/output/result/`、`templateFile/output/log/`、`templateFile/output/problems/` 目录。

## 注意事项

### PDF 生成（Windows）

WeasyPrint 在 Windows 上需要 GTK+ 运行时库。如果遇到 PDF 生成问题，请参考：

- [PDF 环境配置说明](WeasyPrint%20_config/PDF环境配置说明.md)
- [快速设置指南](WeasyPrint%20_config/QUICK_SETUP.md)
- [Windows 专用配置](WeasyPrint%20_config/WEASYPRINT_WINDOWS_SETUP.md)

### 虚拟环境

建议使用虚拟环境隔离依赖：

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## 开发说明

### 接口设计

- **输入**：`dict` 或 `Path` 对象
- **输出**：`ExportResult` 对象（包含标准化文件路径）
- **配置**：通过 YAML 文件管理

### 代码规范

- 模块化设计，易于扩展
- 统一的错误处理和日志记录
- 完整的类型提示

更多技术细节请参考：[实现逻辑说明](descriptionFile/guide1.md)

## 许可证

MIT License

## 作者

AI Training Final Work
