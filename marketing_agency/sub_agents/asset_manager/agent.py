"""Asset Manager Agent: responsible for verifying completeness and compiling final launch packages."""

from google.adk import Agent

from . import prompt
from ...callbacks import save_agent_output

MODEL = "gemini-2.5-flash"

def asset_manager_instruction(ctx) -> str:
    state = ctx.state
    print("ASSET MANAGER INPUTS")
    print("launch_wizard_output exists:", bool(state.get("launch_wizard_output")))
    print("branding_studio_output exists:", bool(state.get("branding_studio_output")))
    print("linkedin_generator_output exists:", bool(state.get("linkedin_generator_output")))
    print("marketing_image_output exists:", bool(state.get("marketing_image_output")))
    print("launch_wizard_output_generated == True:", state.get("launch_wizard_output_generated") == True)
    print("branding_studio_output_generated == True:", state.get("branding_studio_output_generated") == True)
    print("linkedin_generator_output_generated == True:", state.get("linkedin_generator_output_generated") == True)
    print("marketing_image_output_generated == True:", state.get("marketing_image_output_generated") == True)

    present_keys = []
    if state.get("launch_wizard_output"): present_keys.append("launch_wizard_output")
    if state.get("branding_studio_output"): present_keys.append("branding_studio_output")
    if state.get("linkedin_generator_output"): present_keys.append("linkedin_generator_output")
    if state.get("marketing_image_output"): present_keys.append("marketing_image_output")

    injected_context = f"""
--- ACTUAL CONTEXT INJECTED ---

KEYS PRESENT IN SESSION STATE:
{chr(10).join(['* ' + k for k in present_keys]) if present_keys else 'None'}

VALUES:
launch_wizard_output: {state.get("launch_wizard_output", "MISSING")}
branding_studio_output: {state.get("branding_studio_output", "MISSING")}
linkedin_generator_output: {state.get("linkedin_generator_output", "MISSING")}
marketing_image_output: {state.get("marketing_image_output", "MISSING")}
"""
    print("\n[AssetManager Internal Log] Received Context:")
    print(injected_context)
    return prompt.ASSET_MANAGER_PROMPT + injected_context


asset_manager_agent = Agent(
    model=MODEL,
    name="asset_manager_agent",
    instruction=asset_manager_instruction,
    output_key="asset_manager_output",
    after_model_callback=save_agent_output,
)

