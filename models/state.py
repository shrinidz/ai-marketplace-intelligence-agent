from typing import TypedDict, List


class AgentState(TypedDict):
    user_input: str
    marketplace_data: List[dict]
    analysis: str