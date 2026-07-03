from langchain_ollama import ChatOllama
from tools.marketplace_tool import get_marketplace_prices


# Load the local LLM
llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)


def planner_node(state):
    """
    Planner Agent:
    Reads the user request,
    calls the marketplace tool,
    stores the result.
    """

    user_input = state["user_input"]

    marketplace_data = get_marketplace_prices(user_input)

    return {
        "marketplace_data": marketplace_data
    }