"""
主入口文件

提供命令行接口，协调各个模块完成批量处理任务。
"""
import sys
import argparse
from pathlib import Path

from config import Config
from src.api_client import AnthropicAPIClient
from src.file_handler import FileHandler
from src.task_processor import TaskProcessor
from src.models import TaskResult


def print_progress(task_id: str, status: str) -> None:
    """打印处理进度"""
    print(f"[{task_id}] 状态: {status}")


def create_progress_callback(verbose: bool = True):
    """创建进度回调函数"""
    if not verbose:
        return None
    
    def callback(task, result: TaskResult):
        print_progress(task.id, result.status)
    
    return callback


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="Claude API 批量处理工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:
  python main.py
  python main.py --input custom_input.jsonl --output custom_output.jsonl
  python main.py --model claude-3-opus-20240229 --temperature 0.2
  python main.py --stream
        """
    )
    
    # 文件参数
    parser.add_argument(
        "--input", "-i",
        type=str,
        default=None,
        help=f"输入文件路径（默认: {Config.DEFAULT_INPUT_FILE}）"
    )
    parser.add_argument(
        "--output", "-o",
        type=str,
        default=None,
        help=f"输出文件路径（默认: {Config.DEFAULT_OUTPUT_FILE}）"
    )
    
    # API 参数（从环境变量读取默认值）
    parser.add_argument(
        "--model", "-m",
        type=str,
        default=None,  # 将在后面从 Config 获取
        help=f"模型名称（默认: 从环境变量或 {Config.DEFAULT_MODEL}）"
    )
    parser.add_argument(
        "--max-tokens",
        type=int,
        default=None,  # 将在后面从 Config 获取
        help=f"最大输出 token 数（默认: 从环境变量或 {Config.DEFAULT_MAX_TOKENS}）"
    )
    parser.add_argument(
        "--temperature", "-t",
        type=float,
        default=None,  # 将在后面从 Config 获取
        help=f"温度参数（默认: 从环境变量或 {Config.DEFAULT_TEMPERATURE}）"
    )
    parser.add_argument(
        "--system-prompt",
        type=str,
        default=None,
        help="自定义系统提示词（默认: 从环境变量或使用内置提示词）"
    )
    
    # 处理选项
    parser.add_argument(
        "--stream",
        action="store_true",
        help="使用流式处理模式（边处理边写入，节省内存）"
    )
    parser.add_argument(
        "--quiet", "-q",
        action="store_true",
        help="静默模式，不显示进度信息"
    )
    
    args = parser.parse_args()
    
    # 获取文件路径
    input_file = Config.get_input_file(args.input)
    output_file = Config.get_output_file(args.output)
    
    # 从环境变量或默认值获取配置（如果命令行未指定）
    model = args.model or Config.get_model()
    max_tokens = args.max_tokens or Config.get_max_tokens()
    temperature = args.temperature if args.temperature is not None else Config.get_temperature()
    system_prompt = args.system_prompt or Config.get_system_prompt()
    
    # 检查输入文件是否存在
    if not Path(input_file).exists():
        print(f"错误：输入文件 {input_file} 未找到。")
        print("请创建 JSON Lines 文件，格式示例：")
        print('{"id": "Lit_001", "text": "文本内容", "task_type": "提取核心理论"}')
        sys.exit(1)
    
    try:
        # 初始化组件
        base_url = Config.get_base_url()
        api_client = AnthropicAPIClient(
            api_key=Config.get_api_key(),
            model=model,
            system_prompt=system_prompt,
            max_tokens=max_tokens,
            temperature=temperature,
            base_url=base_url
        )
        
        file_handler = FileHandler(encoding=Config.DEFAULT_ENCODING)
        
        progress_callback = create_progress_callback(not args.quiet)
        
        processor = TaskProcessor(
            api_client=api_client,
            file_handler=file_handler,
            progress_callback=progress_callback
        )
        
        # 显示配置信息
        if not args.quiet:
            print(f"输入文件: {input_file}")
            print(f"输出文件: {output_file}")
            print(f"API 端点: {base_url}")
            print(f"模型: {model}")
            print(f"温度: {temperature}")
            print(f"最大 tokens: {max_tokens}")
            print(f"处理模式: {'流式' if args.stream else '批量'}")
            print("-" * 50)
        
        # 执行批量处理
        results = processor.process_batch(
            input_file=input_file,
            output_file=output_file,
            stream_mode=args.stream
        )
        
        # 统计结果
        success_count = sum(1 for r in results if r.status == "Success")
        failed_count = sum(1 for r in results if r.status == "Failed")
        error_count = sum(1 for r in results if r.status == "Error")
        
        # 显示总结
        if not args.quiet:
            print("-" * 50)
            print(f"\n处理完成！")
            print(f"总任务数: {len(results)}")
            print(f"成功: {success_count}")
            print(f"失败: {failed_count}")
            print(f"错误: {error_count}")
            print(f"结果已保存到: {output_file}")
    
    except ValueError as e:
        print(f"配置错误: {e}")
        sys.exit(1)
    except FileNotFoundError as e:
        print(f"文件错误: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n处理已中断。")
        sys.exit(1)
    except Exception as e:
        print(f"发生错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()

