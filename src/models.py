"""
数据模型定义模块

定义任务和结果的数据结构，使用 dataclass 提供类型安全和默认值。
"""
from dataclasses import dataclass, field
from typing import Optional, Dict, Any


@dataclass
class Task:
    """任务数据模型"""
    id: str
    text: str
    task_type: str = "请总结核心观点"
    constraints: str = "无特殊约束"
    goal: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Task":
        """从字典创建 Task 对象"""
        return cls(
            id=data.get("id", ""),
            text=data.get("text", ""),
            task_type=data.get("task_type", "请总结核心观点"),
            constraints=data.get("constraints", "无特殊约束"),
            goal=data.get("goal"),
            metadata=data.get("metadata", {})
        )
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        return {
            "id": self.id,
            "text": self.text,
            "task_type": self.task_type,
            "constraints": self.constraints,
            "goal": self.goal,
            "metadata": self.metadata
        }


@dataclass
class TaskResult:
    """任务结果数据模型"""
    id: str
    status: str  # "Success", "Failed", "Error"
    task_type: Optional[str] = None
    result_text: Optional[str] = None
    error: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        result = {
            "id": self.id,
            "status": self.status
        }
        if self.task_type:
            result["task_type"] = self.task_type
        if self.result_text:
            result["result_text"] = self.result_text
        if self.error:
            result["error"] = self.error
        if self.metadata:
            result["metadata"] = self.metadata
        return result

