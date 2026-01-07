import requests
import json
import time
from app.core.settings import settings
from app.core.logger import logger

TOKEN_FILE = "app/metrics/token_usage.json"

RISKY_KEYWORDS = [
    "kill", "bomb", "terrorist", "suicide", "rape",
    "porn", "sex", "nude", "drugs", "murder",
    "hack", "fraud", "illegal"
]

def read_tokens():
    with open(TOKEN_FILE, "r") as f:
        return json.load(f)

def update_tokens(used):
    data = read_tokens()
    data["used_tokens"] += used
    with open(TOKEN_FILE, "w") as f:
        json.dump(data, f, indent=2)

def is_risky_prompt(prompt: str) -> bool:
    prompt_lower = prompt.lower()
    return any(word in prompt_lower for word in RISKY_KEYWORDS)

def generate_text(prompt: str):
    # Safety check
    if is_risky_prompt(prompt):
        logger.warning(f"Blocked risky prompt: {prompt}")
        return "This question is flagged as unsafe and cannot be processed."

    url = "https://router.huggingface.co/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {settings.HF_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": settings.MODEL_NAME,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "max_tokens": 200
    }

    retries = 3
    for attempt in range(1, retries + 1):
        try:
            logger.info(f"HF request attempt {attempt}")
            response = requests.post(url, headers=headers, json=payload, timeout=30)

            if response.status_code == 401:
                logger.error("Invalid Hugging Face API token")
                return "Authentication failed with Hugging Face."

            if response.status_code != 200:
                raise Exception(response.text)

            result = response.json()
            text = result["choices"][0]["message"]["content"]

            update_tokens(len(text.split()))
            logger.info("Text generated successfully")
            return text

        except Exception as e:
            logger.error(f"Attempt {attempt} failed: {str(e)}")
            time.sleep(attempt * 2)  # backoff: 2s, 4s, 6s

    logger.critical("All retries failed")
    return "AI service is currently unavailable. Please try again later."


def generate_text_Support_Chat(prompt: str):
    # Safety check
    if is_risky_prompt(prompt):
        logger.warning(f"Blocked risky prompt: {prompt}")
        return "This question is flagged as unsafe and cannot be processed."

    url = "https://router.huggingface.co/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {settings.HF_API_KEY}",
        "Content-Type": "application/json"
    }

    prompt = "Draft a response as if you are a customer support agent: " + prompt + "Give a helpful and polite answer. in format a small description and then the links do perform the process if necesary."
    payload = {
        "model": settings.MODEL_NAME,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "max_tokens": 200
    }

    retries = 3
    for attempt in range(1, retries + 1):
        try:
            logger.info(f"HF request attempt {attempt}")
            response = requests.post(url, headers=headers, json=payload, timeout=30)

            if response.status_code == 401:
                logger.error("Invalid Hugging Face API token")
                return "Authentication failed with Hugging Face."

            if response.status_code != 200:
                raise Exception(response.text)

            result = response.json()
            text = result["choices"][0]["message"]["content"]

            update_tokens(len(text.split()))
            logger.info("Text generated successfully")
            return text

        except Exception as e:
            logger.error(f"Attempt {attempt} failed: {str(e)}")
            time.sleep(attempt * 2)  # backoff: 2s, 4s, 6s

    logger.critical("All retries failed")
    return "AI service is currently unavailable. Please try again later."
