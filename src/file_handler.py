"""
文件处理模块

负责读取和写入 JSON Lines 文件，提供高内聚的文件操作接口。
"""
import json
from typing import List, Iterator
from pathlib import Path

from .models import Task, TaskResult


class FileHandler:
    """文件处理器类，负责 JSON Lines 文件的读写操作"""
    
    def __init__(self, encoding: str = "utf-8"):
        """
        初始化文件处理器
        
        Args:
            encoding: 文件编码，默认为 utf-8
        """
        self.encoding = encoding
    
    def read_tasks(self, file_path: str) -> List[Task]:
        """
        从 JSON Lines 文件读取任务列表
        
        Args:
            file_path: 输入文件路径
            
        Returns:
            任务列表
            
        Raises:
            FileNotFoundError: 文件不存在
            json.JSONDecodeError: JSON 解析错误
        """
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"输入文件 {file_path} 未找到")
        
        tasks = []
        with open(path, 'r', encoding=self.encoding) as f:
            for line_num, line in enumerate(f, start=1):
                line = line.strip()
                if not line:
                    continue
                try:
                    data = json.loads(line)
                    tasks.append(Task.from_dict(data))
                except json.JSONDecodeError as e:
                    raise json.JSONDecodeError(
                        f"第 {line_num} 行 JSON 解析错误: {e.msg}",
                        e.doc,
                        e.pos
                    )
        return tasks
    
    def read_tasks_iter(self, file_path: str) -> Iterator[Task]:
        """
        从 JSON Lines 文件迭代读取任务（内存友好）
        
        Args:
            file_path: 输入文件路径
            
        Yields:
            Task 对象
            
        Raises:
            FileNotFoundError: 文件不存在
        """
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"输入文件 {file_path} 未找到")
        
        with open(path, 'r', encoding=self.encoding) as f:
            for line_num, line in enumerate(f, start=1):
                line = line.strip()
                if not line:
                    continue
                try:
                    data = json.loads(line)
                    yield Task.from_dict(data)
                except json.JSONDecodeError as e:
                    raise json.JSONDecodeError(
                        f"第 {line_num} 行 JSON 解析错误: {e.msg}",
                        e.doc,
                        e.pos
                    )
    
    def write_results(self, file_path: str, results: List[TaskResult]) -> None:
        """
        将任务结果写入 JSON Lines 文件
        
        Args:
            file_path: 输出文件路径
            results: 任务结果列表
        """
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(path, 'w', encoding=self.encoding) as f:
            for result in results:
                json_line = json.dumps(result.to_dict(), ensure_ascii=False)
                f.write(json_line + '\n')
    
    def append_result(self, file_path: str, result: TaskResult) -> None:
        """
        追加单个任务结果到文件（适用于流式处理）
        
        Args:
            file_path: 输出文件路径
            result: 任务结果
        """
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(path, 'a', encoding=self.encoding) as f:
            json_line = json.dumps(result.to_dict(), ensure_ascii=False)
            f.write(json_line + '\n')

