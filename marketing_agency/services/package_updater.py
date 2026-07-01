from typing import Dict, Any
import datetime
import os
import logging
from PIL import Image

logger = logging.getLogger(__name__)

class PackageUpdater:
    """
    Updates the MarketingCreativePackage assets after generation.
    """

    @staticmethod
    def inject_image_url(asset: Dict[str, Any], url: str) -> None:
        asset["image_url"] = url

    @staticmethod
    def update_generation_status(asset: Dict[str, Any], status: str) -> None:
        asset["generation_status"] = status

    @staticmethod
    def attach_generation_metadata(asset: Dict[str, Any], metadata: Dict[str, Any]) -> None:
        asset["generation_metadata"] = metadata

    @staticmethod
    def complete_asset(
        asset: Dict[str, Any], 
        file_path: str, 
        provider_name: str, 
        model_name: str, 
        generation_time_ms: int, 
        retry_count: int = 0,
        cache_status: str = "miss",
        prompt_hash: str = ""
    ) -> Dict[str, Any]:
        """
        Validates image and marks asset as completed with rich metadata.
        """
        # --- Image Validation (Task 8) ---
        is_valid = True
        error_msg = ""
        width, height = 0, 0
        file_size = 0

        if not os.path.exists(file_path):
            is_valid = False
            error_msg = "Image file does not exist."
        else:
            file_size = os.path.getsize(file_path)
            if file_size == 0:
                is_valid = False
                error_msg = "Image file size is 0 bytes."
            else:
                try:
                    with Image.open(file_path) as img:
                        img.verify() # Verify integrity
                    
                    # Re-open to get dimensions since verify() doesn't always populate it reliably
                    with Image.open(file_path) as img:
                        width, height = img.size
                        
                    # Basic extension check
                    if not file_path.lower().endswith(('.png', '.jpg', '.jpeg')):
                        is_valid = False
                        error_msg = "Invalid image extension."
                        
                    # Aspect ratio check could be added here if needed, but strict pixel matching is hard due to model variances
                except Exception as e:
                    is_valid = False
                    error_msg = f"PIL failed to open or verify image: {e}"

        if not is_valid:
            logger.error(f"[VALIDATION FAILED] {file_path}: {error_msg}")
            return PackageUpdater.fail_asset(
                asset, 
                error_msg, 
                provider_name, 
                model_name, 
                retry_count
            )

        # --- Completion Updates (Task 2) ---
        PackageUpdater.inject_image_url(asset, file_path)
        PackageUpdater.update_generation_status(asset, "completed")
        
        metadata = {
            "provider": provider_name,
            "model": model_name,
            "status": "completed",
            "generated_at": datetime.datetime.now().isoformat(),
            "generation_time_ms": generation_time_ms,
            "retry_count": retry_count,
            "cache_status": cache_status,
            "prompt_hash": prompt_hash,
            "image_width": width,
            "image_height": height,
            "file_size_bytes": file_size,
            "storage_path": file_path,
            "storage_backend": "local"
        }
        PackageUpdater.attach_generation_metadata(asset, metadata)
        return asset

    @staticmethod
    def fail_asset(
        asset: Dict[str, Any], 
        error_message: str, 
        provider_name: str = "unknown", 
        model_name: str = "unknown", 
        retry_count: int = 0
    ) -> Dict[str, Any]:
        """
        Helper to mark an asset as failed and store rich metadata.
        """
        PackageUpdater.update_generation_status(asset, "failed")
        asset["image_url"] = ""
        
        metadata = {
            "provider": provider_name,
            "model": model_name,
            "status": "failed",
            "error": error_message,
            "generated_at": datetime.datetime.now().isoformat(),
            "retry_count": retry_count
        }
        PackageUpdater.attach_generation_metadata(asset, metadata)
        return asset
