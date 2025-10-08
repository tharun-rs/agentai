from typing import List, Dict, Any

def build_react_prompt(
    user_question: str,
    tool_registry: Dict[str, Dict[str, Any]],
    message_history: List[Dict[str, str]]
) -> Dict[str, Any]:
    """
    Build a prompt for ReAct LLM.

    Args:
        user_question: The current user message.
        tool_registry: Dictionary of available tools.
        message_history: List of past messages [{'role': 'user|assistant', 'content': ...}]

    Returns:
        dict with system_message and user_message
    """
    # 1. Construct system message describing tools
    tool_descriptions = "\n".join(
        [f"{name}: {info['description']}" for name, info in tool_registry.items()]
    )

    system_message = (
        "You are an AI agent that can use tools to answer questions.\n"
        "Use the following tools when needed:\n"
        f"{tool_descriptions}\n"
        "Decide when to call a tool and return JSON output if you do."
    )

    # 2. Concatenate conversation history
    history_str = ""
    for msg in message_history:
        role = msg.get("role", "user")
        content = msg.get("content", "")
        history_str += f"{role}: {content}\n"

    # 3. Combine user question
    user_message = f"{history_str}user: {user_question}"

    return {"system_message": system_message, "user_message": user_message}
