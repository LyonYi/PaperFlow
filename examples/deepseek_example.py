"""
DeepSeek API 示例：演示如何使用 DeepSeek API 进行批量处理

本示例展示了如何使用 DeepSeek API 进行批量任务处理。
DeepSeek 使用 OpenAI 兼容的 API 格式。
"""
import os
import sys
from pathlib import Path

# 添加项目根目录到路径，以便导入模块
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.deepseek_client import DeepSeekAPIClient
from src.file_handler import FileHandler
from src.task_processor import TaskProcessor
from src.models import Task, TaskResult


def deepseek_basic_usage():
    """示例 1：DeepSeek 基本使用方式"""
    print("=" * 60)
    print("DeepSeek API 示例 1：基本使用方式")
    print("=" * 60)
    
    # DeepSeek API 配置
    DEEPSEEK_API_KEY = "sk-774a7a4c3ad944afbd94734661e0eb38"
    DEEPSEEK_BASE_URL = "https://api.deepseek.com"
    DEEPSEEK_MODEL = "deepseek-reasoner"
    
    # 初始化 DeepSeek API 客户端
    try:
        api_client = DeepSeekAPIClient(
            api_key=DEEPSEEK_API_KEY,
            base_url=DEEPSEEK_BASE_URL,
            model=DEEPSEEK_MODEL,
            system_prompt="你是一位专业的学术研究助理。你的任务是严格遵循用户提供的'task_type'和'constraints'，基于提供的原始文本进行分析和撰写。请确保输出内容严谨、符合学术风格。",
            max_tokens=4096,
            temperature=0.1
        )
        print("✓ DeepSeek API 客户端初始化成功")
        print(f"  模型: {DEEPSEEK_MODEL}")
        print(f"  API 端点: {DEEPSEEK_BASE_URL}")
    except Exception as e:
        print(f"✗ 初始化失败: {e}")
        return
    
    # 初始化文件处理器
    file_handler = FileHandler()
    
    # 创建任务处理器
    processor = TaskProcessor(
        api_client=api_client,
        file_handler=file_handler,
        progress_callback=lambda task, result: print(f"  [{task.id}] {result.status}")
    )
    
    # 处理批量任务
    input_file = str(project_root / "data" / "input_tasks.example.jsonl")
    output_file = str(project_root / "output" / "output_results_deepseek.jsonl")
    
    if not Path(input_file).exists():
        print(f"✗ 错误: 输入文件 {input_file} 不存在")
        print("请先创建输入文件，或使用 create_example_input_file() 函数创建")
        return
    
    print(f"\n开始处理文件: {input_file}")
    print(f"输出文件: {output_file}\n")
    
    try:
        results = processor.process_batch(
            input_file=input_file,
            output_file=output_file,
            stream_mode=False
        )
        
        # 统计结果
        success_count = sum(1 for r in results if r.status == "Success")
        failed_count = sum(1 for r in results if r.status == "Failed")
        error_count = sum(1 for r in results if r.status == "Error")
        
        print(f"\n处理完成！")
        print(f"总任务数: {len(results)}")
        print(f"成功: {success_count}")
        print(f"失败: {failed_count}")
        print(f"错误: {error_count}")
        print(f"结果已保存到: {output_file}")
        
    except Exception as e:
        print(f"处理过程中发生错误: {e}")
        import traceback
        traceback.print_exc()


def deepseek_single_task():
    """示例 2：处理单个任务"""
    print("\n" + "=" * 60)
    print("DeepSeek API 示例 2：处理单个任务")
    print("=" * 60)
    
    # DeepSeek API 配置
    DEEPSEEK_API_KEY = "sk-774a7a4c3ad944afbd94734661e0eb38"
    DEEPSEEK_BASE_URL = "https://api.deepseek.com"
    DEEPSEEK_MODEL = "deepseek-reasoner"
    
    # 初始化 API 客户端
    api_client = DeepSeekAPIClient(
        api_key=DEEPSEEK_API_KEY,
        base_url=DEEPSEEK_BASE_URL,
        model=DEEPSEEK_MODEL,
        system_prompt="你是一位专业的学术研究助理。"
    )
    
    # 创建单个任务
    task = Task(
        id="deepseek_example_001",
        text="福柯在《规训与惩罚》中提出了全景敞视主义的概念，这是一种通过可见性来实现权力控制的技术。",
        task_type="提取核心概念",
        constraints="简洁明了，不超过50字"
    )
    
    print(f"\n任务 ID: {task.id}")
    print(f"任务类型: {task.task_type}")
    print(f"原始文本: {task.text[:50]}...")
    print("\n正在使用 DeepSeek API 处理...")
    
    # 处理任务
    result = api_client.process_task(task)
    
    print(f"\n状态: {result.status}")
    if result.status == "Success":
        print(f"结果: {result.result_text}")
    else:
        print(f"错误: {result.error}")


def deepseek_custom_config():
    """示例 3：自定义配置"""
    print("\n" + "=" * 60)
    print("DeepSeek API 示例 3：自定义配置")
    print("=" * 60)
    
    # DeepSeek API 配置
    DEEPSEEK_API_KEY = "sk-774a7a4c3ad944afbd94734661e0eb38"
    DEEPSEEK_BASE_URL = "https://api.deepseek.com"
    
    # 使用不同的模型和参数
    api_client = DeepSeekAPIClient(
        api_key=DEEPSEEK_API_KEY,
        base_url=DEEPSEEK_BASE_URL,
        model="deepseek-reasoner",  # 可以使用其他 DeepSeek 模型
        system_prompt="你是一位专业的艺术史学者。你的任务是分析艺术史文献，提取关键概念和理论观点。",
        max_tokens=2048,  # 较短的输出
        temperature=0.2   # 稍微提高创造性
    )
    
    print(f"模型: {api_client.model}")
    print(f"最大 tokens: {api_client.max_tokens}")
    print(f"温度: {api_client.temperature}")
    print(f"系统提示词: {api_client.system_prompt[:50]}...")
    
    # 创建任务
    task = Task(
        id="deepseek_custom_001",
        text="文艺复兴时期的艺术家通过透视法和人体解剖学的研究，实现了对现实世界的精确再现。",
        task_type="分析艺术技法",
        constraints="从艺术史角度分析，突出技术创新的意义"
    )
    
    print(f"\n处理任务: {task.id}")
    result = api_client.process_task(task)
    
    if result.status == "Success":
        print(f"\n结果:\n{result.result_text}")
    else:
        print(f"错误: {result.error}")


def deepseek_stream_mode():
    """示例 4：流式处理模式"""
    print("\n" + "=" * 60)
    print("DeepSeek API 示例 4：流式处理模式")
    print("=" * 60)
    
    # DeepSeek API 配置
    DEEPSEEK_API_KEY = "sk-774a7a4c3ad944afbd94734661e0eb38"
    DEEPSEEK_BASE_URL = "https://api.deepseek.com"
    DEEPSEEK_MODEL = "deepseek-reasoner"
    
    api_client = DeepSeekAPIClient(
        api_key=DEEPSEEK_API_KEY,
        base_url=DEEPSEEK_BASE_URL,
        model=DEEPSEEK_MODEL
    )
    file_handler = FileHandler()
    
    processor = TaskProcessor(
        api_client=api_client,
        file_handler=file_handler
    )
    
    input_file = str(project_root / "data" / "input_tasks.example.jsonl")
    output_file = str(project_root / "output" / "output_results_deepseek_stream.jsonl")
    
    if not Path(input_file).exists():
        print(f"✗ 错误: 输入文件 {input_file} 不存在")
        return
    
    print(f"\n使用流式模式处理: {input_file}")
    print("（边处理边写入，适合大文件）\n")
    
    try:
        results = processor.process_batch(
            input_file=input_file,
            output_file=output_file,
            stream_mode=True  # 启用流式模式
        )
        
        print(f"\n处理完成！共处理 {len(results)} 个任务")
        print(f"结果已保存到: {output_file}")
        
    except Exception as e:
        print(f"错误: {e}")
        import traceback
        traceback.print_exc()


def main():
    """主函数：运行所有 DeepSeek 示例"""
    print("\n" + "=" * 60)
    print("DeepSeek API 批量处理工作流 - 功能演示")
    print("=" * 60)
    
    # 检查输入文件
    input_file = project_root / "data" / "input_tasks.example.jsonl"
    if not input_file.exists():
        print(f"\n警告: 输入文件 {input_file} 不存在")
        print("将使用单个任务示例进行演示")
    
    # 运行示例
    examples = [
        ("1", "基本使用方式", deepseek_basic_usage),
        ("2", "处理单个任务", deepseek_single_task),
        ("3", "自定义配置", deepseek_custom_config),
        ("4", "流式处理模式", deepseek_stream_mode),
    ]
    
    print("\n可用示例:")
    for num, name, _ in examples:
        print(f"  {num}. {name}")
    
    print("\n选择要运行的示例:")
    print("  - 输入数字运行单个示例")
    print("  - 输入 'all' 运行所有示例")
    print("  - 输入 'q' 退出")
    
    choice = input("\n请选择: ").strip().lower()
    
    if choice == 'q':
        return
    elif choice == 'all':
        for _, name, func in examples:
            try:
                func()
            except KeyboardInterrupt:
                print("\n\n用户中断")
                break
            except Exception as e:
                print(f"\n示例运行出错: {e}")
                import traceback
                traceback.print_exc()
    else:
        for num, name, func in examples:
            if choice == num:
                try:
                    func()
                except KeyboardInterrupt:
                    print("\n\n用户中断")
                except Exception as e:
                    print(f"\n示例运行出错: {e}")
                    import traceback
                    traceback.print_exc()
                break
        else:
            print("无效的选择")


if __name__ == "__main__":
    main()

