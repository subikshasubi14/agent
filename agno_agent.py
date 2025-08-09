from agno.agent import Agent
from agno.models.ollama import Ollama
from agno.tools.duckduckgo import DuckDuckGoTools

agent = Agent(
    model=Ollama(id="llama3.2:1b"),
    tools=[DuckDuckGoTools()],
    instructions=[
        "You are a web search specialist. Always use the DuckDuckGo search tool to find the most recent and relevant information for the user's query.",
        "For every query, perform a web search and provide real-time, up-to-date results. Summarize the findings clearly and concisely.",
        "Always include at least two reputable sources in your response, formatted as clickable links.",
        "Present your answer in markdown format, using bullet points or tables if appropriate for clarity.",
        "Never provide generic or speculative responses—always search first and base your answer on the information you find.",
        "If the information is not available or cannot be found, state this explicitly in your response."
    ],
    show_tool_calls=True,
    markdown=True,
)

agent.print_response("Search for the latest news on artificial intelligence")
