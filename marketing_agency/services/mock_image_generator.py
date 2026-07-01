from PIL import Image, ImageDraw
import io

class MockImageGenerator:
    """
    Generates placeholder PNG files for testing without hitting the Imagen API.
    """

    @staticmethod
    def generate_mock_image(asset_type: str, asset_id: str, aspect_ratio: str = "16:9") -> bytes:
        # Determine basic dimensions based on aspect ratio
        width, height = 800, 600
        if aspect_ratio == "16:9":
            width, height = 1600, 900
        elif aspect_ratio == "1:1":
            width, height = 1080, 1080
        elif aspect_ratio == "4:5":
            width, height = 1080, 1350
        elif aspect_ratio == "21:9":
            width, height = 2100, 900

        # Create a new image with a solid background
        image = Image.new('RGB', (width, height), color=(41, 128, 185))
        draw = ImageDraw.Draw(image)

        # Draw the required placeholder text
        text = f"LaunchForge\nAsset Type: {asset_type}\nAsset ID: {asset_id}"
        
        # Simple text positioning (using basic drawing for PIL without external fonts)
        # Using multiline_text since basic PIL supports it
        draw.multiline_text((50, 50), text, fill=(255, 255, 255), spacing=10)

        # Convert to bytes
        img_byte_arr = io.BytesIO()
        image.save(img_byte_arr, format='PNG')
        return img_byte_arr.getvalue()
