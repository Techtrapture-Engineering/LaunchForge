"""Branding Studio Agent: responsible for refining and building the Brand Identity Package."""

from google.adk import Agent

from . import prompt
from ...callbacks import save_agent_output

MODEL = "gemini-2.5-flash"

branding_studio_agent = Agent(
    model=MODEL,
    name="branding_studio_agent",
    instruction=prompt.BRANDING_STUDIO_PROMPT,
    output_key="branding_studio_output",
    after_model_callback=save_agent_output,
)
