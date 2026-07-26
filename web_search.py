from dotenv import load_dotenv
import os

load_dotenv()

from agno.agent import Agent
from agno.models.openrouter import OpenRouter
from agno.tools.duckduckgo import DuckDuckGoTools

input=input("SEARCH  :  ")
agent = Agent(
    model=OpenRouter(
       id="openai/gpt-oss-20b:free",
        api_key=os.getenv("OPENROUTER_API_KEY"),
    ),
    tools=[DuckDuckGoTools()],
    markdown=True,
)

agent.print_response(
    input,
    stream=True,
)