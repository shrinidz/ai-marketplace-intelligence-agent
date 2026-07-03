from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)


def analyzer_node(state):

    data = state["marketplace_data"]

    prompt = f"""
You are an e-commerce pricing analyst.

Marketplace data:

{data}

Find:

1. Cheapest marketplace
2. Highest price
3. Recommend where customer should buy.
"""

    response = llm.invoke(prompt)

    return {
        "analysis": response.content
    }