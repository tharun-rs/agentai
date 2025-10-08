from typing import Dict, Any
from .api_caller import call_api

TOOL_REGISTRY: Dict[str, Dict[str, Any]] = {
    "call_api": {"func": call_api, "description": "Call any API", "args": ["url", "method", "headers", "params", "json_data"]},
}
