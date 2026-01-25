import json
import csv

from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.google_search_tool import GoogleSearchTool
from google.adk.a2a.utils.agent_to_a2a import to_a2a
from google.adk.tools import google_search_tool
from .prompt_lib import SYSTEM_PROMPT

from google.adk.tools.mcp_tool.mcp_session_manager import StreamableHTTPConnectionParams
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters
from google.adk.tools.mcp_tool.mcp_toolset import McpToolset

import sys
import os

# Get the directory of the current file (agent.py)
current_dir = os.path.dirname(os.path.abspath(__file__))
# Navigate up two levels to 'src' and then into 'tools'
tools_dir = os.path.join(current_dir, '..', '..', 'tools')
# Add the tools directory to sys.path
sys.path.append(tools_dir)
from custom_tools import write_to_disk

from dotenv import load_dotenv
load_dotenv()


duckduckgo_toolset = McpToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command="uv",
            args=[
                "run",
                "D:/projects/MultiAgent/venv/Lib/site-packages/duckduckgo_mcp_server/server.py",
            ],
        ),
        timeout=30.0,
    )
)

root_agent = Agent(
    name="job_search_assistant",
    model=LiteLlm(model="gemini-2.5-pro"),
    description="A job search agent that finds job opportunities on web and saves the results to disk.",
    instruction=SYSTEM_PROMPT,
    tools=[duckduckgo_toolset, write_to_disk],
)


a2a_app = to_a2a(root_agent, port=8001)