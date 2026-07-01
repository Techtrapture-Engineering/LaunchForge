import json
from typing import Dict, Any, List
import time
import sys
import pathlib

# Ensure we can import the model
sys.path.append(str(pathlib.Path(__file__).parent.parent))
from models.final_launch_package import FinalLaunchPackage

class LaunchValidationService:
    """
    Pure Python validation service to determine Launch Readiness Score and Missing Assets.
    Replaces LLM-based Asset Manager for deterministic and fast execution.
    """

    def __init__(self):
        self._score = 0
        self._missing = []

    def validate(self, state: Dict[str, Any]) -> Dict[str, Any]:
        print("\n[VALIDATOR] Starting Launch Validation...")
        start_time = time.time()
        
        self.missing_assets(state)
        self.calculate_score()
        
        # Extract analytics from marketing_image_output
        marketing_data = state.get("marketing_image_output")
        package_dict = self.build_final_package(marketing_data)
        
        execution_time = (time.time() - start_time) * 1000
        print(f"[VALIDATOR] Validation completed in {execution_time:.2f} ms")
        
        return package_dict

    def missing_assets(self, state: Dict[str, Any]):
        self._missing = []
        
        print("[VALIDATOR] Checking Launch Wizard...")
        if not state.get("launch_wizard_output_generated"):
            self._missing.append("ProjectBrief")

        print("[VALIDATOR] Checking Branding...")
        if not state.get("branding_studio_output_generated"):
            self._missing.append("BrandIdentityPackage")

        print("[VALIDATOR] Checking LinkedIn...")
        if not state.get("linkedin_generator_output_generated"):
            self._missing.append("LinkedInLaunchPackage")

        print("[VALIDATOR] Checking Marketing Images...")
        if not state.get("marketing_image_output_generated"):
            self._missing.append("MarketingCreativePackage")
            
        print(f"[VALIDATOR] Missing Assets: {self._missing}")

    def calculate_score(self):
        # Base logic: 100 - (missing count * 25)
        # Each required asset is worth 25 points
        score = 100 - (len(self._missing) * 25)
        self._score = max(0, score)
        print(f"[VALIDATOR] Launch Readiness Score: {self._score}")

    def build_final_package(self, marketing_data: str) -> Dict[str, Any]:
        total_assets = 0
        generated_assets = 0
        failed_assets = 0
        cache_hits = 0
        cache_misses = 0
        asset_summary = []
        
        if marketing_data:
            try:
                pkg = json.loads(marketing_data)
                assets = pkg.get("assets", [])
                total_assets = len(assets)
                
                for a in assets:
                    status = a.get("generation_status")
                    meta = a.get("generation_metadata", {})
                    
                    if status == "completed":
                        generated_assets += 1
                    elif status == "failed":
                        failed_assets += 1
                        
                    if meta.get("cache_status") == "hit":
                        cache_hits += 1
                    elif meta.get("cache_status") == "miss":
                        cache_misses += 1
                        
                    asset_summary.append({
                        "asset_id": a.get("asset_id"),
                        "asset_type": a.get("asset_type"),
                        "status": status,
                        "url": a.get("image_url")
                    })
            except Exception:
                pass
                
        warnings = []
        if self._score < 100:
            warnings.append("Missing critical launch dependencies.")
        if failed_assets > 0:
            warnings.append(f"{failed_assets} image asset(s) failed generation.")
            
        recommendations = []
        if self._score < 100:
            recommendations.append(f"Generate missing assets: {', '.join(self._missing)}")
        if failed_assets > 0:
            recommendations.append("Review failure logs and retry failed image generations.")
            
        return {
            "launch_readiness_score": self._score,
            "total_assets": total_assets,
            "generated_assets": generated_assets,
            "failed_assets": failed_assets,
            "cache_hits": cache_hits,
            "cache_misses": cache_misses,
            "download_package": "launch_package.zip",
            "asset_summary": asset_summary,
            "warnings": warnings,
            "recommendations": recommendations,
            "launch_checklist": [
                {"name": "ProjectBrief", "status": "missing" if "ProjectBrief" in self._missing else "completed"},
                {"name": "BrandIdentityPackage", "status": "missing" if "BrandIdentityPackage" in self._missing else "completed"},
                {"name": "LinkedInLaunchPackage", "status": "missing" if "LinkedInLaunchPackage" in self._missing else "completed"},
                {"name": "MarketingCreativePackage", "status": "missing" if "MarketingCreativePackage" in self._missing else "completed"}
            ]
        }
