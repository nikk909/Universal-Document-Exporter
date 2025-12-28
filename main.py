"""
主入口文件
提供命令行接口和示例用法
支持灵活的参数配置和多种使用场景
"""
import argparse
import sys
from pathlib import Path
from typing import List, Optional, Union, Dict, Any
from src.core.exporter import DocumentExporter


def parse_arguments():
    """
    解析命令行参数
    
    Returns:
        argparse.Namespace: 解析后的参数对象
    """
    parser = argparse.ArgumentParser(
        description='通用文档导出工具 - 支持将结构化数据（JSON/CSV）转化为文档格式（Word/PDF/HTML）',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:
  # 使用输入文件和模板生成 Word 文档（模板文件路径）
  python main.py -i data.json -t template.docx -f word
  
  # 使用输入文件和已注册的模板名称生成 Word 文档
  python main.py -i data.json -t my_template -f word
  
  # 使用输入文件和默认模板生成所有格式
  python main.py -i data.csv
  
  # 使用字典数据（通过示例数据）和模板生成 PDF
  python main.py -t my_template -f pdf --use-sample
  
  # 批量生成多种格式
  python main.py -i data.json -t my_template -f word pdf html
  
  # 上传模板
  python main.py --upload-template template.docx -t my_template --change-log "初始版本"
  
  # 使用自定义输出目录
  python main.py -i data.json -o ./my_output
        """
    )
    
    # 输入数据相关
    input_group = parser.add_argument_group('输入选项')
    input_group.add_argument(
        '-i', '--input',
        type=str,
        help='输入数据文件路径（JSON 或 CSV 格式）'
    )
    input_group.add_argument(
        '--use-sample',
        action='store_true',
        help='使用示例数据（当未指定输入文件时）'
    )
    
    # 模板相关
    template_group = parser.add_argument_group('模板选项')
    template_group.add_argument(
        '-t', '--template',
        type=str,
        help='模板名称（已上传到模板管理器的模板），或模板文件路径'
    )
    template_group.add_argument(
        '--template-version',
        type=int,
        help='模板版本号（仅在使用模板名称时有效，默认使用最新版本）'
    )
    template_group.add_argument(
        '--upload-template',
        type=str,
        help='上传模板文件路径（用于注册模板到模板管理器）'
    )
    template_group.add_argument(
        '--change-log',
        type=str,
        default='',
        help='模板变更日志（仅在上传模板时使用）'
    )
    template_group.add_argument(
        '--format-type',
        type=str,
        choices=['word', 'html', 'pdf'],
        help='上传模板的格式类型（仅在上传模板时使用，默认自动检测）'
    )
    
    # 输出相关
    output_group = parser.add_argument_group('输出选项')
    output_group.add_argument(
        '-f', '--format',
        nargs='+',
        choices=['word', 'pdf', 'html'],
        default=['word', 'pdf', 'html'],
        help='输出格式（可指定多个，默认：word pdf html）'
    )
    output_group.add_argument(
        '-o', '--output-dir',
        type=str,
        help='输出目录路径（默认：templateFile/output/result）'
    )
    output_group.add_argument(
        '--password',
        type=str,
        help='文档密码（用于加密 PDF/Word 文档）'
    )
    
    # 其他选项
    other_group = parser.add_argument_group('其他选项')
    other_group.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='显示详细输出'
    )
    other_group.add_argument(
        '--list-templates',
        action='store_true',
        help='列出所有已注册的模板'
    )
    
    return parser.parse_args()


def get_sample_data() -> Dict[str, Any]:
    """
    获取示例数据（当用户未指定输入文件时使用）
    
    Returns:
        dict: 示例数据字典
    """
    return {
        "title": "示例文档",
        "content": "这是一个使用示例数据生成的文档。\n您可以提供 JSON 或 CSV 文件来生成自己的文档。",
        "tables": {
            "示例表格": [
                {"姓名": "张三", "年龄": 25, "城市": "北京", "部门": "技术部"},
                {"姓名": "李四", "年龄": 30, "城市": "上海", "部门": "销售部"},
                {"姓名": "王五", "年龄": 28, "城市": "广州", "部门": "市场部"}
            ]
        },
        "charts": {
            "sales": {
                "type": "line",
                "data": [
                    {"x": "1月", "y": 100},
                    {"x": "2月", "y": 200},
                    {"x": "3月", "y": 150},
                    {"x": "4月", "y": 300}
                ]
            }
        },
        "images": {}
    }
    

def validate_input_file(file_path: str) -> Path:
    """
    验证输入文件是否存在且格式正确
    
    Args:
        file_path: 文件路径
        
    Returns:
        Path: 验证后的文件路径
        
    Raises:
        FileNotFoundError: 文件不存在
        ValueError: 文件格式不支持
    """
    path = Path(file_path)
    
    if not path.exists():
        raise FileNotFoundError(f"输入文件不存在: {file_path}")
    
    if not path.is_file():
        raise ValueError(f"输入路径不是文件: {file_path}")
    
    suffix = path.suffix.lower()
    if suffix not in ['.json', '.csv']:
        raise ValueError(f"不支持的输入文件格式: {suffix}（仅支持 .json 和 .csv）")
    
    return path


def validate_template_file(template_path: str) -> Path:
    """
    验证模板文件是否存在
    
    Args:
        template_path: 模板文件路径
        
    Returns:
        Path: 验证后的模板文件路径
        
    Raises:
        FileNotFoundError: 文件不存在
        ValueError: 文件格式不支持
    """
    path = Path(template_path)
    
    if not path.exists():
        raise FileNotFoundError(f"模板文件不存在: {template_path}")
    
    if not path.is_file():
        raise ValueError(f"模板路径不是文件: {template_path}")
    
    suffix = path.suffix.lower()
    supported_formats = {
        '.docx': 'word',
        '.html': 'html',
        '.htm': 'html'
    }
    
    if suffix not in supported_formats:
        raise ValueError(
            f"不支持的模板文件格式: {suffix}（支持: .docx, .html, .htm）\n"
            f"注意：PDF 模板实际上是 HTML 文件，应使用 .html 扩展名"
        )
    
    return path


def is_template_path(template: str) -> bool:
    """
    判断给定的模板参数是文件路径还是模板名称
    
    Args:
        template: 模板参数（可能是路径或名称）
        
    Returns:
        bool: True 表示是文件路径，False 表示是模板名称
    """
    path = Path(template)
    # 如果包含路径分隔符或文件扩展名，认为是路径
    return '/' in str(template) or '\\' in str(template) or path.suffix != ''


def list_templates(exporter: DocumentExporter):
    """
    列出所有已注册的模板
    
    Args:
        exporter: DocumentExporter 实例
    """
    try:
        # 尝试从模板管理器获取模板列表
        # 注意：这需要 TemplateManager 提供列出模板的方法
        print("=" * 60)
        print("已注册的模板列表")
        print("=" * 60)
        print("\n注意：模板列表功能需要查看模板元数据文件")
        print("模板存储目录:", exporter.template_manager.template_dir)
        print("\n您可以使用以下命令查看模板元数据文件:")
        print(f"  {exporter.template_manager.template_dir}/metadata/")
    except Exception as e:
        print(f"获取模板列表时出错: {e}")


def upload_template(
    exporter: DocumentExporter,
    template_file: str,
    template_name: str,
    change_log: str,
    format_type: Optional[str] = None
):
    """
    上传模板到模板管理器
    
    Args:
        exporter: DocumentExporter 实例
        template_file: 模板文件路径
        template_name: 模板名称
        change_log: 变更日志
        format_type: 格式类型（可选，默认自动检测）
    """
    try:
        template_path = validate_template_file(template_file)
    
        print(f"上传模板: {template_path}")
        print(f"模板名称: {template_name}")
        print(f"变更日志: {change_log or '(无)'}")
        
        result = exporter.upload_template(
            template_file=template_path,
            template_name=template_name,
            change_log=change_log,
            format_type=format_type
        )
        
        print(f"\n[OK] 模板上传成功!")
        print(f"  版本: {result.get('version', 'N/A')}")
        print(f"  文件路径: {result.get('file_path', 'N/A')}")
        
    except Exception as e:
        print(f"\n[FAIL] 模板上传失败: {e}")
        sys.exit(1)


def export_documents(
    exporter: DocumentExporter,
    data: Union[Dict[str, Any], Path],
    template_name: Optional[str],
    formats: List[str],
    output_dir: Optional[Path] = None,
    template_version: Optional[int] = None,
    password: Optional[str] = None,
    verbose: bool = False
):
    """
    生成文档
    
    Args:
        exporter: DocumentExporter 实例
        data: 输入数据（字典或文件路径）
        template_name: 模板名称（None 表示使用默认模板）
        formats: 输出格式列表
        output_dir: 输出目录（可选）
        template_version: 模板版本（可选）
        password: 文档密码（可选）
        verbose: 是否显示详细信息
    """
    results = {}
    total = len(formats)
    success_count = 0
    
    print("=" * 60)
    print("开始生成文档")
    print("=" * 60)
    
    if isinstance(data, Path):
        print(f"输入文件: {data}")
    else:
        print(f"输入数据: 字典数据（{len(data)} 个键）")
    
    if template_name:
        print(f"使用模板: {template_name}" + (f" (版本: {template_version})" if template_version else ""))
    else:
        print("使用模板: 默认模板（自动生成）")
    
    print(f"输出格式: {', '.join(formats)}")
    if output_dir:
        print(f"输出目录: {output_dir}")
    if password:
        print(f"文档加密: 是")
    
    print()
    
    for i, fmt in enumerate(formats, 1):
        try:
            print(f"[{i}/{total}] 正在生成 {fmt.upper()} 文档...", end=' ')
            
            result = exporter.export_document(
                data=data,
                template_name=template_name,
                output_format=fmt,
                template_version=template_version,
                output_dir=output_dir,
                password=password
            )
            
            results[fmt] = result
            
            if result.status == 'success':
                success_count += 1
                print("[OK] 成功")
                if verbose:
                    print(f"   文件: {result.result_file}")
                    print(f"   大小: {result.metadata.get('file_size_formatted', 'N/A')}")
                    print(f"   页数: {result.metadata.get('page_count', 'N/A')}")
                    print(f"   耗时: {result.metadata.get('generation_time', 0):.2f} 秒")
                    if result.metadata.get('style_reduction_score'):
                        print(f"   样式还原度: {result.metadata.get('style_reduction_score', 0):.2%}")
            else:
                print(f"[FAIL] 失败（状态: {result.status}）")
                if verbose and result.problems_file.exists():
                    problems = result.problems_file.read_text(encoding='utf-8')
                    print(f"   错误信息: {problems[:200]}")
                    
        except Exception as e:
            print(f"[ERROR] 错误: {e}")
            if verbose:
                import traceback
                traceback.print_exc()
    
    # 总结
    print("\n" + "=" * 60)
    print("生成结果总结")
    print("=" * 60)
    print(f"成功: {success_count}/{total}")
    
    if success_count > 0:
        print("\n生成的文件:")
        for fmt, result in results.items():
            if result.status == 'success':
                print(f"  {fmt.upper()}: {result.result_file}")
    
    if success_count < total:
        print(f"\n警告: {total - success_count} 个文档生成失败")
        print("请查看错误日志文件获取详细信息")


def main():
    """
    主函数
    """
    args = parse_arguments()
    
    # 初始化导出器
    try:
        exporter = DocumentExporter()
    except Exception as e:
        print(f"初始化导出器失败: {e}")
        sys.exit(1)
    
    # 处理列出模板的请求
    if args.list_templates:
        list_templates(exporter)
        return
    
    # 处理上传模板的请求
    if args.upload_template:
        if not args.template:
            print("错误: 上传模板时必须指定模板名称（使用 -t/--template）")
            sys.exit(1)
        upload_template(
            exporter=exporter,
            template_file=args.upload_template,
            template_name=args.template,
            change_log=args.change_log or "上传模板",
            format_type=args.format_type
        )
        return
    
    # 准备输入数据
    data = None
    if args.input:
        # 从文件读取数据
        try:
            data = validate_input_file(args.input)
        except (FileNotFoundError, ValueError) as e:
            print(f"错误: {e}")
            sys.exit(1)
    elif args.use_sample:
        # 使用示例数据
        data = get_sample_data()
        print("使用示例数据生成文档")
    else:
        # 默认使用示例数据
        print("未指定输入文件，使用示例数据生成文档")
        print("提示: 使用 -i/--input 指定输入文件，或 --use-sample 明确使用示例数据")
        data = get_sample_data()
    
    # 处理模板名称
    template_name = None
    template_version = None
    
    if args.template:
        if is_template_path(args.template):
            # 是文件路径，先上传模板
            try:
                template_path = validate_template_file(args.template)
                # 从文件名提取模板名称
                template_name = template_path.stem
                print(f"检测到模板文件路径，将上传模板: {template_name}")
                
                # 自动检测格式类型
                format_type = None
                suffix = template_path.suffix.lower()
                if suffix == '.docx':
                    format_type = 'word'
                elif suffix in ['.html', '.htm']:
                    # 需要判断是 HTML 还是 PDF 模板
                    # 默认作为 HTML 模板，如果用户指定了 --format-type 则使用指定的
                    format_type = args.format_type or 'html'
                
                upload_result = exporter.upload_template(
                    template_file=template_path,
                    template_name=template_name,
                    change_log=args.change_log or f"从文件 {template_path.name} 上传",
                    format_type=format_type
                )
                
                print(f"模板上传成功: {upload_result}")
                
            except Exception as e:
                print(f"错误: 处理模板文件时出错: {e}")
                sys.exit(1)
        else:
            # 是模板名称
            template_name = args.template
            template_version = args.template_version
    
    # 生成文档
    output_dir = Path(args.output_dir) if args.output_dir else None
    
    export_documents(
        exporter=exporter,
        data=data,
        template_name=template_name,
        formats=args.format,
        output_dir=output_dir,
        template_version=template_version,
        password=args.password,
        verbose=args.verbose
    )


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n用户中断操作")
        sys.exit(1)
    except Exception as e:
        print(f"\n发生未预期的错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
