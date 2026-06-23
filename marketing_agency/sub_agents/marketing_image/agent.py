"""Marketing Image Agent: responsible for designing high-fidelity creative prompts."""

from google.adk import Agent

from . import prompt
from ...callbacks import save_agent_output

MODEL = "gemini-2.5-flash"

marketing_image_agent = Agent(
    model=MODEL,
    name="marketing_image_agent",
    instruction=prompt.MARKETING_IMAGE_PROMPT,
    output_key="marketing_image_output",
    after_model_callback=save_agent_output,
)
