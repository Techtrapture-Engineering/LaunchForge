import sys
import pathlib

# Ensure we can import from the marketing_agency directory
sys.path.append(str(pathlib.Path(__file__).parent.parent))

from marketing_agency.services.launch_validation_service import LaunchValidationService

def run_test():
    print("=============================================")
    print("[TEST] LaunchValidationService Execution")
    print("=============================================")
    
    # 1. Full state
    full_state = {
        "launch_wizard_output_generated": True,
        "branding_studio_output_generated": True,
        "linkedin_generator_output_generated": True,
        "marketing_image_output_generated": True
    }
    
    validator = LaunchValidationService()
    result = validator.validate(full_state)
    
    if result["launch_readiness_score"] != 100:
        print("[FAILED] Score was not 100 for full state.")
        sys.exit(1)
        
    print(f"       -> Full State Score: {result['launch_readiness_score']}")
    
    # 2. Missing state
    partial_state = {
        "launch_wizard_output_generated": True,
        "branding_studio_output_generated": True
    }
    
    result = validator.validate(partial_state)
    
    if result["launch_readiness_score"] != 50:
        print("[FAILED] Score was not 50 for partial state.")
        sys.exit(1)
        
    if "LinkedInLaunchPackage" not in result["missing_assets"]:
        print("[FAILED] Missing asset not detected correctly.")
        sys.exit(1)
        
    print(f"       -> Partial State Score: {result['launch_readiness_score']}")
    print(f"       -> Missing Assets Detected: {result['missing_assets']}")
    
    print("\n[SUCCESS] Validation service executed correctly!")

if __name__ == "__main__":
    run_test()
