import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    SERPER_API_KEY = os.getenv("SERPER_API_KEY")
    MODEL_NAME = os.getenv("OPENAI_MODEL_NAME", "gpt-4o-mini")

    @classmethod
    def validate(cls):
        if not cls.OPENAI_API_KEY:
            raise ValueError("CRITICAL: OPENAI_API_KEY is missing from environment.")
        if not cls.SERPER_API_KEY:
            raise ValueError("CRITICAL: SERPER_API_KEY is missing from environment.")