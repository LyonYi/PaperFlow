"""
DeepSeek API 客户端模块

封装 DeepSeek API 调用，提供与 AnthropicAPIClient 兼容的接口。
DeepSeek 使用 OpenAI 兼容的 API 格式。
"""
import os
from typing import Optional
import httpx

from .models import Task, TaskResult


class DeepSeekAPIClient:
    """DeepSeek API 客户端封装类"""
    
    def __init__(
        self,
        api_key: Optional[str] = None,
        model: str = "deepseek-reasoner",
        system_prompt: Optional[str] = None,
        max_tokens: int = 4096,
        temperature: float = 0.1,
        base_url: Optional[str] = None
    ):
        """
        初始化 DeepSeek API 客户端
        
        Args:
            api_key: API 密钥，如果为 None 则从环境变量读取
            model: 模型名称，默认: deepseek-reasoner
            system_prompt: 系统提示词
            max_tokens: 最大输出 token 数
            temperature: 温度参数（0.0-1.0）
            base_url: API 基础 URL，默认: https://api.deepseek.com
        """
        self.api_key = api_key or os.environ.get("DEEPSEEK_API_KEY")
        if not self.api_key:
            raise ValueError(
                "API Key 未设置。请通过参数传入或设置环境变量 DEEPSEEK_API_KEY"
            )
        
        self.base_url = base_url or os.environ.get("DEEPSEEK_BASE_URL") or "https://api.deepseek.com"
        self.model = model
        self.system_prompt = system_prompt
        self.max_tokens = max_tokens
        self.temperature = temperature
        
        # 初始化 HTTP 客户端
        self.client = httpx.Client(
            base_url=self.base_url,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            },
            timeout=60.0
        )
    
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
            # 构造请求消息
            messages = []
            if self.system_prompt:
                messages.append({"role": "system", "content": self.system_prompt})
            messages.append({"role": "user", "content": user_query})
            
            # 调用 DeepSeek API (OpenAI 兼容格式)
            response = self.client.post(
                "/v1/chat/completions",
                json={
                    "model": self.model,
                    "messages": messages,
                    "max_tokens": self.max_tokens,
                    "temperature": self.temperature
                }
            )
            response.raise_for_status()
            
            # 解析响应
            result_data = response.json()
            result_text = self._extract_text_from_response(result_data)
            
            return TaskResult(
                id=task.id,
                status="Success",
                task_type=task.task_type,
                result_text=result_text
            )
        
        except httpx.HTTPStatusError as e:
            error_msg = f"HTTP 错误 {e.response.status_code}: {e.response.text}"
            return TaskResult(
                id=task.id,
                status="Failed",
                task_type=task.task_type,
                error=error_msg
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
    
    def _extract_text_from_response(self, response_data: dict) -> str:
        """
        从 API 响应中提取文本内容
        
        Args:
            response_data: API 响应 JSON 数据
            
        Returns:
            提取的文本内容
        """
        try:
            choices = response_data.get("choices", [])
            if choices and len(choices) > 0:
                message = choices[0].get("message", {})
                return message.get("content", "")
            return ""
        except (KeyError, IndexError, AttributeError):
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
    
    def __del__(self):
        """清理资源"""
        if hasattr(self, 'client'):
            try:
                self.client.close()
            except:
                pass

