# PDF 生成环境配置说明

## 📋 运行结果

使用默认模板运行 `sample-1.json` 的结果：

✅ **Word 文档生成成功**：
- 文件：`templateFile/output/word_version/result_20251120_222940.docx`
- 大小：36.85 KB
- 页数：6 页

✅ **HTML 文档生成成功**：
- 文件：`templateFile/output/html_version/result_20251120_222940.html`
- 大小：5.76 KB

❌ **PDF 文档生成失败**：
- 原因：缺少 GTK+ 运行时库
- 错误：`cannot load library 'libgobject-2.0-0'`

---

## 🔧 PDF 生成环境配置

### 问题说明

WeasyPrint 在 Windows 上需要 **GTK+ 运行时库**，即使已安装这些库，也需要正确配置环境变量才能让 Python 找到它们。

### 解决方案

#### 方案1：安装 GTK3-Runtime（推荐）

1. **下载 GTK3-Runtime for Windows**
   - 访问：https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer
   - 或：https://www.gtk.org/docs/installations/windows/
   - 下载并安装 GTK3-Runtime

2. **找到安装目录**
   - 默认安装路径通常是：
     - `C:\Program Files\GTK3-Runtime Win64\bin`
     - `C:\Program Files (x86)\GTK3-Runtime Win64\bin`
     - `C:\GTK\bin`

3. **配置环境变量（选择一种方法）**

   **方法A：添加到系统 PATH（永久配置）** ⭐ 推荐
   - 右键"此电脑" → "属性" → "高级系统设置" → "环境变量"
   - 在"系统变量"中找到 `Path`，点击"编辑"
   - 点击"新建"，添加 GTK+ 的 `bin` 目录路径（例如：`C:\Program Files\GTK3-Runtime Win64\bin`）
   - 点击"确定"保存
   - **重要**：需要重启命令行窗口或 IDE 才能生效

   **方法B：设置环境变量 GTK_BIN_PATH（永久配置）**
   - 在"系统变量"中点击"新建"
   - 变量名：`GTK_BIN_PATH`
   - 变量值：GTK+ bin 目录路径（例如：`C:\Program Files\GTK3-Runtime Win64\bin`）
   - 点击"确定"保存
   - 需要重启命令行窗口或 IDE 才能生效

   **方法C：在 PowerShell 中临时设置（仅当前会话）**
   ```powershell
   $env:Path += ";C:\Program Files\GTK3-Runtime Win64\bin"
   ```
   ⚠️ 注意：关闭 PowerShell 后设置会失效

4. **验证配置**
   ```powershell
   # 运行配置工具
   python configure_weasyprint.py
   
   # 或者指定路径
   python configure_weasyprint.py "C:\Program Files\GTK3-Runtime Win64\bin"
   ```

#### 方案2：使用项目配置工具

项目已包含自动配置工具 `configure_weasyprint.py`，它会自动搜索常见的 GTK+ 安装位置。

1. **运行配置工具**
   ```powershell
   python configure_weasyprint.py
   ```

2. **如果自动搜索失败，手动指定路径**
   ```powershell
   python configure_weasyprint.py "C:\Program Files\GTK3-Runtime Win64\bin"
   ```

#### 方案3：代码中动态配置（临时方案）

如果不想修改系统环境变量，可以在代码中动态配置：

```python
import os
from pathlib import Path

# 配置 GTK+ 路径
gtk_paths = [
    r"C:\GTK\bin",
    r"C:\Program Files\GTK3-Runtime Win64\bin",
    r"C:\Program Files (x86)\GTK3-Runtime Win64\bin",
    r"C:\msys64\mingw64\bin",
]

for gtk_path in gtk_paths:
    if Path(gtk_path).exists():
        os.add_dll_directory(gtk_path)
        print(f"已配置 GTK+ 路径: {gtk_path}")
        break
```

**注意**：这种方法需要在每次运行程序时执行，且必须在导入 `weasyprint` 之前执行。

---

## ✅ 验证配置是否成功

运行以下命令验证：

```powershell
python -c "from weasyprint import HTML; print('WeasyPrint 配置成功！')"
```

如果看到 "WeasyPrint 配置成功！"，说明配置正确。

或者运行测试脚本：

```powershell
python run_sample.py
```

如果 PDF 生成成功，说明配置完成。

---

## 📝 项目中的自动配置

项目已经在 `src/exporters/pdf_exporter.py` 中实现了自动配置功能，它会：

1. 自动搜索常见的 GTK+ 安装路径
2. 检查 PATH 环境变量中的目录
3. 检查 `GTK_BIN_PATH` 环境变量
4. 自动添加到 DLL 搜索路径

如果自动配置失败，请按照上述方案手动配置。

---

## 🔍 常见问题

### Q1: 安装 GTK3-Runtime 后仍然报错？

**A**: 可能需要：
1. 重启命令行窗口或 IDE
2. 检查 PATH 环境变量是否正确添加
3. 确认 GTK+ bin 目录中是否存在 `libgobject-2.0-0.dll` 文件

### Q2: 不想安装 GTK3-Runtime，有其他方案吗？

**A**: 可以考虑使用其他 PDF 生成库：
- `reportlab` - 纯 Python 实现，不需要外部依赖
- `pdfkit` - 需要安装 wkhtmltopdf
- `fpdf` - 轻量级 PDF 库

但需要修改项目代码来替换 WeasyPrint。

### Q3: 如何检查 GTK+ 是否已安装？

**A**: 运行以下 Python 代码：

```python
from pathlib import Path

gtk_paths = [
    r"C:\GTK\bin",
    r"C:\Program Files\GTK3-Runtime Win64\bin",
    r"C:\Program Files (x86)\GTK3-Runtime Win64\bin",
]

for gtk_path in gtk_paths:
    path_obj = Path(gtk_path)
    if path_obj.exists():
        dll_file = path_obj / "libgobject-2.0-0.dll"
        if dll_file.exists():
            print(f"找到 GTK+ 目录: {gtk_path}")
            print(f"找到 DLL 文件: {dll_file}")
            break
else:
    print("未找到 GTK+ 安装")
```

---

## 📚 参考链接

- [WeasyPrint 官方文档](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html#installation)
- [GTK3-Runtime 安装器](https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer)
- [GTK 官方文档](https://www.gtk.org/docs/installations/windows/)
- [项目 WeasyPrint 配置指南](WEASYPRINT_WINDOWS_SETUP.md)

---

## 🎯 快速配置步骤总结

1. **下载并安装 GTK3-Runtime**
   - 地址：https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer

2. **添加到系统 PATH**
   - 右键"此电脑" → "属性" → "高级系统设置" → "环境变量"
   - 在 Path 中添加：`C:\Program Files\GTK3-Runtime Win64\bin`

3. **重启命令行窗口或 IDE**

4. **验证配置**
   ```powershell
   python configure_weasyprint.py
   ```

5. **测试 PDF 生成**
   ```powershell
   python run_sample.py
   ```

---

**提示**：如果只想生成 Word 和 HTML 文档，可以不配置 PDF 环境。Word 和 HTML 文档生成不需要任何额外配置。

