from abc import ABC, abstractmethod
from typing import List, Any, Dict

class BaseAgent(ABC):
    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role
        self.tools = []

    def register_tool(self, tool_callable):
        self.tools.append(tool_callable)

    @abstractmethod
    async def execute_task(self, task: str, context: Dict[str, Any]) -> str:
        pass
