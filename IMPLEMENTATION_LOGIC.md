# 实现基础逻辑说明

## 一、整体架构流程

```
输入数据(JSON/CSV) + 模板文件 → 数据解析 → 模板加载 → 数据填充 → 文档生成 → 格式校验 → 输出保存
```

## 二、核心模块实现逻辑

### 1. 数据输入与解析模块 (`src/core/data_processor.py`)

**功能**：统一处理 JSON/CSV 格式的输入数据

**实现逻辑**：
```
1. 接收输入：dict 或 Path 对象
   - 如果是 Path：读取文件（自动识别 JSON/CSV）
   - 如果是 dict：直接使用
   
2. 数据解析：
   - JSON：使用 json.load() 解析
   - CSV：使用 pandas.read_csv() 解析为 DataFrame，再转换为 dict
   
3. 数据标准化：
   - 统一转换为嵌套字典结构
   - 处理特殊数据类型（日期、数字格式等）
   
4. 返回标准化的数据字典
```

**关键点**：
- 支持时间戳命名：`{timestamp}_{filename}.{ext}`
- 自动识别文件格式
- 数据验证（检查必需字段）

### 2. 模板管理模块 (`src/core/template_manager.py`)

**功能**：管理模板的上传、版本控制、加载

**实现逻辑**：
```
1. 模板上传：
   - 接收模板文件（Word/PDF/HTML）
   - 生成版本号（自动递增）
   - 按 "模板名_版本号_时间戳" 命名
   - 保存到 templateFile/templates/{format}/
   - 记录元数据到 metadata/{模板名}_versions.json

2. 版本管理：
   - versions.json 结构：
     {
       "template_name": "report_template",
       "versions": [
         {
           "version": 1,
           "timestamp": "20240115_143022",
           "file_path": "...",
           "change_log": "初始版本"
         }
       ]
     }

3. 模板加载：
   - 根据模板名和版本号查找模板
   - 加载模板文件
   - 解析占位符（{{title}}, {{table:data}}, {{image:chart}}）
```

**关键点**：
- 版本号自动递增
- 元数据 JSON 记录变更历史
- 支持按版本号或最新版本加载

### 3. 数据填充处理器 (`src/processors/`)

#### 3.1 表格处理器 (`table_processor.py`)

**实现逻辑**：
```
1. 识别表格占位符：{{table:data}} 或 {{table:data_name}}
   
2. 数据匹配：
   - 从数据字典中提取对应的表格数据
   - 数据格式：list of dict 或 list of list
   
3. 表格生成：
   - Word：使用 python-docx 创建表格
     - 自动匹配列数
     - 支持合并单元格（根据数据中的 merge 标记）
   - PDF/HTML：使用 HTML table 标签
     - 通过 jinja2 模板渲染
   
4. 样式保持：
   - 从模板中提取表格样式
   - 应用到新生成的表格
```

#### 3.2 图表处理器 (`chart_processor.py`)

**实现逻辑**：
```
1. 识别图表占位符：{{chart:data}} 或 {{chart:data_name:type}}
   - type: line/bar（折线图/柱状图）
   
2. 数据提取：
   - 从 CSV 数据或 JSON 数据中提取图表数据
   - 转换为图表库需要的格式（matplotlib/plotly）
   
3. 图表生成：
   - 使用 matplotlib 生成图表
   - 保存为临时图片文件（PNG）
   - 或转换为 Base64 编码
   
4. 图片插入：
   - Word：插入图片对象
   - PDF/HTML：嵌入图片标签
```

#### 3.3 图片处理器 (`image_processor.py`)

**实现逻辑**：
```
1. 识别图片占位符：{{image:name}} 或 {{image:name:path}}
   
2. 图片来源处理：
   - Base64：解码为图片对象
   - 本地路径：读取图片文件
   - URL：下载图片（可选）
   
3. 图片插入：
   - Word：插入图片，保持原始尺寸或按占位符大小
   - PDF/HTML：嵌入图片标签
```

### 4. 导出器模块 (`src/exporters/`)

#### 4.1 基类设计 (`base_exporter.py`)

**实现逻辑**：
```python
class BaseExporter:
    def export(self, template_path, data, output_path):
        """统一接口"""
        # 1. 加载模板
        # 2. 填充数据
        # 3. 生成文档
        # 4. 保存文件
        pass
    
    def fill_template(self, template, data):
        """填充模板数据"""
        pass
```

#### 4.2 Word 导出器 (`word_exporter.py`)

**实现逻辑**：
```
1. 加载模板：
   - 使用 python-docx 打开 .docx 模板
   
2. 占位符替换：
   - 遍历所有段落，查找 {{placeholder}}
   - 简单文本：直接替换
   - 表格：调用 table_processor
   - 图片：调用 image_processor
   
3. 样式保持：
   - 保留原模板的字体、段落格式
   - 保留页眉页脚
   
4. 保存文档：
   - 保存为新的 .docx 文件
```

**技术要点**：
- python-docx 的 Document 对象操作
- 段落、表格、图片的插入
- 样式复制

#### 4.3 PDF 导出器 (`pdf_exporter.py`)

**实现逻辑**：
```
1. 模板处理：
   - PDF 模板实际是 HTML 模板（weasyprint 需要 HTML）
   - 或使用 HTML 模板作为中间格式
   
2. 数据填充：
   - 使用 jinja2 渲染 HTML 模板
   - 替换所有占位符
   - 处理表格、图表、图片
   
3. PDF 生成：
   - 使用 weasyprint 将 HTML 转换为 PDF
   - 保持样式（CSS）
   
4. 保存文件
```

**技术要点**：
- jinja2 模板引擎
- weasyprint HTML→PDF 转换
- CSS 样式支持

#### 4.4 HTML 导出器 (`html_exporter.py`)

**实现逻辑**：
```
1. 加载 HTML 模板
   
2. 使用 jinja2 渲染：
   - 替换占位符
   - 处理表格、图表、图片
   
3. 保存 HTML 文件
```

**技术要点**：
- jinja2 模板渲染
- HTML/CSS 样式保持

### 5. 格式校验模块 (`src/core/validator.py`)

**实现逻辑**：
```
1. 数据填充校验：
   - 检查表格行数是否匹配
   - 检查必需字段是否填充
   - 检查数据类型是否正确
   
2. 链接有效性校验：
   - 提取文档中的所有链接
   - 检查链接是否可访问（可选）
   
3. 样式一致性校验：
   - 检查字体是否统一
   - 检查页眉页脚是否一致
   - 检查标题样式
   
4. 生成校验报告：
   - 记录所有问题
   - 保存到 problems_{timestamp}.txt
```

### 6. 主导出接口 (`src/core/exporter.py`)

**实现逻辑**：
```python
def export_document(
    data: dict | Path,           # 输入数据
    template_name: str,          # 模板名称
    output_format: str,          # 输出格式：'word'/'pdf'/'html'
    template_version: int = None, # 模板版本（None 表示最新）
    output_dir: Path = None      # 输出目录
) -> dict:
    """
    主流程：
    1. 数据解析（data_processor）
    2. 模板加载（template_manager）
    3. 选择导出器（根据 output_format）
    4. 数据填充（processors）
    5. 文档生成（exporter）
    6. 格式校验（validator）
    7. 保存输出（file_utils）
    8. 生成日志（logger）
    
    返回：
    {
        'result_file': Path,     # 导出文件路径
        'log_file': Path,        # 日志文件路径
        'problems_file': Path,   # 错误日志路径
        'status': 'success'/'failed',
        'metadata': {
            'file_size': int,
            'page_count': int,
            'generation_time': float
        }
    }
    """
```

### 7. 工具模块 (`src/utils/`)

#### 7.1 文件工具 (`file_utils.py`)

**实现逻辑**：
```
1. 时间戳命名：
   - 生成格式：{timestamp}_{filename}.{ext}
   - 时间戳格式：YYYYMMDD_HHMMSS
   
2. 路径管理：
   - 标准化路径（使用 Path 对象）
   - 自动创建目录
   - 处理相对路径和绝对路径
   
3. 文件操作：
   - 安全保存（先写临时文件，再重命名）
   - 文件大小计算
   - 页数统计（PDF/Word）
```

#### 7.2 日志工具 (`logger.py`)

**实现逻辑**：
```
1. 导出日志（log_{timestamp}.txt）：
   - 文件大小
   - 页数
   - 生成耗时
   - 处理的数据量
   
2. 错误日志（problems_{timestamp}.txt）：
   - 格式错误
   - 数据缺失
   - 校验失败项
   
3. 日志格式：
   - 结构化文本（便于解析）
   - 时间戳记录
```

#### 7.3 并行处理工具 (`parallel.py`)

**实现逻辑**：
```
1. 批量导出：
   - 接收多个导出任务
   - 使用 multiprocessing 或 concurrent.futures
   
2. 内存管理：
   - 大文件分块处理
   - 及时释放资源
   - 限制并发数量
   
3. 错误处理：
   - 单个任务失败不影响其他任务
   - 收集所有错误信息
```

## 三、完整执行流程

### 单文档导出流程：

```
1. 用户调用 export_document()
   ↓
2. 数据处理器解析输入（JSON/CSV → dict）
   ↓
3. 模板管理器加载模板（根据模板名和版本）
   ↓
4. 根据输出格式选择导出器（Word/PDF/HTML）
   ↓
5. 导出器处理模板：
   - 识别占位符
   - 调用对应的处理器（表格/图表/图片）
   - 填充数据
   ↓
6. 生成文档
   ↓
7. 格式校验器检查文档
   ↓
8. 文件工具保存：
   - result_{timestamp}.{ext}（导出文件）
   - log_{timestamp}.txt（导出报告）
   - problems_{timestamp}.txt（错误日志）
   ↓
9. 返回结果字典
```

### 批量导出流程：

```
1. 接收批量任务列表
   ↓
2. 并行处理工具分配任务
   ↓
3. 每个任务执行单文档导出流程
   ↓
4. 收集所有结果
   ↓
5. 生成汇总报告
```

## 四、关键技术点

### 1. 占位符解析

**占位符格式**：
- 文本：`{{title}}` → 直接替换
- 表格：`{{table:data}}` → 调用表格处理器
- 图表：`{{chart:data:line}}` → 调用图表处理器
- 图片：`{{image:logo}}` → 调用图片处理器

**解析逻辑**：
```python
import re

def parse_placeholder(text):
    # 匹配 {{xxx}} 格式
    pattern = r'\{\{(\w+)(?::([\w:]+))?\}\}'
    matches = re.findall(pattern, text)
    # matches: [('title', ''), ('table', 'data'), ('chart', 'data:line')]
```

### 2. 模板版本管理

**文件结构**：
```
templateFile/templates/
├── word/
│   ├── report_template_v1_20240115_143022.docx
│   └── report_template_v2_20240116_100000.docx
└── metadata/
    └── report_template_versions.json
```

**版本 JSON 结构**：
```json
{
  "template_name": "report_template",
  "current_version": 2,
  "versions": [
    {
      "version": 1,
      "timestamp": "20240115_143022",
      "file_path": "word/report_template_v1_20240115_143022.docx",
      "change_log": "初始版本",
      "created_at": "2024-01-15 14:30:22"
    }
  ]
}
```

### 3. 数据标准化

**输入数据格式**：
```python
{
    "title": "报告标题",
    "tables": {
        "data": [
            {"col1": "value1", "col2": "value2"},
            {"col1": "value3", "col2": "value4"}
        ]
    },
    "charts": {
        "sales": {
            "type": "line",
            "data": [{"x": "Jan", "y": 100}, ...]
        }
    },
    "images": {
        "logo": "/path/to/logo.png"  # 或 base64 字符串
    }
}
```

## 五、配置管理

**config.yaml 结构**：
```yaml
# 路径配置
paths:
  input_dir: "templateFile/input"
  output_dir: "templateFile/output"
  template_dir: "templateFile/templates"
  log_dir: "logs"

# 导出配置
export:
  default_format: "word"
  max_parallel_tasks: 4
  chunk_size: 1024  # 大文件分块大小（KB）

# 模板配置
template:
  default_version: "latest"  # 或指定版本号
  auto_increment_version: true

# 校验配置
validation:
  check_links: false  # 是否检查链接有效性
  strict_mode: false  # 严格模式（任何错误都失败）
```

## 六、错误处理策略

1. **数据解析错误**：记录到 problems 文件，返回失败状态
2. **模板加载错误**：抛出异常，提示模板不存在
3. **数据填充错误**：记录缺失字段，继续处理（或根据配置决定是否失败）
4. **格式校验错误**：记录到 problems 文件，但不阻止文档生成
5. **文件保存错误**：抛出异常，确保数据不丢失

## 七、性能优化考虑

1. **模板缓存**：已加载的模板缓存到内存
2. **并行处理**：批量导出使用多进程
3. **大文件处理**：分块读取和写入
4. **资源释放**：及时关闭文件句柄，释放内存

## 八、扩展性设计

1. **新增格式**：继承 BaseExporter，实现新的导出器
2. **新增处理器**：在 processors/ 目录添加新的处理器
3. **自定义校验**：扩展 validator 模块
4. **插件机制**：预留接口，支持自定义处理逻辑

