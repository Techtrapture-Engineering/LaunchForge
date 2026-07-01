import os
import json
import shutil
import logging
import zipfile
from typing import Dict, Any

logger = logging.getLogger(__name__)

class ExportService:
    """
    Handles creating the final downloadable launch_package, exporting assets,
    generating analytics, manifests, and ZIP packaging.
    """

    def __init__(self, output_dir: str = "launch_package"):
        self.output_dir = output_dir
        
        # Subdirectories mapping based on platform/aspect ratio
        self.subdirs = {
            "Website": "website",
            "LinkedIn": "linkedin",
            "Instagram": "instagram",
            "Cross-platform": "mockups"
        }

    def generate_export_package(self, package: Dict[str, Any]) -> tuple:
        """
        Creates the launch_package directory structure, copies assets, generates metadata,
        and returns (zip_path, updated_package) where updated_package contains relative preview image URLs.
        """
        logger.info("[ExportService] Starting Export Package generation...")
        
        # Create base directory and subdirectories
        os.makedirs(self.output_dir, exist_ok=True)
        for d in self.subdirs.values():
            os.makedirs(os.path.join(self.output_dir, "images", d), exist_ok=True)
        os.makedirs(os.path.join(self.output_dir, "metadata"), exist_ok=True)
        
        assets = package.get("assets", [])
        
        copied_assets = self._copy_assets(assets)
        self._generate_analytics(copied_assets)
        self._generate_manifest(copied_assets)
        self._generate_readme(copied_assets)
        
        zip_path = self._create_zip()
        logger.info(f"[ExportService] Export complete: {zip_path}")
        
        package["assets"] = copied_assets
        return zip_path, package

    def _copy_assets(self, assets: list) -> list:
        logger.info("[ExportService] Copying assets to export directory...")
        processed_assets = []
        
        for asset in assets:
            if asset.get("generation_status") != "completed":
                processed_assets.append(asset)
                continue
                
            source_path = asset.get("image_url", "")
            if not source_path or not os.path.exists(source_path):
                logger.warning(f"[ExportService] Asset {asset.get('asset_id')} missing source file at {source_path}")
                processed_assets.append(asset)
                continue
                
            platform = asset.get("platform", "Website")
            folder = self.subdirs.get(platform, "website")
            
            # Maintain deterministic filename from cache
            filename = os.path.basename(source_path)
            dest_dir = os.path.join(self.output_dir, "images", folder)
            dest_path = os.path.join(dest_dir, filename)
            
            # Avoid duplicate copies if exists
            if not os.path.exists(dest_path):
                shutil.copy2(source_path, dest_path)
                logger.info(f"[ExportService] Copied {filename} to {dest_dir}")
            else:
                logger.info(f"[ExportService] {filename} already exists in {dest_dir}, skipping copy.")
                
            # Create a shallow copy and update the image_url to the relative preview path (Task 5)
            asset_copy = asset.copy()
            asset_copy["image_url"] = os.path.join("images", folder, filename).replace("\\", "/")
            processed_assets.append(asset_copy)
            
        return processed_assets

    def _generate_analytics(self, assets: list):
        logger.info("[ExportService] Generating analytics report...")
        total = len(assets)
        successes = [a for a in assets if a.get("generation_status") == "completed"]
        failures = [a for a in assets if a.get("generation_status") == "failed"]
        
        cache_hits = len([a for a in successes if a.get("generation_metadata", {}).get("cache_status") == "hit"])
        cache_misses = len([a for a in successes if a.get("generation_metadata", {}).get("cache_status") == "miss"])
        
        times = [a.get("generation_metadata", {}).get("generation_time_ms", 0) for a in successes if a.get("generation_metadata", {}).get("cache_status") == "miss"]
        
        avg_time = sum(times) / len(times) if times else 0
        fastest = min(times) if times else 0
        slowest = max(times) if times else 0
        
        # Throughput: Images per minute based on average time
        throughput = (60000 / avg_time) if avg_time > 0 else 0
        
        success_pct = (len(successes) / total * 100) if total else 0
        failure_pct = (len(failures) / total * 100) if total else 0
        
        report = {
            "total_assets": total,
            "successful_generations": len(successes),
            "failed_generations": len(failures),
            "success_rate_percent": round(success_pct, 2),
            "failure_rate_percent": round(failure_pct, 2),
            "cache_metrics": {
                "hits": cache_hits,
                "misses": cache_misses
            },
            "timing_metrics_ms": {
                "average_generation_time": round(avg_time, 2),
                "fastest_generation": fastest,
                "slowest_generation": slowest,
                "estimated_throughput_per_minute": round(throughput, 2)
            }
        }
        
        report_path = os.path.join(self.output_dir, "metadata", "generation_report.json")
        with open(report_path, "w") as f:
            json.dump(report, f, indent=2)

    def _generate_manifest(self, assets: list):
        logger.info("[ExportService] Generating manifest...")
        from datetime import datetime
        manifest = {
            "project": "LaunchForge Project",
            "generated": datetime.now().isoformat(),
            "provider": "Imagen",
            "version": "1.0",
            "assets": assets
        }
        
        manifest_path = os.path.join(self.output_dir, "metadata", "manifest.json")
        with open(manifest_path, "w") as f:
            json.dump(manifest, f, indent=2)

    def _generate_readme(self, assets: list):
        logger.info("[ExportService] Generating README...")
        from datetime import datetime
        
        total = len(assets)
        platforms = list(set([a.get("platform", "Unknown") for a in assets]))
        
        content = f"""# Launch Package

**Generated:** {datetime.now().strftime('%Y-%m-%d')}
**Provider:** Imagen
**Total Assets:** {total}

## Targeted Platforms
"""
        for p in platforms:
            content += f"- {p}\n"
            
        content += "\n**Launch Ready:** YES\n"
        
        readme_path = os.path.join(self.output_dir, "README.md")
        with open(readme_path, "w") as f:
            f.write(content)

    def _create_zip(self) -> str:
        logger.info("[ExportService] Creating ZIP archive...")
        zip_filename = "launch_package.zip"
        
        with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(self.output_dir):
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, os.path.dirname(self.output_dir))
                    zipf.write(file_path, arcname)
                    
        return zip_filename
