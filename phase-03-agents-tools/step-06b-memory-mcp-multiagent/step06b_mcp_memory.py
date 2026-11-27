from dataclasses import dataclass
from typing import Callable, Dict


@dataclass
class MCPTool:
    name: str
    description: str
    input_schema: dict
    handler: Callable


class InMemoryMCPServer:
    def __init__(self, server_name: str):
        self.server_name = server_name
        self.tools: Dict[str, MCPTool] = {}

    def register(self, tool: MCPTool) -> None:
        self.tools[tool.name] = tool

    def call_tool(self, name: str, arguments: dict) -> dict:
        if name not in self.tools:
            return {"isError": True, "content": f"Unknown tool: {name}"}
        return {"isError": False, "content": self.tools[name].handler(**arguments)}
