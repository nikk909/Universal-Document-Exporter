# WeasyPrint Windows 配置指南

## 问题说明

WeasyPrint 在 Windows 上需要 GTK+ 运行时库，即使已安装这些库，也需要正确配置环境变量才能让 Python 找到它们。

## 解决方案

### 方案1：设置环境变量（推荐）

1. **找到 GTK+ 安装目录**
   - 通常安装在：`C:\GTK` 或 `C:\Program Files\GTK` 或 `C:\msys64\mingw64\bin`
   - 或者您自己安装的位置

2. **设置系统环境变量**
   
   **方法A：通过系统设置**
   - 右键"此电脑" → "属性" → "高级系统设置" → "环境变量"
   - 在"系统变量"中找到 `Path`，点击"编辑"
   - 添加 GTK+ 的 `bin` 目录路径（例如：`C:\GTK\bin`）
   - 点击"确定"保存
   - **重要**：需要重启命令行窗口或 IDE 才能生效

   **方法B：通过 PowerShell（临时）**
   ```powershell
   $env:Path += ";C:\GTK\bin"  # 替换为您的 GTK+ bin 目录路径
   ```

   **方法C：通过 Python 代码（程序内设置）**
   在导入 weasyprint 之前设置：
   ```python
   import os
   os.add_dll_directory(r"C:\GTK\bin")  # 替换为您的 GTK+ bin 目录路径
   from weasyprint import HTML
   ```

### 方案2：使用 GTK+ 安装器

如果还没有安装 GTK+，可以：

1. **下载 GTK+ for Windows**
   - 访问：https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer
   - 或：https://www.gtk.org/docs/installations/windows/
   - 下载并安装 GTK+ 运行时环境

2. **安装后添加到 PATH**
   - 默认安装路径通常是：`C:\Program Files\GTK3-Runtime Win64\bin`
   - 按照方案1的方法添加到 PATH

### 方案3：在代码中动态配置（临时方案）

创建一个配置文件，在导入 weasyprint 之前设置路径：

```python
# weasyprint_config.py
import os
import sys
from pathlib import Path

# 常见的 GTK+ 安装路径
gtk_paths = [
    r"C:\GTK\bin",
    r"C:\Program Files\GTK3-Runtime Win64\bin",
    r"C:\msys64\mingw64\bin",
    r"C:\Program Files (x86)\GTK3-Runtime Win64\bin",
]

# 尝试添加 DLL 目录
for gtk_path in gtk_paths:
    if Path(gtk_path).exists():
        try:
            os.add_dll_directory(gtk_path)
            print(f"Added GTK+ path: {gtk_path}")
            break
        except Exception as e:
            print(f"Failed to add {gtk_path}: {e}")
```

然后在导入 weasyprint 之前：
```python
import weasyprint_config  # 先配置
from weasyprint import HTML  # 再导入
```

## 验证配置

运行以下命令验证：

```python
python -c "import weasyprint; from weasyprint import HTML; print('WeasyPrint configured successfully!')"
```

## 检查需要的 DLL 文件

WeasyPrint 需要以下 DLL 文件（在 GTK+ bin 目录中）：
- `libgobject-2.0-0.dll`
- `libpango-1.0-0.dll`
- `libcairo-2.dll`
- `libgdk_pixbuf-2.0-0.dll`
- `libpangoft2-1.0-0.dll`
- `libpangocairo-1.0-0.dll`
- 以及其他依赖的 DLL

## 快速检查脚本

运行以下脚本检查 GTK+ 库是否可访问：

```python
import os
import sys
from pathlib import Path
import ctypes.util

# 检查常见的 GTK+ 路径
gtk_paths = [
    r"C:\GTK\bin",
    r"C:\Program Files\GTK3-Runtime Win64\bin",
    r"C:\msys64\mingw64\bin",
]

print("检查 GTK+ 库...")
for gtk_path in gtk_paths:
    path_obj = Path(gtk_path)
    if path_obj.exists():
        print(f"\n找到 GTK+ 目录: {gtk_path}")
        dll_file = path_obj / "libgobject-2.0-0.dll"
        if dll_file.exists():
            print(f"  ✓ 找到 libgobject-2.0-0.dll")
        else:
            print(f"  ✗ 未找到 libgobject-2.0-0.dll")
        
        # 尝试添加到 DLL 搜索路径
        try:
            os.add_dll_directory(str(path_obj))
            print(f"  ✓ 已添加到 DLL 搜索路径")
        except Exception as e:
            print(f"  ✗ 添加失败: {e}")
    else:
        print(f"未找到: {gtk_path}")

# 尝试查找库
print("\n尝试查找 libgobject-2.0-0...")
lib_path = ctypes.util.find_library("libgobject-2.0-0")
if lib_path:
    print(f"  ✓ 找到: {lib_path}")
else:
    print(f"  ✗ 未找到（需要添加到 PATH 或使用 os.add_dll_directory）")
```

## 推荐配置方法

对于您的项目，我建议在 `src/exporters/pdf_exporter.py` 中添加自动配置：

```python
import os
from pathlib import Path

# 自动配置 GTK+ 路径
def configure_weasyprint():
    """配置 WeasyPrint 的 DLL 路径"""
    gtk_paths = [
        r"C:\GTK\bin",
        r"C:\Program Files\GTK3-Runtime Win64\bin",
        r"C:\msys64\mingw64\bin",
    ]
    
    for gtk_path in gtk_paths:
        if Path(gtk_path).exists():
            try:
                os.add_dll_directory(gtk_path)
                return True
            except:
                pass
    return False

# 在导入 weasyprint 之前配置
configure_weasyprint()

try:
    from weasyprint import HTML
    WEASYPRINT_AVAILABLE = True
except (ImportError, OSError) as e:
    WEASYPRINT_AVAILABLE = False
    WEASYPRINT_ERROR = str(e)
```




