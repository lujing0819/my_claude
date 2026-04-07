"""工具基类模块 - 所有工具的抽象基类。

此模块提供：
- Tool抽象基类：所有具体工具的基类，定义了每个工具必须实现的接口
- ToolResult数据类：封装工具执行结果（内容 + 是否错误）
- 工具平台接口提供：API架构、执行描述、只读判定等
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class ToolResult:
    content: str
    is_error: bool = False


class Tool(ABC):
    @property
    @abstractmethod
    def name(self) -> str: ...

    @property
    @abstractmethod
    def description(self) -> str: ...

    @property
    @abstractmethod
    def input_schema(self) -> dict: ...

    @abstractmethod
    def execute(self, **kwargs) -> ToolResult: ...

    def get_activity_description(self, **kwargs) -> str | None:
        """Return a human-readable description of what the tool is doing, shown in the spinner."""
        return None

    def is_read_only(self) -> bool:
        return False

    def to_api_schema(self) -> dict:
        return {
            "name": self.name,
            "description": self.description,
            "input_schema": self.input_schema,
        }
