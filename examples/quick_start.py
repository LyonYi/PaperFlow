"""
快速开始示例

最简单的使用方式，适合快速测试和了解基本功能。
"""
import os
import sys
from pathlib import Path

# 添加项目根目录到路径，以便导入模块
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from config import Config
from src.api_client import AnthropicAPIClient
from src.file_handler import FileHandler
from src.task_processor import TaskProcessor


def quick_start():
    """快速开始示例"""
    print("Claude API 批量处理 - 快速开始\n")
    
    # 1. 检查 API Key
    try:
        api_key = Config.get_api_key()
        print("✓ API Key 已设置")
    except ValueError as e:
        print(f"✗ 错误: {e}")
        print("\n请使用以下方式之一设置 API Key:")
        print("  1. 设置环境变量:")
        print("     Windows PowerShell: $env:ANTHROPIC_API_KEY='your_key'")
        print("     Linux/Mac: export ANTHROPIC_API_KEY='your_key'")
        print("  2. 创建 .env 文件（推荐）:")
        print("     复制 .env.example 为 .env，然后填入您的 API Key")
        print("     需要安装: pip install python-dotenv")
        return
    
    # 2. 检查输入文件
    input_file = project_root / "data" / "input_tasks.example.jsonl"
    if not input_file.exists():
        print(f"✗ 错误: 输入文件 {input_file} 不存在")
        print("\n请先创建输入文件，或运行: python examples/example.py 选择选项 7")
        return
    print(f"✓ 找到输入文件: {input_file}")
    input_file = str(input_file)
    
    # 3. 初始化组件（使用环境变量中的配置）
    print("\n正在初始化组件...")
    print(f"  模型: {Config.get_model()}")
    print(f"  温度: {Config.get_temperature()}")
    print(f"  最大 tokens: {Config.get_max_tokens()}")
    
    api_client = AnthropicAPIClient(
        api_key=api_key,
        model=Config.get_model(),
        system_prompt=Config.get_system_prompt(),
        max_tokens=Config.get_max_tokens(),
        temperature=Config.get_temperature()
    )
    file_handler = FileHandler()
    processor = TaskProcessor(
        api_client=api_client,
        file_handler=file_handler,
        progress_callback=lambda task, result: 
            print(f"  [{task.id}] {result.status}")
    )
    print("✓ 组件初始化完成")
    
    # 4. 处理任务
    output_dir = project_root / "output"
    output_dir.mkdir(exist_ok=True)
    output_file = str(output_dir / "output_results.jsonl")
    print(f"\n开始处理任务...")
    print(f"输入: {input_file}")
    print(f"输出: {output_file}\n")
    
    try:
        results = processor.process_batch(
            input_file=input_file,
            output_file=output_file,
            stream_mode=False
        )
        
        # 5. 显示结果
        success = sum(1 for r in results if r.status == "Success")
        failed = sum(1 for r in results if r.status == "Failed")
        
        print(f"\n{'='*50}")
        print(f"处理完成！")
        print(f"总任务数: {len(results)}")
        print(f"成功: {success}")
        print(f"失败: {failed}")
        print(f"结果已保存到: {output_file}")
        print(f"{'='*50}")
        
    except Exception as e:
        print(f"\n✗ 处理过程中发生错误: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    quick_start()

