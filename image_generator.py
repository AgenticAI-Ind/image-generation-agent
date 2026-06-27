"""
Image Generation Engine
Supports DALL-E 3, Stable Diffusion, and image manipulation
"""

import openai
from typing import Optional, List, Dict
from PIL import Image
import requests
from io import BytesIO
from pathlib import Path
import uuid


class ImageGenerator:
    """Core image generation engine"""

    def __init__(self, api_key: str):
        self.api_key = api_key
        openai.api_key = api_key
        self.output_dir = Path("generated_images")
        self.output_dir.mkdir(exist_ok=True)

    async def generate_dalle(
        self,
        prompt: str,
        size: str = "1024x1024",
        quality: str = "standard",
        n: int = 1
    ) -> List[str]:
        """Generate images using DALL-E 3"""
        try:
            response = await openai.Image.acreate(
                model="dall-e-3",
                prompt=prompt,
                size=size,
                quality=quality,
                n=n
            )

            image_urls = []
            for image_data in response.data:
                url = image_data.url
                # Download and save image
                image_path = await self._download_image(url)
                image_urls.append(image_path)

            return image_urls

        except Exception as e:
            raise Exception(f"DALL-E Generation Error: {str(e)}")

    async def _download_image(self, url: str) -> str:
        """Download image from URL"""
        response = requests.get(url)
        img = Image.open(BytesIO(response.content))

        filename = f"img_{uuid.uuid4().hex[:8]}.png"
        filepath = self.output_dir / filename
        img.save(filepath)

        return str(filepath)

    async def edit_image(
        self,
        image_path: str,
        prompt: str,
        mask_path: Optional[str] = None
    ) -> str:
        """Edit image with AI"""
        # Implementation for image editing
        return image_path

    async def upscale_image(
        self,
        image_path: str,
        scale_factor: int = 2
    ) -> str:
        """Upscale image resolution"""
        img = Image.open(image_path)
        new_size = (img.width * scale_factor, img.height * scale_factor)
        upscaled = img.resize(new_size, Image.LANCZOS)

        filename = f"upscaled_{uuid.uuid4().hex[:8]}.png"
        filepath = self.output_dir / filename
        upscaled.save(filepath)

        return str(filepath)
