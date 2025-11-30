"""
测试环境变量配置

演示如何使用 .env 文件和环境变量来配置项目。
"""
from config import Config


def test_config():
    """测试配置读取"""
    print("=" * 60)
    print("环境变量配置测试")
    print("=" * 60)
    
    print("\n1. 检查配置状态:")
    config = Config.get_all_config()
    
    for key, value in config.items():
        if key == "api_key_set":
            status = "✓ 已设置" if value else "✗ 未设置"
            print(f"   {key}: {status}")
        elif key == "dotenv_available":
            status = "✓ 可用" if value else "✗ 未安装 (运行: pip install python-dotenv)"
            print(f"   {key}: {status}")
        elif key == "env_file_exists":
            status = "✓ 存在" if value else "✗ 不存在 (可复制 .env.example 创建)"
            print(f"   {key}: {status}")
        else:
            print(f"   {key}: {value}")
    
    print("\n2. 测试配置读取:")
    try:
        print(f"   API Key: {'✓ 已设置' if config['api_key_set'] else '✗ 未设置'}")
        print(f"   API 端点: {Config.get_base_url()}")
        print(f"   模型: {Config.get_model()}")
        print(f"   最大 tokens: {Config.get_max_tokens()}")
        print(f"   温度: {Config.get_temperature()}")
        print(f"   系统提示词: {Config.get_system_prompt()[:50]}...")
    except ValueError as e:
        print(f"   ✗ 错误: {e}")
    
    print("\n3. 配置优先级说明:")
    print("   优先级从高到低:")
    print("   1. 命令行参数（在 main.py 中使用）")
    print("   2. 系统环境变量")
    print("   3. .env 文件（如果安装了 python-dotenv）")
    print("   4. 代码中的默认值")
    
    print("\n4. 使用建议:")
    if not config['dotenv_available']:
        print("   - 安装 python-dotenv: pip install python-dotenv")
    if not config['env_file_exists']:
        print("   - 创建 .env 文件: 复制 .env.example 为 .env")
        print("   - 在 .env 文件中设置您的配置")
    if not config['api_key_set']:
        print("   - 设置 ANTHROPIC_API_KEY 环境变量或添加到 .env 文件")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    test_config()

