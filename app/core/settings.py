import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    HF_API_KEY = os.getenv("HF_API_KEY")
    MODEL_NAME = os.getenv("MODEL_NAME")
    MAX_TOKENS = int(os.getenv("MAX_TOKENS", 100000))
    VISION_MODEL = os.getenv("VISION_MODEL")

settings = Settings()
