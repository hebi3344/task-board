from dataclasses import dataclass
from typing import Optional
from datetime import datetime

@dataclass
class Task:
    id: int
    title: str
    description: str
    status: str
    priority: int
    deadline: str
    created_time: str
    def to_dict(self) -> dict:
        """将任务对象转为字典（用于存 JSON）"""
        return {
            "id":self.id,
            "title":self.title,
            "description":self.description,
            "status":self.status,
            "priority":self.priority,
            "deadline":self.deadline,
            "created_time":self.created_time,
        }
    @staticmethod
    def from_dict(data: dict) -> "Task":
        """从字典恢复任务对象（用于读 JSON）"""
        return Task(
            id=data["id"],
            title=data["title"],
            description=data["description"],
            status=data["status"],
            priority=data["priority"],
            deadline=data["deadline"],
            created_time=data["created_time"],
        )
