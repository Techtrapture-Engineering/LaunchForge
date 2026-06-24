import uuid
from typing import Dict, Any, List
from .base_image_provider import BaseImageProvider

class ImagenProvider(BaseImageProvider):
    """
    Mock implementation of the Vertex AI Imagen provider.
    No real API calls or credentials are used.
    """

    def provider_name(self) -> str:
        return "imagen"

    def health_check(self) -> bool:
        return True

    def generate_image(self, asset: Dict[str, Any]) -> Dict[str, Any]:
        """
        Return a mock response simulating a successful generation.
        """
        return {
            "status": "success",
            "provider": self.provider_name(),
            "message": "mock generation",
            "asset_id": asset.get("asset_id", str(uuid.uuid4())),
            "image_data": b"mock_byte_data"
        }

    def generate_batch(self, assets: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Return mock responses simulating a successful batch generation.
        """
        return [self.generate_image(asset) for asset in assets]
