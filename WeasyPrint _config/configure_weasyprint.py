"""
WeasyPrint 配置工具
帮助配置 weasyprint 在 Windows 上的 GTK+ 库路径
"""
import os
import sys
from pathlib import Path

def configure_weasyprint(gtk_bin_path=None):
    """
    配置 WeasyPrint 的 GTK+ 库路径
    
    Args:
        gtk_bin_path: GTK+ bin 目录路径（可选，如果不提供则自动搜索）
    
    Returns:
        (success: bool, path: str, message: str)
    """
    if gtk_bin_path:
        # 使用用户提供的路径
        path_obj = Path(gtk_bin_path)
        if not path_obj.exists():
            return False, None, f"路径不存在: {gtk_bin_path}"
        
        dll_file = path_obj / "libgobject-2.0-0.dll"
        if not dll_file.exists():
            return False, None, f"路径中未找到 libgobject-2.0-0.dll: {gtk_bin_path}"
        
        try:
            os.add_dll_directory(str(path_obj))
            return True, str(path_obj), f"成功配置: {gtk_bin_path}"
        except Exception as e:
            return False, None, f"配置失败: {e}"
    
    # 自动搜索
    gtk_paths = [
        r"C:\GTK\bin",
        r"C:\Program Files\GTK3-Runtime Win64\bin",
        r"C:\Program Files (x86)\GTK3-Runtime Win64\bin",
        r"C:\msys64\mingw64\bin",
        r"C:\tools\gtk\bin",
    ]
    
    # 检查环境变量
    env_path = os.environ.get('GTK_BIN_PATH', '')
    if env_path:
        gtk_paths.insert(0, env_path)
    
    # 检查 PATH 中的目录
    path_dirs = os.environ.get('PATH', '').split(os.pathsep)
    for path_dir in path_dirs:
        if path_dir and Path(path_dir).exists():
            dll_file = Path(path_dir) / "libgobject-2.0-0.dll"
            if dll_file.exists() and path_dir not in gtk_paths:
                gtk_paths.append(path_dir)
    
    # 尝试每个路径
    for gtk_path in gtk_paths:
        if not gtk_path:
            continue
        path_obj = Path(gtk_path)
        if path_obj.exists():
            dll_file = path_obj / "libgobject-2.0-0.dll"
            if dll_file.exists():
                try:
                    os.add_dll_directory(str(path_obj))
                    return True, str(path_obj), f"自动找到并配置: {gtk_path}"
                except Exception as e:
                    continue
    
    return False, None, "未找到 GTK+ 库，请手动指定路径"


def test_weasyprint():
    """测试 weasyprint 是否可用"""
    try:
        from weasyprint import HTML
        html_content = '<h1>Test</h1>'
        HTML(string=html_content)
        return True, "WeasyPrint 配置成功！"
    except Exception as e:
        return False, f"WeasyPrint 测试失败: {e}"


if __name__ == "__main__":
    print("=" * 60)
    print("WeasyPrint 配置工具")
    print("=" * 60)
    
    # 如果提供了命令行参数，使用该路径
    if len(sys.argv) > 1:
        gtk_path = sys.argv[1]
        print(f"\n使用指定路径: {gtk_path}")
        success, path, message = configure_weasyprint(gtk_path)
    else:
        print("\n自动搜索 GTK+ 库...")
        success, path, message = configure_weasyprint()
    
    print(f"\n{message}")
    
    if success:
        print(f"\n配置的路径: {path}")
        print("\n测试 WeasyPrint...")
        test_success, test_msg = test_weasyprint()
        print(test_msg)
        
        if test_success:
            print("\n" + "=" * 60)
            print("配置成功！")
            print("=" * 60)
            print(f"\n建议：将以下路径添加到系统 PATH 环境变量（永久配置）:")
            print(f"  {path}")
            print("\n或者设置环境变量:")
            print(f"  $env:GTK_BIN_PATH = \"{path}\"")
        else:
            print("\n配置路径成功，但 WeasyPrint 仍有问题，请检查其他依赖。")
    else:
        print("\n" + "=" * 60)
        print("配置失败")
        print("=" * 60)
        print("\n请提供 GTK+ bin 目录路径:")
        print("  python configure_weasyprint.py \"C:\\Program Files\\GTK3-Runtime Win64\\bin\"")
        print("\n或者安装 GTK3-Runtime:")
        print("  https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer")




