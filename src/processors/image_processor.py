"""
图片处理器
处理图片的插入，支持 Base64 和本地路径
"""
import base64
from pathlib import Path
from typing import Union, Optional, Any
from docx.shared import Inches
from PIL import Image
import io


class ImageProcessor:
    """
    图片处理器
    负责处理图片的插入，支持 Base64 编码和本地文件路径
    """
    
    def __init__(self):
        """初始化图片处理器"""
        pass
    
    def load_image(self, image_source: Union[str, Path]) -> bytes:
        """
        加载图片数据
        支持 Base64 字符串或本地文件路径
        
        Args:
            image_source: 图片源，可以是：
                - Base64 字符串（以 'data:image' 开头或纯 Base64）
                - 本地文件路径
        
        Returns:
            图片的字节数据
        
        Raises:
            FileNotFoundError: 如果文件不存在
            ValueError: 如果格式不支持
        """
        # 如果是 Base64 字符串
        if isinstance(image_source, str):
            # 检查是否是 data URI 格式
            if image_source.startswith('data:image'):
                # 提取 Base64 部分
                base64_str = image_source.split(',')[1]
                return base64.b64decode(base64_str)
            elif image_source.startswith('base64:'):
                # 支持 base64: 前缀格式
                base64_str = image_source[7:]  # 去掉 'base64:' 前缀
                return base64.b64decode(base64_str)
            elif image_source.startswith('base64,'):
                # 支持 base64, 前缀格式（逗号分隔）
                base64_str = image_source[7:]  # 去掉 'base64,' 前缀
                return base64.b64decode(base64_str)
            elif self._is_base64(image_source):
                # 纯 Base64 字符串
                return base64.b64decode(image_source)
            else:
                # 作为文件路径处理
                # 处理以 / 开头的路径（去掉开头的 /）
                if isinstance(image_source, str) and image_source.startswith('/'):
                    image_source = image_source[1:]
                image_source = Path(image_source)
        
        # 如果是路径，读取文件
        image_path = Path(image_source)
        
        # 如果路径不存在，尝试相对于当前工作目录
        if not image_path.exists():
                # 尝试相对于当前工作目录
                alt_path = Path.cwd() / image_path
                if alt_path.exists():
                    image_path = alt_path
                else:
                    # 尝试相对于项目根目录
                    project_root = Path.cwd()
                    alt_path = project_root / image_path
                    if alt_path.exists():
                        image_path = alt_path
                    else:
                        # 尝试从根目录查找（如果路径以 image/ 开头）
                        if str(image_path).startswith('image'):
                            root_path = Path.cwd() / image_path
                            if root_path.exists():
                                image_path = root_path
                            else:
                                raise FileNotFoundError(f"图片文件不存在: {image_source} (已尝试: {image_path}, {Path.cwd() / image_source})")
                        else:
                            raise FileNotFoundError(f"图片文件不存在: {image_source} (已尝试: {image_path}, {Path.cwd() / image_source})")
        
        return image_path.read_bytes()
    
    def get_image_size(self, image_data: bytes) -> tuple:
        """
        获取图片尺寸
        
        Args:
            image_data: 图片字节数据
        
        Returns:
            (width, height) 元组
        """
        try:
            image = Image.open(io.BytesIO(image_data))
            return image.size
        except Exception as e:
            print(f"获取图片尺寸失败: {e}")
            return (0, 0)
    
    def process_for_word(
        self,
        doc: Any,  # Document from python-docx
        placeholder: str,
        image_source: Union[str, Path],
        width: Optional[float] = None,
        height: Optional[float] = None
    ) -> bool:
        """
        为 Word 文档处理图片
        查找占位符 {{image:name}}，替换为图片
        
        Args:
            doc: Word 文档对象
            placeholder: 占位符名称
            image_source: 图片源（Base64 或路径）
            width: 图片宽度（英寸，可选）
            height: 图片高度（英寸，可选）
        
        Returns:
            是否成功处理
        """
        try:
            # 加载图片数据
            image_data = self.load_image(image_source)
            
            # 如果指定了尺寸，使用指定尺寸；否则保持原始比例
            if width is None and height is None:
                # 获取原始尺寸，转换为英寸（假设 96 DPI）
                img_size = self.get_image_size(image_data)
                width = Inches(img_size[0] / 96) if img_size[0] > 0 else Inches(4)
            
            # 查找占位符段落
            for paragraph in doc.paragraphs:
                if f"{{{{image:{placeholder}}}}}" in paragraph.text:
                    # 清除占位符文本
                    paragraph.clear()
                    
                    # 添加图片
                    run = paragraph.add_run()
                    
                    # 将图片数据写入临时文件（python-docx 需要文件路径）
                    temp_path = Path.cwd() / f"temp_image_{placeholder}.png"
                    temp_path.write_bytes(image_data)
                    
                    try:
                        if width and height:
                            run.add_picture(str(temp_path), width=Inches(width), height=Inches(height))
                        elif width:
                            run.add_picture(str(temp_path), width=Inches(width))
                        elif height:
                            run.add_picture(str(temp_path), height=Inches(height))
                        else:
                            run.add_picture(str(temp_path), width=Inches(4))
                    finally:
                        # 删除临时文件
                        if temp_path.exists():
                            temp_path.unlink()
                    
                    return True
            
            return False
        except Exception as e:
            print(f"处理图片时出错: {e}")
            return False
    
    def process_for_html(
        self,
        template_content: str,
        placeholder: str,
        image_source: Union[str, Path]
    ) -> str:
        """
        为 HTML/PDF 模板处理图片
        将占位符替换为图片标签
        
        Args:
            template_content: HTML 模板内容
            placeholder: 占位符名称
            image_source: 图片源（Base64 或路径）
        
        Returns:
            处理后的 HTML 内容
        """
        try:
            # 加载图片数据
            image_data = self.load_image(image_source)
            
            # 转换为 Base64
            base64_str = base64.b64encode(image_data).decode('utf-8')
            
            # 检测图片格式（简单检测，默认 PNG）
            img_format = 'png'
            if isinstance(image_source, Path):
                ext = image_source.suffix.lower()
                if ext in ['.jpg', '.jpeg']:
                    img_format = 'jpeg'
                elif ext == '.gif':
                    img_format = 'gif'
            
            # 生成图片标签
            img_tag = f'<img src="data:image/{img_format};base64,{base64_str}" alt="{placeholder}" style="max-width: 100%; height: auto;" />'
            
            # 替换占位符
            return template_content.replace(f"{{{{image:{placeholder}}}}}", img_tag)
        except Exception as e:
            print(f"处理图片时出错: {e}")
            return template_content.replace(f"{{{{image:{placeholder}}}}}", "")
    
    def _is_base64(self, s: str) -> bool:
        """
        检查字符串是否是 Base64 编码
        
        Args:
            s: 待检查的字符串
        
        Returns:
            是否是 Base64 编码
        """
        try:
            # 尝试解码
            base64.b64decode(s, validate=True)
            return True
        except Exception:
            return False

