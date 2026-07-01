import logging
import traceback
import hashlib
from typing import Dict, Any

from .provider_factory import ProviderFactory
from ..storage.local_storage import LocalStorage
from .package_updater import PackageUpdater
from .prompt_optimizer import PromptOptimizer
from .. import config

logger = logging.getLogger(__name__)

class ImageGenerationService:
    """
    Orchestrates the image generation workflow:
    Optimizes prompt -> Generates Image -> Saves to Storage -> Updates Package
    """

    def __init__(self, provider_name: str = "imagen"):
        self.provider = ProviderFactory.get_provider(provider_name)
        self.storage = LocalStorage()
        self.optimizer = PromptOptimizer()
        self.updater = PackageUpdater()

    def generate_asset(self, asset: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generates a single asset using the assigned provider and storage.
        Includes deterministic prompt caching and error handling.
        """
        asset_id = asset.get("asset_id", "unknown_asset")
        asset_type = asset.get("asset_type", "Unknown Asset")
        
        try:
            # Step 1: Optimize the prompt
            # Preserve the original prompt to avoid re-optimizing an already optimized prompt
            base_prompt = asset.get("base_prompt") or asset.get("prompt", "")
            asset["base_prompt"] = base_prompt
            
            style_profile = asset.get("style_profile", "startup")
            quality_level = asset.get("quality_level", "standard")
            brand_guidelines = asset.get("brand_guidelines", {})
            
            optimized_prompt = self.optimizer.optimize_prompt(base_prompt, style_profile, quality_level, brand_guidelines)
            asset["prompt"] = optimized_prompt
            asset["negative_prompt"] = self.optimizer.generate_negative_prompt()

            # Smart Caching: generate deterministic hash
            hash_input = f"{optimized_prompt}:{asset.get('aspect_ratio', config.DEFAULT_ASPECT_RATIO)}:{style_profile}:{quality_level}"
            prompt_hash = hashlib.sha256(hash_input.encode("utf-8")).hexdigest()
            logger.info(f"[ImageGenerationService] Prompt hash generated: {prompt_hash}")
            
            # The cache key should be the hash
            cache_file_id = f"cache_{prompt_hash}"
            
            if config.CACHE_ENABLED and self.storage.exists(cache_file_id):
                logger.info(f"[ImageGenerationService] Cache HIT for {asset_type} ({cache_file_id})")
                file_path = self.storage._get_path(cache_file_id).absolute()
                return self.updater.complete_asset(
                    asset, 
                    str(file_path), 
                    self.provider.provider_name(), 
                    config.IMAGEN_MODEL, 
                    generation_time_ms=0,
                    retry_count=0,
                    cache_status="hit",
                    prompt_hash=prompt_hash
                )
            
            logger.info(f"[ImageGenerationService] Cache MISS for {asset_type}. Proceeding to generate.")

            # Step 2: Generate the image via the provider
            logger.info(f"[ImageGenerationService] Generation start for {asset_id}")
            response = self.provider.generate_image(asset)
            
            # Step 3: Save to storage
            logger.info("[ImageGenerationService] Saving image...")
            # Detect whether the response provided a Vertex Image or raw bytes
            data_to_save = response.get("vertex_image") or response.get("mock_image_data")
            
            # Save using the cache_file_id instead of the random asset_id so it can be found later
            file_path = self.storage.save(cache_file_id, data_to_save)
            logger.info(f"[ImageGenerationService] Storage path: {file_path}")

            # Step 4: Update the package asset
            logger.info("[ImageGenerationService] Updating package...")
            generation_time_ms = response.get("generation_time_ms", 0)
            retry_count = response.get("retry_count", 0)
            
            completed_asset = self.updater.complete_asset(
                asset, 
                file_path, 
                self.provider.provider_name(),
                config.IMAGEN_MODEL,
                generation_time_ms,
                retry_count,
                cache_status="miss",
                prompt_hash=prompt_hash
            )
            
            logger.info(f"[ImageGenerationService] {asset_type} completed successfully")
            return completed_asset

        except Exception as e:
            logger.error(f"[ImageGenerationService] Failed to generate asset {asset_id}. Failure reason: {str(e)}")
            logger.exception(e)
            return self.updater.fail_asset(
                asset, 
                error_message=str(e),
                provider_name=self.provider.provider_name(),
                model_name=config.IMAGEN_MODEL,
                retry_count=config.MAX_RETRIES # Assume exhausted retries if an exception bubbled up here
            )

    def generate_package(self, package: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generates all assets in a MarketingCreativePackage.
        """
        assets = package.get("assets", [])
        updated_assets = []
        for asset in assets:
            updated_assets.append(self.generate_asset(asset))
        
        package["assets"] = updated_assets
        return package
