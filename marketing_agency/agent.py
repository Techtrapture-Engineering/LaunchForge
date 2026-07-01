"""Marketing Coordinator Agent: orchestrates the LaunchForge multi-agent system."""

from google.adk.agents import LlmAgent
from google.adk.tools.agent_tool import AgentTool

from . import prompt
from .sub_agents.launch_wizard import launch_wizard_agent

from .sub_agents.branding_studio import branding_studio_agent

from .sub_agents.website_generator import website_generator_agent

from .sub_agents.linkedin_generator import linkedin_generator_agent

from .sub_agents.marketing_image import marketing_image_agent

from .sub_agents.asset_manager import asset_manager_agent

from .callbacks import save_agent_output

MODEL = "gemini-2.5-flash"

marketing_coordinator = LlmAgent(
    name="marketing_coordinator",
    model=MODEL,
    description=(
        "Orchestrate LaunchForge platform capabilities. Coordinate launch workflows "
        "by delegating to Launch Wizard and other future marketing agents."
    ),
    instruction=prompt.COORDINATOR_PROMPT,
    after_model_callback=save_agent_output,
    tools=[
        AgentTool(agent=launch_wizard_agent),
        AgentTool(agent=branding_studio_agent),
        # Website Generator temporarily disabled for MVP stabilization
        # AgentTool(agent=website_generator_agent),
        AgentTool(agent=linkedin_generator_agent),
        AgentTool(agent=marketing_image_agent),
        # Asset Manager validation replaced by LaunchValidationService
        # AgentTool(agent=asset_manager_agent),
    ]
)

root_agent = marketing_coordinator  
