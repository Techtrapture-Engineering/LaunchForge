import os
import sys
import pathlib
from google.api_core.exceptions import GoogleAPIError

# Configuration
PROJECT_ID = "tt-labs-001"
LOCATION = "us-central1"
TEST_PROMPT = "A premium AI fitness startup hero banner, modern SaaS design, professional athletes, futuristic interface, blue and white branding, commercial marketing quality"
OUTPUT_DIR = "generated_assets"
OUTPUT_FILE = "test_hero_banner.png"

def main():
    try:
        print("[INFO] Initializing Vertex AI")
        # Local imports to ensure script fails cleanly if package is missing
        import vertexai
        from vertexai.vision_models import ImageGenerationModel
        
        # Initialize Vertex AI with the specified project and region
        vertexai.init(project=PROJECT_ID, location=LOCATION)
        
        print("[INFO] Loading Imagen model")
        # Load the Imagen 4 generation model explicitly
        model = ImageGenerationModel.from_pretrained("publishers/google/models/imagen-4.0-generate-001")
        
        print("[INFO] Generating image")
        # Generate exactly ONE image using the test prompt
        images = model.generate_images(
            prompt=TEST_PROMPT,
            number_of_images=1,
            language="en",
            aspect_ratio="16:9"
        )
        
        print("[INFO] Saving image")
        # Automatically create the generated_assets directory if it does not exist
        output_dir_path = pathlib.Path(OUTPUT_DIR)
        output_dir_path.mkdir(parents=True, exist_ok=True)
        
        # Construct the file path and save the generated image
        file_path = output_dir_path / OUTPUT_FILE
        images[0].save(location=str(file_path))
        
        print(f"[SUCCESS] Image saved to:\n{file_path.absolute()}")
        
    except ImportError as e:
        print(f"[ERROR] Failed to import Vertex AI SDK. Ensure 'google-cloud-aiplatform' is installed.\nDetails: {e}")
        sys.exit(1)
    except GoogleAPIError as e:
        print(f"[ERROR] Vertex API Failure. Verify your ADC authentication (gcloud auth application-default login), IAM permissions, and Billing.\nDetails: {e}")
        sys.exit(1)
    except PermissionError as e:
        print(f"[ERROR] File system permission error while trying to save the image.\nDetails: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"[ERROR] An unexpected error occurred.\nDetails: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
