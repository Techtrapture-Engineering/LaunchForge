"""Website Generator Agent: responsible for designing website strategies and Antigravity prompts."""

from google.adk import Agent

from . import prompt
from ...callbacks import save_agent_output

MODEL = "gemini-2.5-flash"

website_generator_agent = Agent(
    model=MODEL,
    name="website_generator_agent",
    instruction=prompt.WEBSITE_GENERATOR_PROMPT,
    output_key="website_generator_output",
    after_model_callback=save_agent_output,
)
