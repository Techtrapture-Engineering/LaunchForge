import sys
import pathlib

# Ensure we can import from the marketing_agency directory
sys.path.append(str(pathlib.Path(__file__).parent.parent))

from marketing_agency.services.image_generation_service import ImageGenerationService

def run_test():
    print("[INFO] Starting standalone image generation pipeline test")
    
    # 1. Setup mock MarketingCreativePackage input
    mock_package = {
        "assets": [
            {
                "asset_id": "hero_banner",
                "asset_type": "Hero Banner",
                "platform": "Website",
                "title": "FitGenie Main Hero",
                "priority": "high",
                "aspect_ratio": "16:9",
                "style_profile": "fitness_brand",
                "quality_level": "premium",
                "prompt": "Athletic woman running on a neon lit track",
                "brand_guidelines": {"color_palette": ["#00FF00", "#000000"]},
                "generation_status": "pending_generation"
            },
            {
                "asset_id": "linkedin_launch",
                "asset_type": "LinkedIn Launch Post",
                "platform": "LinkedIn",
                "title": "Launch Announcement",
                "priority": "high",
                "aspect_ratio": "21:9",
                "style_profile": "premium_saas",
                "quality_level": "standard",
                "prompt": "Professional corporate graphic with glowing stats",
                "brand_guidelines": {"brand_style": "Corporate tech"},
                "generation_status": "pending_generation"
            },
            {
                "asset_id": "instagram_creative",
                "asset_type": "Instagram Promotional Creative",
                "platform": "Instagram",
                "title": "Promo 1",
                "priority": "medium",
                "aspect_ratio": "4:5",
                "style_profile": "fitness_brand",
                "quality_level": "standard",
                "prompt": "Close up of weights in gym",
                "brand_guidelines": {},
                "generation_status": "pending_generation"
            },
            {
                "asset_id": "product_mockup",
                "asset_type": "Product Mockup",
                "platform": "Website",
                "title": "App Mockup",
                "priority": "medium",
                "aspect_ratio": "1:1",
                "style_profile": "startup",
                "quality_level": "enterprise",
                "prompt": "Smartphone showing fitness dashboard",
                "brand_guidelines": {},
                "generation_status": "pending_generation"
            }
        ]
    }
    
    # 2. Instantiate the service
    print("[INFO] Initializing ImageGenerationService")
    service = ImageGenerationService(provider_name="imagen")
    
    # 3. Generate the package
    print("[INFO] Generating package...")
    updated_package = service.generate_package(mock_package)
    
    # 4. Verification
    print("[INFO] Verification Results:")
    all_success = True
    for asset in updated_package["assets"]:
        asset_id = asset["asset_id"]
        status = asset["generation_status"]
        url = asset.get("image_url", "")
        
        print(f"  Asset: {asset_id}")
        print(f"    Status: {status}")
        print(f"    URL: {url}")
        
        # Check if the file actually exists
        if url and pathlib.Path(url).exists():
            print("    File verified on disk: True")
        else:
            print("    File verified on disk: FALSE")
            all_success = False
            
        if status != "completed":
            all_success = False
            
    if all_success:
        print("\n[SUCCESS] Test completed. All assets generated and stored locally.")
    else:
        print("\n[FAILED] Test failed. Some assets were not completed or saved correctly.")
        sys.exit(1)

if __name__ == "__main__":
    run_test()
