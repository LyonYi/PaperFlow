"""
API 客户端模块

封装 Anthropic API 调用，提供统一的接口和错误处理。
"""
import os
from typing import Optional
from anthropic import Anthropic
from anthropic.types import Message

from .models import Task, TaskResult


class AnthropicAPIClient:
    """Anthropic API 客户端封装类"""
    
    def __init__(
        self,
        api_key: Optional[str] = None,
        model: str = "claude-3-sonnet-20240229",
        system_prompt: Optional[str] = None,
        max_tokens: int = 4096,
        temperature: float = 0.1,
        base_url: Optional[str] = None
    ):
        """
        初始化 API 客户端
        
        Args:
            api_key: API 密钥，如果为 None 则从环境变量读取
            model: 模型名称
            system_prompt: 系统提示词
            max_tokens: 最大输出 token 数
            temperature: 温度参数（0.0-1.0）
            base_url: API 基础 URL，如果为 None 则使用默认值或从环境变量读取
                      默认值: https://api.anthropic.com
        """
        self.api_key = api_key or os.environ.get("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError(
                "API Key 未设置。请通过参数传入或设置环境变量 ANTHROPIC_API_KEY"
            )
        
        # 获取 API 端点，优先级：参数 > 环境变量 > 默认值
        # 注意：这里不能直接导入 Config，避免循环导入
        # 所以直接从环境变量读取，如果没有则使用默认值
        self.base_url = base_url or os.environ.get("ANTHROPIC_BASE_URL") or "https://api.anthropic.com"
        
        # 初始化 Anthropic 客户端
        # Anthropic SDK 支持 base_url 参数（如果 SDK 版本支持）
        try:
            self.client = Anthropic(api_key=self.api_key, base_url=self.base_url)
        except TypeError:
            # 如果 SDK 版本不支持 base_url 参数，使用默认端点
            self.client = Anthropic(api_key=self.api_key)
            if self.base_url != "https://api.anthropic.com":
                import warnings
                warnings.warn(
                    f"当前 Anthropic SDK 版本不支持自定义 base_url，使用默认端点: https://api.anthropic.com"
                )
        self.model = model
        self.system_prompt = system_prompt
        self.max_tokens = max_tokens
        self.temperature = temperature
    
    def process_task(self, task: Task) -> TaskResult:
        """
        处理单个任务
        
        Args:
            task: 任务对象
            
        Returns:
            任务结果对象
        """
        if not task.text:
            return TaskResult(
                id=task.id,
                status="Error",
                error="原始文本为空"
            )
        
        # 构造用户查询
        user_query = self._build_user_query(task)
        
        try:
            # 调用 API
            response = self.client.messages.create(
                model=self.model,
                system=self.system_prompt,
                messages=[{"role": "user", "content": user_query}],
                max_tokens=self.max_tokens,
                temperature=self.temperature
            )
            
            # 提取结果文本
            result_text = self._extract_text_from_response(response)
            
            return TaskResult(
                id=task.id,
                status="Success",
                task_type=task.task_type,
                result_text=result_text
            )
        
        except Exception as e:
            return TaskResult(
                id=task.id,
                status="Failed",
                task_type=task.task_type,
                error=str(e)
            )
    
    def _build_user_query(self, task: Task) -> str:
        """
        构造用户查询文本
        
        Args:
            task: 任务对象
            
        Returns:
            用户查询字符串
        """
        query_parts = [
            f"请执行以下任务：【{task.task_type}】",
            f"约束和要求：{task.constraints}"
        ]
        
        if task.goal:
            query_parts.append(f"目标：{task.goal}")
        
        query_parts.extend([
            "--- 原始文本 ---",
            task.text
        ])
        
        return "\n".join(query_parts)
    
    def _extract_text_from_response(self, response: Message) -> str:
        """
        从 API 响应中提取文本内容
        
        Args:
            response: API 响应对象
            
        Returns:
            提取的文本内容
        """
        if response.content and len(response.content) > 0:
            return response.content[0].text
        return ""
    
    def update_config(
        self,
        model: Optional[str] = None,
        system_prompt: Optional[str] = None,
        max_tokens: Optional[int] = None,
        temperature: Optional[float] = None
    ) -> None:
        """
        更新客户端配置
        
        Args:
            model: 模型名称
            system_prompt: 系统提示词
            max_tokens: 最大输出 token 数
            temperature: 温度参数
        """
        if model is not None:
            self.model = model
        if system_prompt is not None:
            self.system_prompt = system_prompt
        if max_tokens is not None:
            self.max_tokens = max_tokens
        if temperature is not None:
            self.temperature = temperature

