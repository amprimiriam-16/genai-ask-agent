import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    EMBED_MODEL = os.getenv("EMBED_MODEL", "text-embedding-3-large")

settings = Settings()
