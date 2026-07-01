import sys
import pathlib
import time

# Ensure we can import from the marketing_agency directory
sys.path.append(str(pathlib.Path(__file__).parent.parent))

from marketing_agency.services.image_generation_service import ImageGenerationService

def run_test():
    print("========================================")
    print("[TEST] LaunchForge Vertex AI Integration")
    print("========================================")
    
    # 1. Setup mock MarketingCreativePackage input
    mock_package = {
        "assets": [
            {
                "asset_id": f"test_hero_{int(time.time())}",
                "asset_type": "Hero Banner",
                "platform": "Website",
                "title": "FitGenie Main Hero",
                "priority": "high",
                "aspect_ratio": "16:9",
                "style_profile": "fitness_brand",
                "quality_level": "premium",
                "prompt": "Athletic woman running on a neon lit track",
                "negative_prompt": "blurry, low quality",
                "brand_guidelines": {"color_palette": ["#00FF00", "#000000"]},
                "generation_status": "pending_generation"
            }
        ]
    }
    
    try:
        # 2. Instantiate the service
        print("\n[TEST] 1. Initializing ImageGenerationService")
        service = ImageGenerationService(provider_name="imagen")
        
        # 3. Generate the package (First pass - Real Generation)
        print("\n[TEST] 2. Generating package (Real Execution)...")
        updated_package = service.generate_package(mock_package)
        
        asset = updated_package["assets"][0]
        status = asset["generation_status"]
        url = asset.get("image_url", "")
        metadata = asset.get("generation_metadata", {})
        
        if status != "completed" or not pathlib.Path(url).exists():
            print("\n[FAILED] Asset generation failed or file not saved correctly.")
            sys.exit(1)
            
        print(f"       -> Status: {status}")
        print(f"       -> URL: {url}")
        print(f"       -> Metadata: {metadata}")
        
        # Validate rich metadata fields
        for field in ["provider", "model", "generated_at", "generation_time_ms", "aspect_ratio", "retry_count", "status"]:
            if field not in metadata:
                print(f"\n[FAILED] Missing metadata field: {field}")
                sys.exit(1)
        
        # 4. Generate the package (Second pass - Smart Cache via Hash)
        print("\n[TEST] 3. Generating package again (Testing Deterministic Smart Cache)...")
        
        # Reset status and simulate a different run with identical prompt parameters
        asset["generation_status"] = "pending_generation"
        asset["generation_metadata"] = {}
        
        cached_package = service.generate_package({"assets": [asset]})
        cached_asset = cached_package["assets"][0]
        
        cached_time = cached_asset.get("generation_metadata", {}).get("generation_time_ms")
        
        if cached_time != 0:
            print("\n[FAILED] Smart Cache failed. Generation time was not 0 ms.")
            sys.exit(1)
            
        print("       -> Smart cache hit successfully!")
        print(f"       -> Cached Metadata: {cached_asset['generation_metadata']}")
        
        print("\n[SUCCESS] All Vertex AI Integration tests passed.")
        
    except Exception as e:
        print(f"\n[ERROR] Test failed with exception: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    run_test()
