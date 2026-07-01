import os

PROJECT_ID = os.getenv("LAUNCHFORGE_PROJECT_ID", "tt-labs-001")
LOCATION = os.getenv("LAUNCHFORGE_LOCATION", "us-central1")
IMAGEN_MODEL = os.getenv("LAUNCHFORGE_IMAGEN_MODEL", "publishers/google/models/imagen-4.0-fast-generate-001")
DEFAULT_IMAGE_COUNT = 1
DEFAULT_ASPECT_RATIO = "16:9"

# Retry Configuration
MAX_RETRIES = int(os.getenv("LAUNCHFORGE_MAX_RETRIES", "3"))
INITIAL_RETRY_DELAY = int(os.getenv("LAUNCHFORGE_INITIAL_RETRY_DELAY", "1"))

# Caching Configuration
CACHE_ENABLED = os.getenv("LAUNCHFORGE_CACHE_ENABLED", "True").lower() == "true"
