from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from jenkins_ai_healer.config import OPENAI_API_KEY
from jenkins_ai_healer.tools import add_numbers


model = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=OPENAI_API_KEY,
    temperature=0
)

agent = create_agent(
    model=model,
    tools=[add_numbers],
    system_prompt="You are a helpful assistant. Use the available tools when needed."
)