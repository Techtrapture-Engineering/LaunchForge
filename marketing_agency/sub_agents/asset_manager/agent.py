"""Asset Manager Agent: responsible for verifying completeness and compiling final launch packages."""

from google.adk import Agent

from . import prompt

MODEL = "gemini-2.5-flash"

asset_manager_agent = Agent(
    model=MODEL,
    name="asset_manager_agent",
    instruction=prompt.ASSET_MANAGER_PROMPT,
    output_key="asset_manager_output",
)
