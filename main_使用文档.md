# main.py 使用示例

## 使用示例

### 1. 使用默认模板生成文档

#### 1.1 JSON 文件 + 默认模板

```bash
# 生成所有格式（Word、PDF、HTML）
python main.py -i tests/test_data/test1/sample-1.json

# 只生成 Word 文档
python main.py -i tests/test_data/test1/sample-1.json -f word

# 生成 Word 和 PDF（两种格式）
python main.py -i tests/test_data/test1/sample-1.json -f word pdf
```

**运行结果（所有格式）**：

```
============================================================
开始生成文档
============================================================
输入文件: tests/test_data/test1/sample-1.json
使用模板: 默认模板（自动生成）
输出格式: word, pdf, html

[1/3] 正在生成 WORD 文档... [OK] 成功
[2/3] 正在生成 PDF 文档... [OK] 成功
[3/3] 正在生成 HTML 文档... [OK] 成功

============================================================
生成结果总结
============================================================
成功: 3/3

生成的文件:
  WORD: output/result/result_20251123_154911.docx
  PDF: output/result/result_20251123_154912.pdf
  HTML: output/result/result_20251123_154913.html
```

**运行结果（单一格式 Word）**：

```bash
python main.py -i tests/test_data/test1/sample-1.json -f word
```

```
============================================================
开始生成文档
============================================================
输入文件: tests/test_data/test1/sample-1.json
使用模板: 默认模板（自动生成）
输出格式: word

[1/1] 正在生成 WORD 文档... [OK] 成功

============================================================
生成结果总结
============================================================
成功: 1/1

生成的文件:
  WORD: output/result/result_20251123_160601.docx
```

**运行结果（两种格式 Word + PDF）**：

```bash
python main.py -i tests/test_data/test1/sample-1.json -f word pdf
```

```
============================================================
开始生成文档
============================================================
输入文件: tests/test_data/test1/sample-1.json
使用模板: 默认模板（自动生成）
输出格式: word, pdf

[1/2] 正在生成 WORD 文档... [OK] 成功
[2/2] 正在生成 PDF 文档... [OK] 成功

============================================================
生成结果总结
============================================================
成功: 2/2

生成的文件:
  WORD: output/result/result_20251123_160606.docx
  PDF: output/result/result_20251123_160606.pdf
```

#### 1.2 CSV 文件 + 默认模板

```bash
# 生成所有格式（Word、PDF、HTML）
python main.py -i tests/test_data/test2/sample-1.csv

# 只生成 Word 文档
python main.py -i tests/test_data/test2/sample-1.csv -f word

# 生成 Word 和 PDF（两种格式）
python main.py -i tests/test_data/test2/sample-1.csv -f word pdf
```

**运行结果（sample-1.csv，所有格式）**：

```
============================================================
开始生成文档
============================================================
输入文件: tests/test_data/test2/sample-1.csv
使用模板: 默认模板（自动生成）
输出格式: word, pdf, html

[1/3] 正在生成 WORD 文档... [OK] 成功
[2/3] 正在生成 PDF 文档... [OK] 成功
[3/3] 正在生成 HTML 文档... [OK] 成功

============================================================
生成结果总结
============================================================
成功: 3/3

生成的文件:
  WORD: output/result/result_20251122_235136.docx
  PDF: output/result/result_20251122_235136.pdf
  HTML: output/result/result_20251122_235136.html
```

**运行结果（sample-1.csv，单一格式 Word）**：

```
成功: 1/1
生成的文件:
  WORD: output/result/result_20251123_154933.docx
```

**运行结果（sample-1.csv，两种格式 Word + PDF）**：

```
成功: 2/2
生成的文件:
  WORD: output/result/result_20251123_154938.docx
  PDF: output/result/result_20251123_154938.pdf
```

**说明**：

- 使用默认模板时，系统会根据数据结构自动生成格式规范的文档
- CSV 文件支持逗号（`,`）或分号（`;`）分隔（自动检测）
- 缺失值（NaN、None、空字符串、空JSON值）会自动显示为 `null`

---

### 2. 使用指定模板生成文档

#### 2.1 JSON 文件 + 指定模板

```bash
# 生成所有格式（Word、PDF、HTML）
python main.py -i tests/test_data/test1/sample-1.json -t test_data_ver1 -f word pdf html

# 只生成 Word 文档
python main.py -i tests/test_data/test1/sample-1.json -t test_data_ver1 -f word

# 生成 Word 和 PDF（两种格式）
python main.py -i tests/test_data/test1/sample-1.json -t test_data_ver1 -f word pdf
```

**运行结果（所有格式）**：

```
============================================================
开始生成文档
============================================================
输入文件: tests/test_data/test1/sample-1.json
使用模板: test_data_ver1
输出格式: word, pdf, html

[1/3] 正在生成 WORD 文档... [OK] 成功
[2/3] 正在生成 PDF 文档... [OK] 成功
[3/3] 正在生成 HTML 文档... [OK] 成功

============================================================
生成结果总结
============================================================
成功: 3/3

生成的文件:
  WORD: output/result/result_20251123_153740.docx
  PDF: output/result/result_20251123_153740.pdf
  HTML: output/result/result_20251123_153741.html
```

**运行结果（单一格式 Word）**：

```
成功: 1/1
生成的文件:
  WORD: output/result/result_20251123_154943.docx
```

**运行结果（两种格式 Word + PDF）**：

```
成功: 2/2
生成的文件:
  WORD: output/result/result_20251123_154948.docx
  PDF: output/result/result_20251123_154948.pdf
```

#### 2.2 CSV 文件 + 指定模板

```bash
# 生成所有格式（Word、PDF、HTML）
python main.py -i tests/test_data/test2/sample-1.csv -t task_progress_report_template -f word pdf html

# 只生成 Word 文档
python main.py -i tests/test_data/test2/sample-1.csv -t task_progress_report_template -f word

# 生成 Word 和 PDF（两种格式）
python main.py -i tests/test_data/test2/sample-1.csv -t task_progress_report_template -f word pdf
```

**运行结果（所有格式）**：

```
成功: 3/3
生成的文件:
  WORD: output/result/result_20251123_160729.docx
  PDF: output/result/result_20251123_160729.pdf
  HTML: output/result/result_20251123_160730.html
```

**运行结果（单一格式 Word）**：

```
成功: 1/1
生成的文件:
  WORD: output/result/result_20251123_154954.docx
```

**运行结果（两种格式 Word + PDF）**：

```bash
python main.py -i tests/test_data/test2/sample-1.csv -t task_progress_report_template -f word pdf
```

```
成功: 2/2
生成的文件:
  WORD: output/result/result_XXXXX.docx
  PDF: output/result/result_XXXXX.pdf
```

**说明**：

- 模板名称 `test_data_ver1` 或 `task_progress_report_template` 必须是已注册的模板
- 系统会根据输出格式自动选择对应格式的模板（Word/PDF/HTML）
- 如果不指定模板，系统会使用默认模板生成器

---

### 3. 上传模板

```bash
# 上传 Word 模板
python main.py --upload-template templateFile/templates/word/test_data_ver1.docx -t test_data_ver1 --change-log "初始版本"

# 上传 HTML 模板
python main.py --upload-template templateFile/templates/html/test_data_ver1.html -t test_data_ver1 --format-type html --change-log "HTML版本"

# 上传 PDF 模板（实际上是 HTML 文件）
python main.py --upload-template templateFile/templates/pdf/test_data_ver1.html -t test_data_ver1 --format-type pdf --change-log "PDF版本"

# 列出所有已注册的模板
python main.py --list-templates
```

**说明**：

- 模板上传后会自动分配版本号
- 同一模板的不同格式（Word/PDF/HTML）需要分别上传
- 上传后的模板可以通过模板名称直接使用

---

### 4. 图片、图表和表格合并示例

本节展示如何使用包含图片（Base64和本地存储）、图表和自动合并单元格的完整示例。

#### 4.1 使用月度报表模板生成文档

```bash
# 使用月度报表模板生成所有格式（Word、PDF、HTML）
python main.py -i tests/test_data/test3/sample-1.json -t monthly_report_template -f word pdf html

# 只生成 Word 文档
python main.py -i tests/test_data/test3/sample-1.json -t monthly_report_template -f word

# 只生成 HTML 文档
python main.py -i tests/test_data/test3/sample-1.json -t monthly_report_template -f html

# 只生成 PDF 文档
python main.py -i tests/test_data/test3/sample-1.json -t monthly_report_template -f pdf
```

**运行结果（Word格式）**：

```
============================================================
开始生成文档
============================================================
输入文件: tests/test_data/test3/sample-1.json
使用模板: monthly_report_template
输出格式: word

[1/1] 正在生成 WORD 文档... [OK] 成功

============================================================
生成结果总结
============================================================
成功: 1/1

生成的文件:
  WORD: templateFile/output/result/result_20251123_225552.docx
```

**运行结果（HTML格式）**：

```
============================================================
开始生成文档
============================================================
输入文件: tests/test_data/test3/sample-1.json
使用模板: monthly_report_template
输出格式: html

[1/1] 正在生成 HTML 文档... [OK] 成功

============================================================
生成结果总结
============================================================
成功: 1/1

生成的文件:
  HTML: templateFile/output/result/result_20251123_225606.html
```

**运行结果（PDF格式）**：

```
============================================================
开始生成文档
============================================================
输入文件: tests/test_data/test3/sample-1.json
使用模板: monthly_report_template
输出格式: pdf

[1/1] 正在生成 PDF 文档... [OK] 成功

============================================================
生成结果总结
============================================================
成功: 1/1

生成的文件:
  PDF: templateFile/output/result/result_20251123_225612.pdf
```

**说明**：

- 该模板支持以下特性：
  - ✅ **表格自动合并单元格**：根据 `table_merge` 配置自动合并指定单元格
  - ✅ **图表生成**：自动生成折线图/柱状图并嵌入文档
  - ✅ **Base64 图片**：支持 `data:image/webp;base64,...` 格式的图片
  - ✅ **本地图片路径**：支持相对路径（如 `image/zfvelthfn23.jpg`）
  - ✅ **图片格式转换**：自动将 WebP 格式转换为 PNG（Word 兼容）
  - ✅ **图片居中对齐**：所有图片自动居中显示，并包含说明文字

#### 4.2 使用默认模板生成文档

```bash
# 使用默认模板生成所有格式
python main.py -i tests/test_data/test3/sample-1.json -f word pdf html

# 只生成 Word 文档
python main.py -i tests/test_data/test3/sample-1.json -f word
```

**运行结果**：

```
============================================================
开始生成文档
============================================================
输入文件: tests/test_data/test3/sample-1.json
使用模板: 默认模板（自动生成）
输出格式: word, pdf, html

[1/3] 正在生成 WORD 文档... [OK] 成功
[2/3] 正在生成 PDF 文档... [OK] 成功
[3/3] 正在生成 HTML 文档... [OK] 成功

============================================================
生成结果总结
============================================================
成功: 3/3

生成的文件:
  WORD: templateFile/output/result/result_20251123_225719.docx
  PDF: templateFile/output/result/result_20251123_225719.pdf
  HTML: templateFile/output/result/result_20251123_225720.html
```

**说明**：

- 默认模板也会自动识别并支持以下功能：
  - ✅ 表格数据自动格式化（包括合并单元格）
  - ✅ 图表自动生成和嵌入
  - ✅ 图片自动加载和嵌入（支持 Base64 和本地路径）

#### 4.3 示例数据说明

示例文件 `tests/test_data/test3/sample-1.json` 包含以下结构：

```json
{
  "document": {
    "title": "月度报表",
    "date": "2024-05-31"
  },
  "table_data": [
    {"部门": "销售", "销售额": 120000, "增长率": 0.12},
    {"部门": "研发", "销售额": 90000, "增长率": 0.08},
    {"部门": "运营", "销售额": 60000, "增长率": 0.05}
  ],
  "table_merge": {
    "merge_rows": [
      {"start_row": 0, "end_row": 1, "start_col": 0, "end_col": 0}
    ]
  },
  "chart_data": {
    "type": "line",
    "title": "本月销售趋势",
    "x_label": "周次",
    "y_label": "销售额",
    "series": [
      {"name": "销售额", "points": [20000, 25000, 23000, 27000, 30000, 32000, 31000]}
    ],
    "labels": ["W1", "W2", "W3", "W4", "W5", "W6", "W7"]
  },
  "images": [
    {
      "src": "data:image/webp;base64,...",
      "alt": "签名",
      "width": 200,
      "height": 50
    },
    {
      "src": "image/zfvelthfn23.jpg",
      "alt": "公司徽标",
      "width": 100,
      "height": 40
    }
  ]
}
```

**说明**：

- `table_merge` 配置说明：
  - `start_row` / `end_row`：合并的起始行和结束行（基于0的索引）
  - `start_col` / `end_col`：合并的起始列和结束列（基于0的索引）
- `chart_data` 配置说明：
  - `type`：图表类型（`line` 或 `bar`）
  - `series`：数据系列列表，每个系列包含 `name` 和 `points`
  - `labels`：X轴标签列表
- `images` 配置说明：
  - `src`：图片源，支持 `data:image/...;base64,...`、`base64:...` 或本地文件路径
  - `alt`：图片说明文字
  - `width` / `height`：图片显示尺寸（像素）

---

### 5. 高级用法

#### 5.1 生成加密文档

```bash
# 生成加密的 PDF 文档
python main.py -i tests/test_data/test1/sample-1.json -f pdf --password "mypassword123"
```

**运行结果**：

```
成功: 1/1
生成的文件:
  PDF: output/result/result_20251123_155005.pdf
```

**说明**：生成的 PDF 文件已加密，打开时需要输入密码 `mypassword123`。

#### 5.2 自定义输出目录

```bash
# 自定义输出目录
python main.py -i tests/test_data/test1/sample-1.json -o output
```

**说明**：所有输出文件将保存到 `output/` 目录下（包括 `result/`、`log/`、`problems/` 子目录）。

#### 5.3 显示详细信息

```bash
# 显示详细信息
python main.py -i tests/test_data/test1/sample-1.json -t test_data_ver1 -f word pdf html -v
```

**说明**：使用 `-v` 参数可以显示更详细的生成信息，包括文件大小、页数、耗时等。

#### 5.4 使用示例数据

```bash
# 使用示例数据和默认模板
python main.py --use-sample
```

**运行结果**：

```
成功: 3/3
生成的文件:
  WORD: output/result/result_20251123_154959.docx
  PDF: output/result/result_20251123_154959.pdf
  HTML: output/result/result_20251123_155000.html
```

**说明**：当没有指定输入文件时，系统会使用内置的示例数据生成文档。

---

## 总结

本工具支持以下功能：

- ✅ **默认模板**：自动根据数据结构生成格式规范的文档
- ✅ **指定模板**：使用已注册的自定义模板生成文档
- ✅ **多格式输出**：支持 Word、PDF、HTML 三种格式，可单独或组合生成
- ✅ **模板管理**：支持模板上传和版本管理
- ✅ **文档加密**：支持 PDF/Word 文档密码保护
- ✅ **灵活输入**：支持 JSON 和 CSV 格式，自动处理缺失值

**文件路径说明**：

- 所有路径均相对于项目根目录
- 输出文件保存在 `output/` 目录下的对应子目录：
  - `output/result/` - 导出的文档文件
  - `output/log/` - 导出报告（文件大小、页数、生成耗时）
  - `output/problems/` - 错误日志（格式错误、数据缺失提示）
- 文件名格式：`result_YYYYMMDD_HHMMSS.{docx|pdf|html}`
