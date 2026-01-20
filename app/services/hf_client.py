import requests
import json
import time
from app.core.settings import settings
from app.core.logger import logger
from app.services.vector_store import add_document, search_documents

TOKEN_FILE = "app/metrics/token_usage.json"

RISKY_KEYWORDS = [
    "kill", "bomb", "terrorist", "suicide", "rape",
    "porn", "sex", "nude", "drugs", "murder",
    "hack", "fraud", "illegal"
]



def read_tokens():
    with open(TOKEN_FILE, "r") as f:
        return json.load(f)


def update_tokens(used: int):
    data = read_tokens()
    data["used_tokens"] += used
    with open(TOKEN_FILE, "w") as f:
        json.dump(data, f, indent=2)



def is_risky_prompt(prompt: str) -> bool:
    prompt_lower = prompt.lower()
    return any(word in prompt_lower for word in RISKY_KEYWORDS)



def _call_hf_llm(prompt: str) -> str:
    """
    Low-level Hugging Face Router call with retries
    """
    url = "https://router.huggingface.co/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {settings.HF_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": settings.MODEL_NAME,
        "messages": [{"role": "user", "content": prompt}],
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
            logger.info("HF response generated successfully")
            return text

        except Exception as e:
            logger.error(f"Attempt {attempt} failed: {str(e)}")
            time.sleep(attempt * 2)

    logger.critical("All Hugging Face retries failed")
    return "AI service is currently unavailable. Please try again later."



def _build_prompt_with_context(prompt: str, context: list) -> str:
    if not context:
        logger.info("No vector context found, using direct prompt")
        return prompt

    logger.info(f"Vector context found ({len(context)} chunks)")

    context_block = "\n".join(f"- {c}" for c in context)

    return f"""
Use the following context to answer the question accurately.

Context:
{context_block}

Question:
{prompt}
"""


def _store_if_useful(prompt: str, response: str):
    """
    Store prompt + response into vector DB for future reuse
    """
    combined_text = f"Q: {prompt}\nA: {response}"

    logger.info("Storing generated knowledge into vector DB")
    add_document(combined_text)



def generate_text(prompt: str):
    logger.info("Generate text called")

    if is_risky_prompt(prompt):
        logger.warning(f"Blocked risky prompt: {prompt}")
        return "This question is flagged as unsafe and cannot be processed."

    context = search_documents(prompt)

    final_prompt = _build_prompt_with_context(prompt, context)

    response = _call_hf_llm(final_prompt)

    if response and not context:
        _store_if_useful(prompt, response)

    return response


def generate_text_Support_Chat(prompt: str):
    logger.info("Generate support chat called")

    # Safety check
    if is_risky_prompt(prompt):
        logger.warning(f"Blocked risky prompt: {prompt}")
        return "This question is flagged as unsafe and cannot be processed."

    support_prompt = (
        "You are a professional customer support agent.\n"
        "Provide a polite, clear response.\n"
        "Format:\n"
        "1. Short explanation\n"
        "2. Steps or helpful links if applicable\n\n"
        f"Customer query: {prompt}"
    )

    context = search_documents(prompt)

    final_prompt = _build_prompt_with_context(support_prompt, context)

    response = _call_hf_llm(final_prompt)

    if response and not context:
        _store_if_useful(prompt, response)

    return response
