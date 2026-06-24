from abc import ABC, abstractmethod
from typing import Dict, Any, List

class BaseImageProvider(ABC):
    """
    Abstract base class for all image generation providers.
    Future providers must inherit from this class and implement its methods.
    """

    @abstractmethod
    def provider_name(self) -> str:
        """Return the name of the provider."""
        pass

    @abstractmethod
    def health_check(self) -> bool:
        """Verify the provider is reachable and ready to generate images."""
        pass

    @abstractmethod
    def generate_image(self, asset: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate a single image based on the provided asset specification.
        Returns a dictionary containing the generation status and payload.
        """
        pass

    @abstractmethod
    def generate_batch(self, assets: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Generate multiple images based on a list of asset specifications.
        Returns a list of dictionaries containing the generation status and payload for each.
        """
        pass
