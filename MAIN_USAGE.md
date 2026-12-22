# 主程序使用文档

## 概述

`main.py` 是文档导出工具的主入口文件，提供完整的命令行接口，支持将结构化数据（JSON/CSV）转化为可交付的文档格式（Word/PDF/HTML）。

## 快速开始

### 基本用法

```bash
# 使用输入文件和默认模板生成所有格式
python main.py -i data.json

# 使用 CSV 文件和默认模板
python main.py -i data.csv

# 使用示例数据生成文档
python main.py --use-sample
```

## 命令行参数说明

### 输入选项

| 参数 | 说明 | 示例 |
|------|------|------|
| `-i, --input` | 输入数据文件路径（JSON 或 CSV 格式） | `-i data.json` |
| `--use-sample` | 使用示例数据（当未指定输入文件时） | `--use-sample` |

### 模板选项

| 参数 | 说明 | 示例 |
|------|------|------|
| `-t, --template` | 模板名称（已注册的模板）或模板文件路径 | `-t my_template` 或 `-t ./template.docx` |
| `--template-version` | 模板版本号（仅在使用模板名称时有效） | `--template-version 2` |
| `--upload-template` | 上传模板文件路径（用于注册模板） | `--upload-template template.docx -t my_template` |
| `--change-log` | 模板变更日志（仅在上传模板时使用） | `--change-log "初始版本"` |
| `--format-type` | 上传模板的格式类型（word/html/pdf） | `--format-type word` |

### 输出选项

| 参数 | 说明 | 示例 |
|------|------|------|
| `-f, --format` | 输出格式（可指定多个），默认：word pdf html | `-f word` 或 `-f word pdf html` |
| `-o, --output-dir` | 输出目录路径（默认：output/result） | `-o ./my_output` |
| `--password` | 文档密码（用于加密 PDF/Word 文档） | `--password "mypassword"` |

### 其他选项

| 参数 | 说明 | 示例 |
|------|------|------|
| `-v, --verbose` | 显示详细输出 | `-v` |
| `--list-templates` | 列出所有已注册的模板 | `--list-templates` |
| `-h, --help` | 显示帮助信息 | `--help` |

## 使用场景

### 场景 1: 使用输入文件和默认模板

```bash
# 生成所有格式（Word、PDF、HTML）
python main.py -i data.json

# 只生成 Word 文档
python main.py -i data.json -f word

# 生成多个指定格式
python main.py -i data.csv -f word pdf
```

### 场景 2: 使用输入文件和指定模板

```bash
# 使用已注册的模板生成所有格式
python main.py -i data.json -t my_template

# 使用指定版本的模板
python main.py -i data.json -t my_template --template-version 2 -f word

# 直接使用模板文件路径（自动上传）
python main.py -i data.json -t ./template.docx -f word
```

### 场景 3: 使用示例数据和模板

```bash
# 使用示例数据和指定模板
python main.py --use-sample -t my_template -f pdf

# 使用示例数据和默认模板
python main.py --use-sample -f word
```

### 场景 4: 仅使用示例数据（无模板）

```bash
# 使用示例数据和默认模板生成所有格式
python main.py

# 或明确指定使用示例数据
python main.py --use-sample
```

### 场景 5: 上传模板

```bash
# 上传 Word 模板
python main.py --upload-template template.docx -t my_template --change-log "初始版本"

# 上传 HTML 模板
python main.py --upload-template template.html -t my_template --format-type html --change-log "初始版本"

# 上传 PDF 模板（实际是 HTML 文件）
python main.py --upload-template template.html -t my_template --format-type pdf --change-log "PDF模板"
```

### 场景 6: 使用自定义输出目录

```bash
# 指定输出目录
python main.py -i data.json -o ./my_output

# 指定输出目录并生成单个格式
python main.py -i data.json -t my_template -f word -o ./output
```

### 场景 7: 生成加密文档

```bash
# 生成加密的 Word 文档
python main.py -i data.json -f word --password "mypassword"

# 生成加密的 PDF 文档
python main.py -i data.json -f pdf --password "mypassword"
```

### 场景 8: 查看详细信息

```bash
# 显示详细的生成信息
python main.py -i data.json -t my_template -f word -v

# 输出示例：
# [1/1] 正在生成 WORD 文档... [OK] 成功
#    文件: output/result/result_20251122_225455.docx
#    大小: 36.26 KB
#    页数: 2
#    耗时: 0.27 秒
#    样式还原度: 100.00%
```

### 场景 9: 列出所有模板

```bash
# 查看已注册的所有模板
python main.py --list-templates
```

## 输入文件格式

### JSON 格式示例

```json
{
    "title": "项目报告",
    "content": "这是报告内容",
    "tables": {
        "数据表": [
            {"姓名": "张三", "年龄": 25, "城市": "北京"},
            {"姓名": "李四", "年龄": 30, "城市": "上海"}
        ]
    },
    "charts": {
        "sales": {
            "type": "line",
            "data": [
                {"x": "1月", "y": 100},
                {"x": "2月", "y": 200}
            ]
        }
    }
}
```

### CSV 格式示例

```csv
Task ID;Task Name;Assignee;Status;Due Date;Priority
1;Research Topic;John Doe;In Progress;2025-02-05;High
2;Design Mockup;Jane Smith;Completed;2025-01-20;Medium
```

**注意**：CSV 文件使用分号（`;`）作为分隔符。

## 输出文件位置

默认情况下，生成的文档保存在以下位置：

- **输出目录**: `output/result/`
- **日志文件**: `output/log/`
- **错误日志**: `output/problems/`

文件命名格式：`result_YYYYMMDD_HHMMSS.{扩展名}`

例如：
- `result_20251122_225455.docx`
- `result_20251122_225456.html`
- `result_20251122_225456.pdf`

## 模板管理

### 模板命名规范

模板文件按照以下格式命名：
```
模板名_版本号_时间戳.{扩展名}
```

例如：
- `task_progress_report_template_v1_20251122_224320.docx`
- `task_progress_report_template_v2_20251122_224324.html`

### 模板存储位置

- **Word 模板**: `templateFile/templates/word/`
- **HTML 模板**: `templateFile/templates/html/`
- **PDF 模板**: `templateFile/templates/pdf/`（实际是 HTML 文件）

### 模板元数据

模板元数据保存在：
```
templateFile/templates/metadata/{模板名}.json
```

## 错误处理

### 常见错误及解决方案

#### 1. 输入文件不存在

```
错误: 输入文件不存在: data.json
```

**解决方案**：检查文件路径是否正确，使用绝对路径或确保文件在当前目录。

#### 2. 模板加载失败

```
模板加载失败，将使用默认模板
```

**解决方案**：
- 检查模板名称是否正确
- 确保模板已上传到模板管理器
- 可以使用 `--list-templates` 查看所有已注册的模板

#### 3. 格式不支持

```
错误: 不支持的输入文件格式: .txt（仅支持 .json 和 .csv）
```

**解决方案**：确保输入文件是 JSON 或 CSV 格式。

#### 4. 模板格式错误

```
错误: 不支持的模板文件格式: .txt（支持: .docx, .html, .htm）
```

**解决方案**：确保模板文件格式正确。

## 最佳实践

### 1. 数据准备

- **JSON 文件**：确保 JSON 格式正确，可以使用在线 JSON 验证工具检查
- **CSV 文件**：使用分号（`;`）作为分隔符，确保编码为 UTF-8

### 2. 模板设计

- **Word 模板**：使用 Jinja2 语法（`{{ variable }}`、`{% for %}` 等）
- **HTML/PDF 模板**：使用标准的 HTML 和 CSS，支持 Jinja2 模板语法

### 3. 批量处理

```bash
# 批量处理多个文件
for file in *.json; do
    python main.py -i "$file" -t my_template -f word
done
```

### 4. 版本控制

- 使用 `--change-log` 记录每次模板变更的原因
- 使用 `--template-version` 指定特定版本的模板

## 完整示例

### 示例 1: 从 CSV 文件生成任务进度报告

```bash
python main.py \
    -i tests/test_data/test2/sample-1.csv \
    -t task_progress_report_template \
    -f word html pdf \
    -v
```

### 示例 2: 上传模板并生成文档

```bash
# 步骤1: 上传模板
python main.py \
    --upload-template templateFile/templates/word/my_template.docx \
    -t my_template \
    --change-log "初始版本"

# 步骤2: 使用模板生成文档
python main.py \
    -i data.json \
    -t my_template \
    -f word pdf \
    -v
```

### 示例 3: 使用示例数据快速测试

```bash
python main.py --use-sample -f word -v
```

### 示例 4: 生成加密文档

```bash
python main.py \
    -i data.json \
    -t my_template \
    -f pdf \
    --password "secret123" \
    -v
```

## 高级功能

### 1. 使用环境变量

可以在代码中使用环境变量配置默认参数（需要修改代码）。

### 2. 批量导出

```bash
# 为多个输入文件生成文档
for input_file in data1.json data2.json data3.json; do
    python main.py -i "$input_file" -t my_template -f word
done
```

### 3. 脚本自动化

创建批处理脚本（Windows）：

```batch
@echo off
python main.py -i data.json -t my_template -f word pdf html
pause
```

创建 Shell 脚本（Linux/Mac）：

```bash
#!/bin/bash
python main.py -i data.json -t my_template -f word pdf html
```

## 故障排除

### 问题 1: 程序无法找到模块

**错误信息**：
```
ModuleNotFoundError: No module named 'src'
```

**解决方案**：
确保在项目根目录运行程序：
```bash
cd /path/to/project
python main.py ...
```

### 问题 2: PDF 生成失败

**错误信息**：
```
RuntimeError: WeasyPrint 需要 GTK+ 运行时库
```

**解决方案**：
1. 安装 GTK3-Runtime（Windows）
2. 配置系统 PATH 环境变量
3. 参考 `WEASYPRINT_WINDOWS_SETUP.md` 文档

### 问题 3: 模板渲染错误

**错误信息**：
```
jinja2.exceptions.UndefinedError: 'variable' is undefined
```

**解决方案**：
1. 检查模板中的变量名是否正确
2. 确保输入数据包含模板需要的所有变量
3. 使用 `-v` 参数查看详细错误信息

## 获取帮助

### 查看帮助信息

```bash
python main.py --help
```

### 查看版本信息

```bash
python main.py --version  # 如果支持
```

## 相关文档

- **项目 README**: `README.md`
- **配置文件说明**: `config/config.yaml`
- **WeasyPrint 配置**: `WEASYPRINT_WINDOWS_SETUP.md`
- **功能需求**: `fuction.txt`
- **需求说明**: `need.txt`

## 技术支持

如遇到问题，请：
1. 检查错误日志：`output/problems/`
2. 查看详细日志：`output/log/`
3. 使用 `-v` 参数获取详细信息
4. 检查输入文件和模板格式是否正确

## 更新日志

- **v1.0.0** (2025-11-22): 初始版本
  - 支持 JSON/CSV 输入
  - 支持 Word/PDF/HTML 输出
  - 支持自定义模板
  - 支持默认模板生成器
  - 支持文档加密
  - 支持批量导出

