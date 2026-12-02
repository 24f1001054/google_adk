from google.adk.agents.llm_agent import Agent
from google.adk.tools.langchain_tool import LangchainTool
from langchain_tavily import TavilySearch

# Create tavilysearch
tavily_search = TavilySearch(
	max_results = 4,
	topic="general"
)

# Wrapp with adk so can use it

tavily_tool = LangchainTool(tool=tavily_search)

root_agent = Agent(
    model='gemini-3.5-flash',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction=("Answer user question accurately."
                 "Use the Tavily search tool when you need current information"
                 "or need to verify facts."),
    tools=[tavily_tool],
)
