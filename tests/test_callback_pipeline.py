import sys
import pathlib
import json
import time

# Ensure we can import from the marketing_agency directory
sys.path.append(str(pathlib.Path(__file__).parent.parent))

from marketing_agency.callbacks import save_agent_output

class MockState(dict):
    def to_dict(self):
        return dict(self)

class MockContext:
    def __init__(self, agent_name, state):
        self.agent_name = agent_name
        self.state = state

def run_test():
    print("=============================================")
    print("[TEST] LaunchForge Callback Pipeline (Phase 4)")
    print("=============================================")
    
    # Simulate session state
    state = MockState()
    
    # 1. Marketing Image Agent returns a valid MarketingCreativePackage JSON string
    mock_json_output = json.dumps({
        "assets": [
            {
                "asset_id": f"test_callback_hero_{int(time.time())}",
                "asset_type": "Hero Banner",
                "platform": "Website",
                "title": "FitGenie Main Hero",
                "priority": "high",
                "aspect_ratio": "16:9",
                "style_profile": "startup",
                "quality_level": "premium",
                "prompt": "Athletic woman stretching outdoors",
                "negative_prompt": "blurry, low quality",
                "brand_guidelines": {},
                "generation_status": "pending_generation"
            }
        ]
    })
    
    # Mock LLM response
    class MockLLMResponse:
        def __init__(self, text):
            self.text = text
            
    # Mock kwargs passed to the callback
    mock_kwargs = {
        "callback_context": MockContext(agent_name="marketing_image_agent", state=state),
        "llm_response": MockLLMResponse(text=mock_json_output)
    }
    
    print("\n[TEST] 1. Invoking save_agent_output() for marketing_image_agent")
    # This will trigger the callback, which intercepts it and generates the images
    save_agent_output(**mock_kwargs)
    
    print("\n[TEST] 2. Verifying Session State")
    if "marketing_image_output" not in state:
        print("[FAILED] marketing_image_output not found in state.")
        sys.exit(1)
        
    output_string = state["marketing_image_output"]
    
    try:
        updated_package = json.loads(output_string)
    except json.JSONDecodeError:
        print("[FAILED] Output is not a valid JSON string.")
        sys.exit(1)
        
    assets = updated_package.get("assets", [])
    if not assets:
        print("[FAILED] No assets found in the updated package.")
        sys.exit(1)
        
    asset = assets[0]
    status = asset.get("generation_status")
    image_url = asset.get("image_url")
    
    if status != "completed" or not image_url:
        print(f"[FAILED] Asset was not completed successfully. Status: {status}")
        sys.exit(1)
        
    print("       -> Callback parsed JSON successfully")
    print("       -> ImageGenerationService invoked successfully")
    print("       -> Session state overwritten successfully")
    print(f"       -> Status: {status}")
    print(f"       -> URL: {image_url}")
    print("\n[SUCCESS] Callback Pipeline test passed! Asset Manager will receive enriched package.")

if __name__ == "__main__":
    run_test()
