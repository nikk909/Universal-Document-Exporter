# 项目目录结构说明

## 概述

本项目是一个通用内容导出工具集，支持将结构化数据（JSON/CSV）转化为可交付的文档格式（Word/PDF/HTML）。

---

## 完整目录结构

final_work1/
│
├── config/                                # 配置文件目录
│   └── config.yaml                        # 主配置文件（路径、导出参数、验证选项）
│
├── src/                                   # 源代码目录（核心业务逻辑）
│   ├── __init__.py
│   │
│   ├── core/                              # 核心功能模块
│   │   ├── __init__.py
│   │   ├── exporter.py                    # 主导出接口（统一入口，协调各模块）
│   │   ├── data_processor.py              # 数据处理器（JSON/CSV解析，智能提取）
│   │   ├── template_manager.py            # 模板管理器（上传、版本控制、加载）
│   │   ├── validator.py                   # 格式校验器（完整性、链接、样式检查）
│   │   └── default_template_generator.py  # 默认模板生成器（无模板模式）
│   │
│   ├── exporters/                         # 各格式导出器（策略模式）
│   │   ├── __init__.py
│   │   ├── base_exporter.py               # 导出器抽象基类
│   │   ├── word_exporter.py               # Word导出器（python-docx + Jinja2）
│   │   ├── html_exporter.py               # HTML导出器（jinja2模板引擎）
│   │   └── pdf_exporter.py                # PDF导出器（weasyprint，HTML转PDF）
│   │
│   ├── processors/                        # 数据填充处理器
│   │   ├── __init__.py
│   │   ├── table_processor.py             # 表格处理（自动匹配列数、合并单元格）
│   │   ├── chart_processor.py             # 图表生成（matplotlib，折线图/柱状图）
│   │   └── image_processor.py             # 图片处理（Base64/本地路径，格式转换）
│   │
│   ├── utils/                             # 工具函数模块
│   │   ├── __init__.py
│   │   ├── file_utils.py                  # 文件操作（时间戳命名、路径管理、页数统计）
│   │   ├── logger.py                      # 日志记录器（导出报告、错误日志）
│   │   ├── encryption.py                  # 文档加密（PDF/Word密码保护）
│   │   ├── parallel.py                    # 并行处理（批量导出、内存管理）
│   │   ├── jinja2_filters.py              # Jinja2自定义过滤器和全局函数
│   │   ├── template_helpers.py            # 模板辅助函数
│   │   ├── monthly_report_renderer.py     # 月度报告渲染器
│   │   └── monthly_report_word_template.py # 月度报告Word模板
│   │
│   └── models/                            # 数据模型（类型提示和数据结构）
│       ├── __init__.py
│       └── data_models.py                 # 数据模型定义（ExportResult、DataStructure等）
│
├── templateFile/                          # 数据存储目录
│   │
│   ├── input/                             # 输入数据存储
│   │   ├── csv_version/                   # CSV格式输入文件
│   │   └── json_version/                  # JSON格式输入文件
│   │   # 注意：文件命名遵循"时间戳_原文件名"格式
│   │
│   ├── output/                            # 输出结果存储
│   │   ├── result/                        # 导出的文档文件
│   │   │   └── result_{timestamp}.{ext}   # 命名格式：result_时间戳.扩展名
│   │   │
│   │   ├── log/                           # 导出报告
│   │   │   └── log_{timestamp}.txt        # 包含文件大小、页数、生成耗时
│   │   │
│   │   └── problems/                      # 错误日志
│   │       └── problems_{timestamp}.txt   # 格式错误、数据缺失提示
│   │
│   └── templates/                         # 模板文件存储
│       ├── word/                          # Word模板（.docx）
│       │   └── [模板名_v版本号_时间戳].docx
│       │
│       ├── html/                          # HTML模板（.html）
│       │   └── [模板名_v版本号_时间戳].html
│       │
│       ├── pdf/                           # PDF模板（实际是HTML文件）
│       │   └── [模板名_v版本号_时间戳].html
│       │
│       └── metadata/                      # 模板元数据（版本管理）
│           └── [模板名]_versions.json     # 记录版本号、时间戳、变更日志
│
├── WeasyPrint_config/                     # PDF环境配置目录
│   ├── configure_weasyprint.py            # WeasyPrint自动配置脚本
│   ├── PDF环境配置说明.md                  # 详细配置指南
│   ├── QUICK_SETUP.md                     # 快速设置指南
│   └── WEASYPRINT_WINDOWS_SETUP.md        # Windows平台专用配置
│
├── descriptionFile/                       # 项目说明文档目录
│   ├── guide1.md                          # 用户指南
│   ├── NO_TEMPLATE_FEATURE.md             # 无模板功能说明
│   └── struction_description.md           # 项目结构说明（本文件）
│
├── image/                                 # 图片资源目录
│   ├── main_使用文档/                      # 使用文档配图
│   └── zfvelthfn23.jpg                    # 示例图片
│
├── temp_charts/                           # 临时图表目录
│   # 存储生成的图表临时文件，用于嵌入文档
│
├── tests/                                 # 测试代码目录
│   ├── test_exporters.py                  # 导出器单元测试
│   ├── test_processors.py                 # 处理器单元测试
│   ├── test_template_feature.py           # 模板功能测试
│   ├── test_no_template.py                # 无模板模式测试
│   ├── test_pdf.py                        # PDF导出专项测试
│   ├── run_sample.py                      # 示例运行脚本
│   ├── check_templates.py                 # 模板检查工具
│   ├── generate_store_templates.py        # 生成示例模板
│   ├── test_data/                         # 测试数据
│   └── templateFile/                      # 测试用模板
│
├── venv/                                  # Python虚拟环境（建议客户自行创建）
│   # 包含所有已安装的依赖包
│
├── __pycache__/                           # Python缓存文件（自动生成）
│
├── main.py                                # 主入口文件（命令行接口）
├── requirements.txt                       # Python依赖清单
├── README.md                              # 项目说明文档
├── main_使用文档.md                        # 详细使用指南
├── 模板注册说明.md                         # 模板管理系统说明
├── fuction.txt                            # 功能需求说明（开发文档）
└── need.txt                               # 技术实现要求（开发文档）

---

## 目录说明

### 1. 核心代码目录

#### `src/core/` - 核心功能模块

- **exporter.py**: 主导出接口，统一入口，协调各个模块完成文档导出
- **data_processor.py**: 数据处理器，统一处理JSON/CSV输入，智能提取表格、图表、图片
- **template_manager.py**: 模板管理器，负责模板上传、版本控制、加载
- **validator.py**: 格式校验器，检查文档完整性、链接有效性、样式一致性
- **default_template_generator.py**: 默认模板生成器，无模板模式时自动生成文档

#### `src/exporters/` - 导出器模块

- **base_exporter.py**: 导出器抽象基类，定义统一接口
- **word_exporter.py**: Word导出器，使用python-docx和Jinja2
- **html_exporter.py**: HTML导出器，使用jinja2模板引擎
- **pdf_exporter.py**: PDF导出器，使用weasyprint将HTML转为PDF

#### `src/processors/` - 数据处理器

- **table_processor.py**: 表格处理，自动匹配列数、合并单元格
- **chart_processor.py**: 图表生成，使用matplotlib生成折线图/柱状图
- **image_processor.py**: 图片处理，支持Base64和本地路径

#### `src/utils/` - 工具函数

- **file_utils.py**: 文件操作工具
- **logger.py**: 日志记录器
- **encryption.py**: 文档加密工具
- **parallel.py**: 并行处理工具
- **jinja2_filters.py**: Jinja2自定义过滤器

#### `src/models/` - 数据模型

- **data_models.py**: 数据模型定义（ExportResult、DataStructure等）

### 2. 数据存储目录

#### `templateFile/`

- **input/**: 存储输入的JSON/CSV文件，文件命名遵循"时间戳_原文件名"格式
- **output/**: 存储导出结果
  - `result/`: 导出的文档文件（result_{timestamp}.{ext}）
  - `log/`: 导出报告（log_{timestamp}.txt）
  - `problems/`: 错误日志（problems_{timestamp}.txt）
- **templates/**: 存储模板文件
  - `word/`: Word模板
  - `html/`: HTML模板
  - `pdf/`: PDF模板（HTML格式）
  - `metadata/`: 模板元数据（版本管理）

### 3. 配置和文档

#### `config/`

- **config.yaml**: 主配置文件，定义路径、导出参数、验证选项

#### 文档文件

- **README.md**: 项目说明文档
- **main_使用文档.md**: 详细使用指南
- **模板注册说明.md**: 模板管理系统说明
- **structure.md**: 完整的文件结构与功能说明

#### `WeasyPrint_config/`

- PDF环境配置相关文档和脚本

### 4. 开发和测试

#### `tests/`

- 包含各种单元测试和测试数据
- 提供示例运行脚本和模板检查工具

#### `venv/`

- Python虚拟环境（建议客户自行创建）

---

## 文件命名规范

### 输入文件

- 格式：`{timestamp}_{原文件名}.{ext}`
- 示例：`20240115_143022_data.json`

### 输出文件

- **结果文件**: `result_{timestamp}.{ext}`
- **日志文件**: `log_{timestamp}.txt`
- **错误文件**: `problems_{timestamp}.txt`

### 模板文件

- 格式：`{模板名}_v{版本号}_{timestamp}.{ext}`
- 示例：`report_template_v1_20240115_143022.docx`

---

## 占位符系统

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

---

## 技术栈

- **Python 3.8+**
- **python-docx** - Word文档生成
- **weasyprint** - HTML转PDF
- **jinja2** - 模板渲染
- **pandas** - CSV数据处理
- **matplotlib** - 图表生成
- **pillow** - 图片处理
- **PyPDF2** - PDF文件处理

---

## 使用流程

1. **准备数据**: 将JSON/CSV文件放入 `templateFile/input/`
2. **准备模板**（可选）: 上传自定义模板或使用默认模板
3. **执行导出**: 运行 `main.py`或调用API
4. **查看结果**: 在 `templateFile/output/result/`查看生成的文档
5. **检查日志**: 查看 `log/`和 `problems/`了解详细信息

---

## 注意事项

1. **虚拟环境**: 建议使用虚拟环境隔离依赖
2. **PDF配置**: Windows用户需要配置GTK+运行时（参考 `WeasyPrint_config/`）
3. **模板版本**: 系统自动管理模板版本，无需手动维护
4. **并行处理**: 批量导出时自动使用并行处理，避免内存溢出
5. **文件清理**: 定期清理 `temp_charts/`和 `output/`目录中的临时文件

---

## 更新日志

- **2025-11**: 初始版本，完整功能实现
- 支持Word/PDF/HTML三种格式导出
- 支持自定义模板和版本管理
- 支持无模板模式（自动生成）
- 支持批量导出和并行处理
- 完整的数据校验和日志系统
