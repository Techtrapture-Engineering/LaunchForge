import uuid
import time
import logging
from typing import Dict, Any, List
from .base_image_provider import BaseImageProvider
from .. import config

logger = logging.getLogger(__name__)

class ImagenProvider(BaseImageProvider):
    """
    Production-ready implementation of the Vertex AI Imagen provider.
    Initializes lazily and delegates image orchestration to the ImageGenerationService.
    """

    def __init__(self):
        self.model = None
        self._is_initialized = False

    def provider_name(self) -> str:
        return "imagen"

    def _lazy_init(self):
        if not self._is_initialized:
            logger.info("[ImagenProvider] Initializing ImagenProvider")
            import vertexai
            vertexai.init(project=config.PROJECT_ID, location=config.LOCATION)
            self._is_initialized = True
            
        if self.model is None:
            logger.info("[ImagenProvider] Loading Vertex model...")
            from vertexai.vision_models import ImageGenerationModel
            self.model = ImageGenerationModel.from_pretrained(config.IMAGEN_MODEL)

    def health_check(self) -> bool:
        try:
            self._lazy_init()
            return True
        except Exception:
            return False

    def generate_image(self, asset: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate a single image using Vertex AI Imagen.
        """
        self._lazy_init()
        
        prompt = asset.get("prompt", "High quality image")
        negative_prompt = asset.get("negative_prompt", "")
        aspect_ratio = asset.get("aspect_ratio", config.DEFAULT_ASPECT_RATIO)
        asset_id = asset.get("asset_id", str(uuid.uuid4()))
        asset_type = asset.get("asset_type", "Unknown Asset")
        
        logger.info(f"[ImagenProvider] Generating {asset_type}...")
        start_time = time.time()
        
        import inspect
        from google.api_core.exceptions import GoogleAPIError
        from requests.exceptions import Timeout, ConnectionError
        
        # Check if negative_prompt is supported
        sig = inspect.signature(self.model.generate_images)
        kwargs = {
            "prompt": prompt,
            "number_of_images": config.DEFAULT_IMAGE_COUNT,
            "language": "en",
            "aspect_ratio": aspect_ratio
        }
        
        if "negative_prompt" in sig.parameters and negative_prompt:
            kwargs["negative_prompt"] = negative_prompt
            
        retries = 0
        delay = config.INITIAL_RETRY_DELAY
        last_exception = None
        
        while retries <= config.MAX_RETRIES:
            try:
                images = self.model.generate_images(**kwargs)
                generation_time_ms = int((time.time() - start_time) * 1000)
                logger.info(f"[ImagenProvider] Generation completed in {generation_time_ms} ms")
                return {
                    "status": "success",
                    "provider": self.provider_name(),
                    "asset_id": asset_id,
                    "vertex_image": images[0],
                    "generation_time_ms": generation_time_ms,
                    "retry_count": retries
                }
            except GoogleAPIError as e:
                status_code = getattr(e, "code", getattr(e, "grpc_status_code", None))
                if status_code in [429, 500, 503, 504]:
                    last_exception = e
                    logger.warning(f"[ImagenProvider] Transient failure ({status_code}): {e}. Retry {retries + 1}/{config.MAX_RETRIES} in {delay}s...")
                    time.sleep(delay)
                    retries += 1
                    delay *= 2
                else:
                    logger.error(f"[ImagenProvider] Fatal API Error: {e}")
                    raise e
            except (Timeout, ConnectionError) as e:
                last_exception = e
                logger.warning(f"[ImagenProvider] Network failure: {e}. Retry {retries + 1}/{config.MAX_RETRIES} in {delay}s...")
                time.sleep(delay)
                retries += 1
                delay *= 2
            except TypeError as e:
                if "negative_prompt" in kwargs:
                    logger.warning(f"[ImagenProvider] negative_prompt not supported by SDK. Retrying without it.")
                    del kwargs["negative_prompt"]
                    continue
                raise e
            except Exception as e:
                logger.exception(f"[ImagenProvider] Unexpected failure: {e}")
                raise e
                
        raise Exception(f"Max retries exceeded. Last error: {last_exception}")

    def generate_batch(self, assets: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Return mock responses simulating a successful batch generation.
        """
        return [self.generate_image(asset) for asset in assets]
