"""
PDF 导出器
使用 weasyprint 将 HTML 转换为 PDF
"""
import os
from pathlib import Path
from typing import Optional

def configure_weasyprint_dll():
    """
    配置 WeasyPrint 的 DLL 路径
    自动搜索常见的 GTK+ 安装位置
    """
    # 常见的 GTK+ 安装路径
    gtk_paths = [
        r"C:\GTK\bin",
        r"C:\Program Files\GTK3-Runtime Win64\bin",
        r"C:\Program Files (x86)\GTK3-Runtime Win64\bin",
        r"C:\msys64\mingw64\bin",
        r"C:\msys64\usr\bin",
        r"C:\tools\gtk\bin",
        # 用户自定义路径（可以通过环境变量设置）
        os.environ.get('GTK_BIN_PATH', ''),
    ]
    
    # 检查 PATH 环境变量中的目录
    path_dirs = os.environ.get('PATH', '').split(os.pathsep)
    for path_dir in path_dirs:
        if path_dir and Path(path_dir).exists():
            # 检查是否包含 GTK DLL
            dll_file = Path(path_dir) / "libgobject-2.0-0.dll"
            if dll_file.exists() and path_dir not in gtk_paths:
                gtk_paths.append(path_dir)
    
    # 尝试添加找到的路径
    for gtk_path in gtk_paths:
        if not gtk_path:
            continue
        path_obj = Path(gtk_path)
        if path_obj.exists():
            dll_file = path_obj / "libgobject-2.0-0.dll"
            if dll_file.exists():
                try:
                    os.add_dll_directory(str(path_obj))
                    return True, str(path_obj)
                except Exception:
                    pass
    
    return False, None

# 尝试配置 WeasyPrint
_gtk_configured, _gtk_path = configure_weasyprint_dll()

try:
    from weasyprint import HTML
    WEASYPRINT_AVAILABLE = True
    WEASYPRINT_HTML = HTML  # 保存 HTML 类，以便后续使用
    if _gtk_configured:
        WEASYPRINT_CONFIGURED = True
        WEASYPRINT_GTK_PATH = _gtk_path
    else:
        WEASYPRINT_CONFIGURED = False
        WEASYPRINT_GTK_PATH = None
except (ImportError, OSError) as e:
    WEASYPRINT_AVAILABLE = False
    WEASYPRINT_HTML = None  # 设置为 None，避免后续使用时出错
    WEASYPRINT_ERROR = str(e)
    WEASYPRINT_CONFIGURED = False
    WEASYPRINT_GTK_PATH = None

from .html_exporter import HTMLExporter
from ..models.data_models import DataStructure


class PDFExporter(HTMLExporter):
    """
    PDF 文档导出器
    通过 HTML 作为中间格式，使用 weasyprint 转换为 PDF
    """
    
    def __init__(self):
        """初始化 PDF 导出器"""
        super().__init__()
    
    def export(
        self,
        template_path: Optional[Path],
        data: DataStructure,
        output_path: Path
    ) -> Path:
        """
        导出 PDF 文档
        
        Args:
            template_path: HTML 模板文件路径（PDF 模板实际是 HTML），如果为 None 则使用默认模板
            data: 标准化的数据结构
            output_path: 输出文件路径（.pdf）
        
        Returns:
            生成的文档路径
        
        Raises:
            RuntimeError: 如果 weasyprint 不可用
        """
        # 重新检查 weasyprint 是否可用（运行时检查，因为导入时可能成功但运行时失败）
        if not WEASYPRINT_AVAILABLE or WEASYPRINT_HTML is None:
            # 尝试再次导入以获取最新错误信息
            error_detail = ''
            try:
                from weasyprint import HTML
                # 如果导入成功，更新全局变量（使用 globals() 更新模块级变量）
                globals()['WEASYPRINT_AVAILABLE'] = True
                globals()['WEASYPRINT_HTML'] = HTML
                # 导入成功，继续执行（不抛出异常）
            except Exception as e:
                # 导入失败，获取错误详情
                error_detail = f"{type(e).__name__}: {str(e)}"
                
                error_msg = f"weasyprint 不可用"
                if error_detail:
                    error_msg += f": {error_detail}"
            
            # 提供更详细的错误信息和解决方案
            solution = (
                "在 Windows 上，weasyprint 需要 GTK+ 运行时库。\n"
                "\n解决方案：\n"
                "1. 安装 GTK3-Runtime for Windows\n"
                "   下载地址: https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer\n"
                "\n2. 配置环境变量（选择其一）：\n"
                "   a) 将 GTK+ bin 目录添加到系统 PATH 环境变量\n"
                "   b) 设置环境变量 GTK_BIN_PATH 指向 GTK+ bin 目录\n"
                "   c) 在代码中手动配置（见下方示例）\n"
                "\n3. 手动配置示例：\n"
                "   import os\n"
                "   os.add_dll_directory(r'C:\\Program Files\\GTK3-Runtime Win64\\bin')\n"
                "   from weasyprint import HTML\n"
            )
            
            if 'WEASYPRINT_GTK_PATH' in globals() and WEASYPRINT_GTK_PATH:
                solution += f"\n提示：检测到 GTK+ 路径但配置失败: {WEASYPRINT_GTK_PATH}\n"
            
            # 检查是否已安装 weasyprint 包
            try:
                import pkg_resources
                weasyprint_version = pkg_resources.get_distribution('weasyprint').version
                solution += f"\n提示：检测到 weasyprint 包已安装（版本: {weasyprint_version}），但导入失败。\n"
                solution += "这通常是因为缺少 GTK+ 运行时库或 DLL 路径配置不正确。\n"
                solution += f"\n当前 Python 解释器: {__import__('sys').executable}\n"
            except:
                pass
            
            full_error_msg = f"{error_msg}\n\n{solution}"
            raise RuntimeError(full_error_msg)
        
        # 如果没有模板，使用默认模板生成器
        if template_path is None or not template_path.exists():
            from src.core.default_template_generator import DefaultTemplateGenerator
            html_content = DefaultTemplateGenerator.generate_html_template(data)
        else:
            # 先使用 HTML 导出器填充模板
            html_content = self.fill_template(template_path, data)
        
        # 将 HTML 转换为 PDF
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        # 使用 weasyprint 生成 PDF
        # 使用 WEASYPRINT_HTML 而不是直接使用 HTML，确保变量已定义
        if WEASYPRINT_HTML is None:
            raise RuntimeError("weasyprint HTML 类不可用，无法生成 PDF")
        
        WEASYPRINT_HTML(string=html_content).write_pdf(str(output_path))
        
        return output_path
    
    def fill_template(
        self,
        template_path: Path,
        data: DataStructure
    ) -> str:
        """
        填充 PDF 模板数据（实际是 HTML 模板）
        
        Args:
            template_path: HTML 模板文件路径
            data: 数据结构
        
        Returns:
            填充后的 HTML 内容（用于转换为 PDF）
        """
        # 调用父类方法
        return super().fill_template(template_path, data)

