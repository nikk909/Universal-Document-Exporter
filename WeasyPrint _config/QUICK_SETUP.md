# WeasyPrint 快速配置指南

## 如果您已经安装了 GTK+ 库

### 方法1：告诉程序您的 GTK+ 路径

运行配置工具并指定路径：

```bash
python configure_weasyprint.py "您的GTK+bin目录路径"
```

例如：
```bash
python configure_weasyprint.py "C:\Program Files\GTK3-Runtime Win64\bin"
```

### 方法2：设置环境变量（推荐，永久配置）

**PowerShell（当前会话）：**
```powershell
$env:GTK_BIN_PATH = "您的GTK+bin目录路径"
```

**系统环境变量（永久）：**
1. 右键"此电脑" → "属性" → "高级系统设置" → "环境变量"
2. 在"系统变量"中点击"新建"
3. 变量名：`GTK_BIN_PATH`
4. 变量值：您的 GTK+ bin 目录路径（例如：`C:\Program Files\GTK3-Runtime Win64\bin`）
5. 点击"确定"
6. **重启命令行窗口或 IDE**

### 方法3：添加到 PATH（永久配置）

1. 右键"此电脑" → "属性" → "高级系统设置" → "环境变量"
2. 在"系统变量"中找到 `Path`，点击"编辑"
3. 点击"新建"，添加您的 GTK+ bin 目录路径
4. 点击"确定"
5. **重启命令行窗口或 IDE**

## 检查您的 GTK+ 安装位置

运行检查脚本：

```bash
python check_gtk_libs.py
```

这个脚本会：
- 检查常见的安装位置
- 检查 PATH 环境变量
- 提供配置建议

## 验证配置

配置后，运行测试：

```bash
python -c "from weasyprint import HTML; print('配置成功！')"
```

或者运行完整测试：

```bash
python run_tests.py
```

## 常见问题

### Q: 我安装了 GTK+，但程序还是找不到？

A: 请确保：
1. GTK+ bin 目录包含 `libgobject-2.0-0.dll` 文件
2. 已将 bin 目录添加到 PATH 或设置了 GTK_BIN_PATH
3. **重启了命令行窗口或 IDE**（环境变量更改需要重启才能生效）

### Q: 如何找到我的 GTK+ 安装位置？

A: 
1. 搜索 `libgobject-2.0-0.dll` 文件
2. 找到后，该文件所在的目录就是 bin 目录
3. 使用该目录路径进行配置

### Q: 可以临时配置吗？

A: 可以，在 Python 代码中：

```python
import os
os.add_dll_directory(r"您的GTK+bin目录路径")
from weasyprint import HTML
```

## 如果还没有安装 GTK+

1. 下载 GTK3-Runtime for Windows：
   - https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer
   - 或访问：https://www.gtk.org/docs/installations/windows/

2. 安装后，按照上面的方法配置路径

3. 验证安装




