import os
import sys

from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.a2a.utils.agent_to_a2a import to_a2a
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters
from google.adk.tools.mcp_tool.mcp_toolset import McpToolset

# Get the path to the 'src' directory
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(current_dir, '..', '..')

# Add the tools and prompts directories to the system path
tools_dir = os.path.join(src_dir, 'tools')
prompts_dir = os.path.join(src_dir, 'prompts_library')

sys.path.append(tools_dir)
sys.path.append(prompts_dir)

# Import from the new paths
from job_search_agent import SYSTEM_PROMPT
from custom_tools import write_to_disk

from dotenv import load_dotenv
load_dotenv()

DDG_MCP_PATH = os.getenv("DDG_MCP_PATH")
AGENT_MODEL = os.getenv("AGENT_MODEL")

duckduckgo_toolset = McpToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command="uv",
            args=[
                "run",
                DDG_MCP_PATH,
            ],
        ),
        timeout=30.0,
    )
)

root_agent = Agent(
    name="job_search_assistant",
    model=LiteLlm(model=AGENT_MODEL),
    description="A job search agent that finds job opportunities on web and saves the results to disk.",
    instruction=SYSTEM_PROMPT,
    tools=[duckduckgo_toolset, write_to_disk],
)


a2a_app = to_a2a(root_agent, port=8001)