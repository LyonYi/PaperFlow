"""
任务处理模块

协调文件处理、API 调用等模块，实现完整的批量处理工作流。
"""
from typing import List, Optional, Callable, Protocol
from pathlib import Path

from .models import Task, TaskResult
from .file_handler import FileHandler


class APIClientProtocol(Protocol):
    """API 客户端协议，定义所有 API 客户端必须实现的方法"""
    
    def process_task(self, task: Task) -> TaskResult:
        """处理单个任务"""
        ...


class TaskProcessor:
    """任务处理器类，负责协调整个批量处理流程"""
    
    def __init__(
        self,
        api_client: APIClientProtocol,
        file_handler: Optional[FileHandler] = None,
        progress_callback: Optional[Callable[[Task, TaskResult], None]] = None
    ):
        """
        初始化任务处理器
        
        Args:
            api_client: API 客户端实例（支持 AnthropicAPIClient、DeepSeekAPIClient 等）
            file_handler: 文件处理器实例，如果为 None 则创建默认实例
            progress_callback: 进度回调函数，接收 (task, result) 参数
        """
        self.api_client = api_client
        self.file_handler = file_handler or FileHandler()
        self.progress_callback = progress_callback
    
    def process_batch(
        self,
        input_file: str,
        output_file: str,
        stream_mode: bool = False
    ) -> List[TaskResult]:
        """
        批量处理任务
        
        Args:
            input_file: 输入文件路径
            output_file: 输出文件路径
            stream_mode: 是否使用流式模式（边处理边写入，节省内存）
            
        Returns:
            任务结果列表
        """
        if stream_mode:
            return self._process_stream(input_file, output_file)
        else:
            return self._process_batch_load(input_file, output_file)
    
    def _process_batch_load(
        self,
        input_file: str,
        output_file: str
    ) -> List[TaskResult]:
        """
        批量加载模式：先读取所有任务，处理完后一次性写入
        
        Args:
            input_file: 输入文件路径
            output_file: 输出文件路径
            
        Returns:
            任务结果列表
        """
        # 读取所有任务
        tasks = self.file_handler.read_tasks(input_file)
        
        # 处理所有任务
        results = []
        for task in tasks:
            result = self.api_client.process_task(task)
            results.append(result)
            
            # 调用进度回调
            if self.progress_callback:
                self.progress_callback(task, result)
        
        # 写入所有结果
        self.file_handler.write_results(output_file, results)
        
        return results
    
    def _process_stream(
        self,
        input_file: str,
        output_file: str
    ) -> List[TaskResult]:
        """
        流式处理模式：边读取边处理边写入（内存友好）
        
        Args:
            input_file: 输入文件路径
            output_file: 输出文件路径
            
        Returns:
            任务结果列表
        """
        results = []
        
        # 清空输出文件（如果存在）
        output_path = Path(output_file)
        if output_path.exists():
            output_path.unlink()
        
        # 迭代处理任务
        for task in self.file_handler.read_tasks_iter(input_file):
            result = self.api_client.process_task(task)
            results.append(result)
            
            # 立即写入结果
            self.file_handler.append_result(output_file, result)
            
            # 调用进度回调
            if self.progress_callback:
                self.progress_callback(task, result)
        
        return results
    
    def process_single_task(self, task: Task) -> TaskResult:
        """
        处理单个任务
        
        Args:
            task: 任务对象
            
        Returns:
            任务结果对象
        """
        return self.api_client.process_task(task)

