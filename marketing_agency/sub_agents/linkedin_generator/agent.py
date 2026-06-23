
"""LinkedIn Generator Agent: responsible for designing professional LinkedIn copy and calendars."""

from google.adk import Agent

from . import prompt
from ...callbacks import save_agent_output

MODEL = "gemini-2.5-flash"

linkedin_generator_agent = Agent(
    model=MODEL,
    name="linkedin_generator_agent",
    instruction=prompt.LINKEDIN_GENERATOR_PROMPT,
    output_key="linkedin_generator_output",
    after_model_callback=save_agent_output,
)
