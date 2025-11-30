"""
配置文件模块

集中管理项目配置，包括 API 设置、文件路径、模型参数等。
支持从环境变量和 .env 文件读取配置。
"""
import os
from pathlib import Path

# 尝试导入 dotenv，如果未安装则忽略
try:
    from dotenv import load_dotenv
    _DOTENV_AVAILABLE = True
except ImportError:
    _DOTENV_AVAILABLE = False


class Config:
    """配置类，管理所有配置项"""
    
    # 文件配置
    DEFAULT_INPUT_FILE = "input_tasks.jsonl"
    DEFAULT_OUTPUT_FILE = "output_results.jsonl"
    
    # API 配置
    DEFAULT_MODEL = "claude-3-sonnet-20240229"
    DEFAULT_MAX_TOKENS = 4096
    DEFAULT_TEMPERATURE = 0.1
    DEFAULT_BASE_URL = "https://api.anthropic.com"  # Anthropic API 默认端点
    
    # 系统提示词
    DEFAULT_SYSTEM_PROMPT = (
        "你是一位专业的学术研究助理。你的任务是严格遵循用户提供的'task_type'和'constraints'，"
        "基于提供的原始文本进行分析和撰写。请确保输出内容严谨、符合学术风格。"
    )
    
    # 文件编码
    DEFAULT_ENCODING = "utf-8"
    
    # .env 文件路径
    _ENV_FILE = Path(".env")
    _loaded = False
    
    @classmethod
    def _load_env_file(cls) -> None:
        """
        加载 .env 文件（如果存在且 dotenv 可用）
        只加载一次，避免重复加载
        """
        if cls._loaded:
            return
        
        if _DOTENV_AVAILABLE and cls._ENV_FILE.exists():
            load_dotenv(cls._ENV_FILE)
            cls._loaded = True
    
    @classmethod
    def get_api_key(cls) -> str:
        """
        获取 API Key
        优先从环境变量读取，如果未设置则尝试从 .env 文件加载
        
        Returns:
            API Key 字符串
            
        Raises:
            ValueError: 如果 API Key 未设置
        """
        # 先尝试加载 .env 文件
        cls._load_env_file()
        
        api_key = os.environ.get("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError(
                "ANTHROPIC_API_KEY 环境变量未设置。\n"
                "请使用以下方式之一设置：\n"
                "1. 设置环境变量: export ANTHROPIC_API_KEY='your_key'\n"
                "2. 创建 .env 文件并添加: ANTHROPIC_API_KEY=your_key\n"
                "3. 安装 python-dotenv: pip install python-dotenv"
            )
        return api_key
    
    @classmethod
    def get_model(cls) -> str:
        """
        获取模型名称
        优先从环境变量读取，否则使用默认值
        
        Returns:
            模型名称
        """
        cls._load_env_file()
        return os.environ.get("ANTHROPIC_MODEL", cls.DEFAULT_MODEL)
    
    @classmethod
    def get_max_tokens(cls) -> int:
        """
        获取最大 token 数
        优先从环境变量读取，否则使用默认值
        
        Returns:
            最大 token 数
        """
        cls._load_env_file()
        try:
            return int(os.environ.get("ANTHROPIC_MAX_TOKENS", cls.DEFAULT_MAX_TOKENS))
        except ValueError:
            return cls.DEFAULT_MAX_TOKENS
    
    @classmethod
    def get_temperature(cls) -> float:
        """
        获取温度参数
        优先从环境变量读取，否则使用默认值
        
        Returns:
            温度参数
        """
        cls._load_env_file()
        try:
            return float(os.environ.get("ANTHROPIC_TEMPERATURE", cls.DEFAULT_TEMPERATURE))
        except ValueError:
            return cls.DEFAULT_TEMPERATURE
    
    @classmethod
    def get_system_prompt(cls) -> str:
        """
        获取系统提示词
        优先从环境变量读取，否则使用默认值
        
        Returns:
            系统提示词
        """
        cls._load_env_file()
        return os.environ.get("ANTHROPIC_SYSTEM_PROMPT", cls.DEFAULT_SYSTEM_PROMPT)
    
    @classmethod
    def get_base_url(cls) -> str:
        """
        获取 API 基础 URL
        优先从环境变量读取，否则使用默认值
        
        Returns:
            API 基础 URL
        """
        cls._load_env_file()
        return os.environ.get("ANTHROPIC_BASE_URL", cls.DEFAULT_BASE_URL)
    
    @classmethod
    def get_input_file(cls, custom_path: str = None) -> str:
        """
        获取输入文件路径
        
        Args:
            custom_path: 自定义路径，如果提供则使用该路径
            
        Returns:
            输入文件路径
        """
        return custom_path or cls.DEFAULT_INPUT_FILE
    
    @classmethod
    def get_output_file(cls, custom_path: str = None) -> str:
        """
        获取输出文件路径
        
        Args:
            custom_path: 自定义路径，如果提供则使用该路径
            
        Returns:
            输出文件路径
        """
        return custom_path or cls.DEFAULT_OUTPUT_FILE
    
    @classmethod
    def get_all_config(cls) -> dict:
        """
        获取所有配置项（用于调试和测试）
        
        Returns:
            包含所有配置的字典
        """
        cls._load_env_file()
        return {
            "api_key_set": bool(os.environ.get("ANTHROPIC_API_KEY")),
            "model": cls.get_model(),
            "max_tokens": cls.get_max_tokens(),
            "temperature": cls.get_temperature(),
            "base_url": cls.get_base_url(),
            "input_file": cls.DEFAULT_INPUT_FILE,
            "output_file": cls.DEFAULT_OUTPUT_FILE,
            "encoding": cls.DEFAULT_ENCODING,
            "dotenv_available": _DOTENV_AVAILABLE,
            "env_file_exists": cls._ENV_FILE.exists(),
        }

