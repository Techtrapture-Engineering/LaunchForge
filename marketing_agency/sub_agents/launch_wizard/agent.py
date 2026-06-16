"""Launch Wizard Agent: responsible for interviewing the user and building a project brief."""

from google.adk import Agent

from . import prompt

MODEL = "gemini-2.5-flash"

launch_wizard_agent = Agent(
    model=MODEL,
    name="launch_wizard_agent",
    instruction=prompt.LAUNCH_WIZARD_PROMPT,
    output_key="launch_wizard_output",
)
