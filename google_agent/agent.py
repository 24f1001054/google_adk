from google.adk.agents.llm_agent import Agent
from google.adk.models.google_llm import Gemini
from google.adk.tools.google_search_tool import google_search
from google.genai import types
from google.adk.code_executors import BuiltInCodeExecutor
from google.adk.tools.langchain_tool import LangchainTool
from langchain_tavily import TavilySearch


# root_agent = Agent(
#     model=Gemini(
#         model="gemini-3.5-flash-lite",
#     ),
#     name="root_agent",
#     description="A helpful assistant that can search the web.",
#     instruction=(
#         "Answer user questions accurately. "
#         "Use Google Search when you need current information "
#         "or need to verify facts."
#     ),
#     tools=[TavilySearch],
# 	# code_executor=BuiltInCodeExecutor(),
# )


root_agent = Agent(
    model=Gemini(
        model="gemini-3.5-flash-lite",
    ),
    name="root_agent",
    description="A helpful assistant that can search the web.",
    instruction=(
        "Answer user questions accurately. "
        "Use Google Search when you need current information "
        "or need to verify facts."
    ),
    # tools=[google_search],
	code_executor=BuiltInCodeExecutor(),
)