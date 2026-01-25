from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.agents.remote_a2a_agent import AGENT_CARD_WELL_KNOWN_PATH
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent
from google.genai import types
from google.adk.tools import google_search
from google.adk.tools.google_search_tool import GoogleSearchTool
from google.adk.agents.callback_context import CallbackContext
# from src.tools.custom_tools import check_prime, check_weather, find_file_path
# from ..tools.custom_tools import check_prime, check_weather, find_file_path
# from src.tools.custom_tools import check_prime, check_weather, find_file_path\
try:
    from prompt_lib import SYSTEM_PROMPT
except Exception as e:
    from .prompt_lib import SYSTEM_PROMPT

import sys
import os

# Get the directory of the current file (agent.py)
current_dir = os.path.dirname(os.path.abspath(__file__))
# Navigate up two levels to 'src' and then into 'tools'
tools_dir = os.path.join(current_dir, '..', '..', 'tools')
# Add the tools directory to sys.path
sys.path.append(tools_dir)
from custom_tools import check_prime, check_weather, find_file_path, check_weather

from dotenv import load_dotenv
load_dotenv()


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
    model=LiteLlm(model="gemini-2.5-flash"), #gemini/
    description="An agent that either hands off tasks to specialized sub-agents or uses tools directly to accomplish the overall goal effectively.",
    instruction=SYSTEM_PROMPT,
    # before_agent_callback=update_agents_and_tools_before,
    # after_agent_callback=update_agents_and_tools_after,
    sub_agents=[job_agent],
    tools=[check_prime, check_weather, find_file_path],
)