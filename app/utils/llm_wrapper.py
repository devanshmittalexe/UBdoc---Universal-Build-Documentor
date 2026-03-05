# claude lives here
# langchain compatible object
from langchain_anthropic import ChatAnthropic
import os

def get_llm() -> ChatAnthropic:
    return ChatAnthropic(
        model=os.getenv("LLM_MODEL", "claude-3-5-sonnet-20241022"),
        api_key=os.getenv("ANTHROPIC_API_KEY"),
        temperature=0.2
    )