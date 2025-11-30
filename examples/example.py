"""
示例脚本：演示如何使用 Claude API 批量处理工作流

本示例展示了如何使用面向对象的 API 进行批量任务处理。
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
from src.models import Task, TaskResult


def example_basic_usage():
    """示例 1：基本使用方式"""
    print("=" * 60)
    print("示例 1：基本使用方式")
    print("=" * 60)
    
    # 检查 API Key
    try:
        api_key = Config.get_api_key()
    except ValueError as e:
        print(f"错误: {e}")
        print("请设置环境变量 ANTHROPIC_API_KEY")
        return
    
    # 初始化组件（使用环境变量中的配置，如果未设置则使用默认值）
    api_client = AnthropicAPIClient(
        api_key=api_key,
        model=Config.get_model(),
        system_prompt=Config.get_system_prompt(),
        max_tokens=Config.get_max_tokens(),
        temperature=Config.get_temperature()
    )
    
    file_handler = FileHandler(encoding=Config.DEFAULT_ENCODING)
    
    # 创建任务处理器
    processor = TaskProcessor(
        api_client=api_client,
        file_handler=file_handler,
        progress_callback=lambda task, result: print(f"  [{task.id}] {result.status}")
    )
    
    # 处理批量任务
    input_file = str(project_root / "data" / "input_tasks.example.jsonl")
    output_file = str(project_root / "output" / "output_results_example.jsonl")
    
    if not Path(input_file).exists():
        print(f"错误: 输入文件 {input_file} 不存在")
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


def example_single_task():
    """示例 2：处理单个任务"""
    print("\n" + "=" * 60)
    print("示例 2：处理单个任务")
    print("=" * 60)
    
    try:
        api_key = Config.get_api_key()
    except ValueError as e:
        print(f"错误: {e}")
        return
    
    # 初始化 API 客户端（使用环境变量中的配置）
    api_client = AnthropicAPIClient(
        api_key=api_key,
        model=Config.get_model(),
        system_prompt=Config.get_system_prompt()
    )
    
    # 创建单个任务
    task = Task(
        id="example_001",
        text="福柯在《规训与惩罚》中提出了全景敞视主义的概念，这是一种通过可见性来实现权力控制的技术。",
        task_type="提取核心概念",
        constraints="简洁明了，不超过50字"
    )
    
    print(f"\n任务 ID: {task.id}")
    print(f"任务类型: {task.task_type}")
    print(f"原始文本: {task.text[:50]}...")
    print("\n正在处理...")
    
    # 处理任务
    result = api_client.process_task(task)
    
    print(f"\n状态: {result.status}")
    if result.status == "Success":
        print(f"结果: {result.result_text}")
    else:
        print(f"错误: {result.error}")


def example_custom_config():
    """示例 3：自定义配置"""
    print("\n" + "=" * 60)
    print("示例 3：自定义配置")
    print("=" * 60)
    
    try:
        api_key = Config.get_api_key()
    except ValueError as e:
        print(f"错误: {e}")
        return
    
    # 创建自定义系统提示词
    custom_system_prompt = (
        "你是一位专业的艺术史学者。你的任务是分析艺术史文献，"
        "提取关键概念和理论观点，并用学术语言进行总结。"
    )
    
    # 使用不同的模型和参数
    api_client = AnthropicAPIClient(
        api_key=api_key,
        model="claude-3-sonnet-20240229",  # 可以改为 claude-3-opus-20240229
        system_prompt=custom_system_prompt,
        max_tokens=2048,  # 较短的输出
        temperature=0.2   # 稍微提高创造性
    )
    
    print(f"模型: {api_client.model}")
    print(f"最大 tokens: {api_client.max_tokens}")
    print(f"温度: {api_client.temperature}")
    print(f"系统提示词: {custom_system_prompt[:50]}...")
    
    # 创建任务
    task = Task(
        id="custom_example_001",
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


def example_stream_mode():
    """示例 4：流式处理模式（内存友好）"""
    print("\n" + "=" * 60)
    print("示例 4：流式处理模式")
    print("=" * 60)
    
    try:
        api_key = Config.get_api_key()
    except ValueError as e:
        print(f"错误: {e}")
        return
    
    api_client = AnthropicAPIClient(api_key=api_key)
    file_handler = FileHandler()
    
    processor = TaskProcessor(
        api_client=api_client,
        file_handler=file_handler
    )
    
    project_root = Path(__file__).parent.parent
    input_file = str(project_root / "data" / "input_tasks.example.jsonl")
    output_file = str(project_root / "output" / "output_results_stream.jsonl")
    
    if not Path(input_file).exists():
        print(f"错误: 输入文件 {input_file} 不存在")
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


def example_env_config():
    """示例 5：环境变量配置"""
    print("\n" + "=" * 60)
    print("示例 5：环境变量配置")
    print("=" * 60)
    
    print("\n本示例演示如何从环境变量和 .env 文件读取配置")
    print("\n支持的环境变量:")
    print("  - ANTHROPIC_API_KEY: API 密钥（必需）")
    print("  - ANTHROPIC_MODEL: 模型名称")
    print("  - ANTHROPIC_MAX_TOKENS: 最大 token 数")
    print("  - ANTHROPIC_TEMPERATURE: 温度参数")
    print("  - ANTHROPIC_SYSTEM_PROMPT: 系统提示词")
    
    print("\n当前配置:")
    config = Config.get_all_config()
    for key, value in config.items():
        if key == "api_key_set":
            print(f"  {key}: {'✓ 已设置' if value else '✗ 未设置'}")
        else:
            print(f"  {key}: {value}")
    
    print("\n配置读取优先级:")
    print("  1. 命令行参数（最高优先级）")
    print("  2. 环境变量")
    print("  3. .env 文件")
    print("  4. 默认值（最低优先级）")
    
    print("\n使用 .env 文件:")
    print("  1. 复制 .env.example 为 .env")
    print("  2. 在 .env 文件中设置您的配置")
    print("  3. 确保已安装 python-dotenv: pip install python-dotenv")
    
    # 尝试读取配置
    try:
        api_key = Config.get_api_key()
        print(f"\n✓ API Key 已设置（长度: {len(api_key)} 字符）")
        print(f"✓ 模型: {Config.get_model()}")
        print(f"✓ 最大 tokens: {Config.get_max_tokens()}")
        print(f"✓ 温度: {Config.get_temperature()}")
    except ValueError as e:
        print(f"\n✗ {e}")


def example_file_operations():
    """示例 6：文件操作"""
    print("\n" + "=" * 60)
    print("示例 6：文件操作")
    print("=" * 60)
    
    file_handler = FileHandler()
    
    # 创建示例任务
    tasks = [
        Task(
            id="file_demo_001",
            text="这是第一个示例任务",
            task_type="示例任务",
            constraints="无"
        ),
        Task(
            id="file_demo_002",
            text="这是第二个示例任务",
            task_type="示例任务",
            constraints="无"
        )
    ]
    
    # 创建示例结果
    results = [
        TaskResult(
            id="file_demo_001",
            status="Success",
            task_type="示例任务",
            result_text="处理成功"
        ),
        TaskResult(
            id="file_demo_002",
            status="Success",
            task_type="示例任务",
            result_text="处理成功"
        )
    ]
    
    # 写入结果文件
    output_file = "demo_results.jsonl"
    file_handler.write_results(output_file, results)
    print(f"已写入 {len(results)} 个结果到: {output_file}")
    
    # 读取任务文件（如果存在）
    input_file = "input_tasks.example.jsonl"
    if Path(input_file).exists():
        print(f"\n读取任务文件: {input_file}")
        tasks = file_handler.read_tasks(input_file)
        print(f"成功读取 {len(tasks)} 个任务")
        for task in tasks:
            print(f"  - {task.id}: {task.task_type}")


def create_example_input_file():
    """创建示例输入文件"""
    print("\n" + "=" * 60)
    print("创建示例输入文件")
    print("=" * 60)
    
    example_tasks = [
        {
            "id": "Lit_001",
            "text": "阿帕杜莱在《物的社会生命》中强调，商品在流通中获得了社会意义，这种意义超越了其物质属性。商品不仅仅是物品，更是社会关系的载体。",
            "task_type": "提取核心理论",
            "constraints": "简洁明了，不超过100字"
        },
        {
            "id": "Lit_002",
            "text": "塔拉韦拉行会规章明确规定了工匠的等级制度、学徒期限和产品质量标准，体现了中世纪手工业的规训机制。这种制度确保了技术的传承和质量的统一。",
            "task_type": "总结规训机制",
            "constraints": "重点分析等级制度和规训方式"
        },
        {
            "id": "Lit_003",
            "text": "福柯在《知识考古学》中提出了话语分析的方法，认为知识不是中立的，而是与权力关系密切相关的。话语构成了我们认识世界的方式。",
            "task_type": "解释核心概念",
            "constraints": "用通俗易懂的语言解释，适合非专业读者"
        }
    ]
    
    import json
    project_root = Path(__file__).parent.parent
    data_dir = project_root / "data"
    data_dir.mkdir(exist_ok=True)
    
    output_file = data_dir / "input_tasks.example.jsonl"
    
    with open(output_file, 'w', encoding='utf-8') as f:
        for task in example_tasks:
            f.write(json.dumps(task, ensure_ascii=False) + '\n')
    
    print(f"已创建示例输入文件: {output_file}")
    print(f"包含 {len(example_tasks)} 个示例任务")


def main():
    """主函数：运行所有示例"""
    print("\n" + "=" * 60)
    print("Claude API 批量处理工作流 - 功能演示")
    print("=" * 60)
    
    # 检查 API Key
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("\n警告: 未设置 ANTHROPIC_API_KEY 环境变量")
        print("部分示例需要 API Key 才能运行")
        print("\n可以运行以下示例（不需要 API Key）:")
        print("  - 示例 5: 环境变量配置")
        print("  - 示例 6: 文件操作")
        print("  - 创建示例输入文件")
        
        choice = input("\n是否继续运行不需要 API Key 的示例？(y/n): ")
        if choice.lower() != 'y':
            return
        
        create_example_input_file()
        example_env_config()
        example_file_operations()
        return
    
    # 创建示例输入文件（如果不存在）
    example_input_file = project_root / "data" / "input_tasks.example.jsonl"
    if not example_input_file.exists():
        create_example_input_file()
    
    # 运行示例
    examples = [
        ("1", "基本使用方式", example_basic_usage),
        ("2", "处理单个任务", example_single_task),
        ("3", "自定义配置", example_custom_config),
        ("4", "流式处理模式", example_stream_mode),
        ("5", "环境变量配置", example_env_config),
        ("6", "文件操作", example_file_operations),
        ("7", "创建示例输入文件", create_example_input_file),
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

