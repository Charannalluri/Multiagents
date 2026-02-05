from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.yfinance import YFinanceTools

import os
from dotenv import load_dotenv
load_dotenv()

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

web_agent=Agent(
    name="Web_Agent",
    role="Search the web to answer user queries.",
    model=Groq(id="mixtral-8x7b-32768"),
    tools=[DuckDuckGoTools()],
    instructions="Always include the sources.",
    show_tool_calls=True,
    markdown=True,
)

finance_agent=Agent(
    name="FinanceAgent",
    role="Get financial data.",
    model=OpenAIChat(model="gpt-4o"),
    tools=[YFinanceTools(stock_price=True, analyst_recommendations=True)],
    instructions="Provide accurate financial data.",
    show_tool_calls=True,
    markdown=True,
)

agent_team = Agent(
    team =[web_agent, finance_agent],
    model=Groq(id="mixtral-8x7b-32768"),
    instructions=["Collaborate to answer user queries using your specialized skills."],
    show_tool_calls=True,
    markdown=True,
    
)


agent_team.print_response("Analyze companies like Tesla, NVDA, Apple and suggest which to buy for longterm investment.")
