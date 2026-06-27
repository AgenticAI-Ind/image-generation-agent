# 🎨 Image Generation Agent

Production-ready AI-powered image generation and manipulation agent using DALL-E, Stable Diffusion, and MidJourney APIs. Create, edit, and enhance images with natural language prompts.

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 🌟 Features

- **Text-to-Image**: Generate images from text descriptions
- **Image-to-Image**: Transform existing images with AI
- **Image Editing**: Inpainting, outpainting, and modifications
- **Style Transfer**: Apply artistic styles to images
- **Image Upscaling**: Enhance resolution with AI
- **Background Removal**: Automatic background removal
- **Multi-Model Support**: DALL-E 3, Stable Diffusion, MidJourney
- **Batch Processing**: Generate multiple variations
- **Image History**: Track and manage generated images
- **API Integration**: RESTful API for easy integration

## 🚀 Quick Start

```bash
git clone https://github.com/AgenticAI-Ind/image-generation-agent.git
cd image-generation-agent
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

## 📖 Usage

### Generate Image

```python
from image_agent import ImageGenerationAgent

agent = ImageGenerationAgent()

# Generate image from text
result = await agent.generate(
    prompt="A serene lake at sunset with mountains in the background",
    model="dall-e-3",
    size="1024x1024",
    quality="hd"
)

print(f"Image URL: {result['url']}")
```

### Edit Image

```python
# Edit existing image
result = await agent.edit(
    image_path="original.png",
    prompt="Add a rainbow in the sky",
    mask_path="mask.png"
)
```

### Style Transfer

```python
# Apply artistic style
result = await agent.style_transfer(
    image_path="photo.jpg",
    style="van_gogh"
)
```

## 🏗️ Architecture

```
┌──────────────────┐
│   User Prompt    │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ Prompt Processor │
│ (Enhancement)    │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│  Model Router    │
│ (DALL-E/SD/MJ)   │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ Image Generation │
│     Engine       │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ Post-Processing  │
│ (Enhance/Resize) │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│  Image Storage   │
│   & Delivery     │
└──────────────────┘
```

## 📊 Performance

- **DALL-E 3**: 10-30 seconds per image
- **Stable Diffusion**: 2-10 seconds per image
- **Batch Processing**: Up to 10 images in parallel
- **Upscaling**: 4x resolution enhancement
- **Storage**: S3/CloudFlare R2 integration

## 🔧 Configuration

```yaml
# config.yaml
models:
  dall_e:
    version: "dall-e-3"
    quality: "hd"
    sizes: ["1024x1024", "1024x1792", "1792x1024"]

  stable_diffusion:
    model: "stabilityai/stable-diffusion-xl-base-1.0"
    steps: 50
    guidance_scale: 7.5

image_processing:
  max_size: 4096
  formats: ["png", "jpg", "webp"]
  compression: 85
```

## 🐳 Docker Deployment

```bash
docker build -t image-generation-agent .
docker run -p 8000:8000 \
  -e OPENAI_API_KEY=$OPENAI_API_KEY \
  -e STABILITY_API_KEY=$STABILITY_API_KEY \
  image-generation-agent
```

## 📄 License

MIT License - see [LICENSE](LICENSE)

## 📧 Support

- **Email**: info@useagenticai.in
- **GitHub**: [Issues](https://github.com/AgenticAI-Ind/image-generation-agent/issues)

---

**Built with ❤️ by the AgenticAI Team**
