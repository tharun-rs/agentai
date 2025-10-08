import json
from typing import List, Dict, Any
from llm.prompt import build_react_prompt
from llm.openai_client import call_openai
from tools.registry import TOOL_REGISTRY


async def run_react_agent(
    user_question: str,
    message_history: List[Dict[str, str]],
    llm_provider: str = "openai",
    tool_registry: Dict[str, Dict[str, Any]] = TOOL_REGISTRY,
) -> str:
    """
    Core agent logic:
    - Build ReAct prompt
    - Call LLM
    - Parse tool call (if any)
    - Execute tool
    - Return final response
    """

    # Build prompt
    prompt_data = build_react_prompt(user_question, tool_registry, message_history)
    system_message = prompt_data["system_message"]
    user_message = prompt_data["user_message"]

    # Call LLM
    if llm_provider == "openai":
        llm_output_str = await call_openai(system_message, user_message)
    else:
        # fallback mock
        llm_output_str = json.dumps({"action": "reply", "text": "Mock reply"})

    # Parse LLM output
    try:
        llm_output = json.loads(llm_output_str)
    except json.JSONDecodeError:
        return f"Invalid LLM output: {llm_output_str}"

    # Execute tool if needed
    if llm_output.get("action") == "call_tool":
        tool_name = llm_output.get("tool")
        tool_args = llm_output.get("args", {})
        if tool_name not in tool_registry:
            return f"Tool '{tool_name}' not found"
        try:
            result = tool_registry[tool_name]["func"](**tool_args)
            return f"Tool '{tool_name}' result: {result}"
        except Exception as e:
            return f"Error running tool '{tool_name}': {e}"

    # Otherwise, return text directly
    return llm_output.get("text", "No response")
