import base64
import requests
from app.core.settings import settings
from app.core.logger import logger

def image_to_text(image_bytes: bytes):
    url = "https://router.huggingface.co/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {settings.HF_API_KEY}",
        "Content-Type": "application/json"
    }

    image_base64 = base64.b64encode(image_bytes).decode("utf-8")

    payload = {
        "model": settings.VISION_MODEL,
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": "Describe this image"},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image_base64}"
                        }
                    }
                ]
            }
        ],
        "max_tokens": 200
    }

    response = requests.post(url, headers=headers, json=payload, timeout=60)

    if response.status_code != 200:
        logger.error(f"Vision model failed: {response.text}")
        return "Failed to analyze image"

    result = response.json()
    return result["choices"][0]["message"]["content"]
