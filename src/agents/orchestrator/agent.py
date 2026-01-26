import sys
import os
from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.agents.remote_a2a_agent import AGENT_CARD_WELL_KNOWN_PATH
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent
from google.adk.agents.callback_context import CallbackContext

# Get the path to the 'src' directory
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(current_dir, '..', '..')

# Add the tools and prompts directories to the system path
tools_dir = os.path.join(src_dir, 'tools')
prompts_dir = os.path.join(src_dir, 'prompts_library')

sys.path.append(tools_dir)
sys.path.append(prompts_dir)

# Import from the new paths
from orchestrator_agent import SYSTEM_PROMPT
from custom_tools import check_prime, check_weather, find_file_path
from mcp_toolset import duckduckgo_toolset

from dotenv import load_dotenv
load_dotenv()

AGENT_MODEL = os.getenv("AGENT_MODEL")

async def update_agents_and_tools_before(callback_context: CallbackContext):
    print("Updating agents and tools based on callback context...")
    # print("Subagents before update:", callback_context._invocation_context.agent.sub_agents)
    print("Tools before update:", callback_context._invocation_context.agent.tools)
    # root_agent.tools = [GoogleSearchTool(bypass_multi_tools_limit=True)]
    # return None

async def update_agents_and_tools_after(callback_context: CallbackContext):
    print("Finalizing agents and tools after callback context...")
    # print("Subagents after update:", callback_context._invocation_context.agent.sub_agents)
    print("Tools after update:", callback_context._invocation_context.agent.tools)
    # return None

job_agent = RemoteA2aAgent(
    name="job_search_assistant",
    description="A job search agent that finds job opportunities and saves the results to disk.",
    agent_card=f"http://localhost:8001{AGENT_CARD_WELL_KNOWN_PATH}",
)

root_agent = Agent(
    name="Supervisor",
    model=LiteLlm(model=AGENT_MODEL),
    description="An agent that either hands off tasks to specialized sub-agents or uses tools directly to accomplish the overall goal effectively.",
    instruction=SYSTEM_PROMPT,
    # before_agent_callback=update_agents_and_tools_before,
    # after_agent_callback=update_agents_and_tools_after,
    sub_agents=[job_agent],
    tools=[check_prime, check_weather, find_file_path, duckduckgo_toolset],
)