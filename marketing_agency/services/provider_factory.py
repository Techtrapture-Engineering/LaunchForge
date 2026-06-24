from .base_image_provider import BaseImageProvider
from .imagen_provider import ImagenProvider

class ProviderFactory:
    """
    Factory class to instantiate the appropriate image generation provider.
    """

    @staticmethod
    def get_provider(provider_name: str) -> BaseImageProvider:
        """
        Returns an instance of the requested provider.
        Raises ValueError if the provider is not supported.
        """
        if provider_name.lower() == "imagen":
            return ImagenProvider()
        else:
            raise ValueError(f"Unsupported provider requested: {provider_name}. Available: ['imagen']")
