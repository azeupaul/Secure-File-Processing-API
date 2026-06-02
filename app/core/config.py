import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://app:app@localhost:5432/securefiles")
    STORAGE_PATH = os.getenv("STORAGE_PATH", "./storage")

settings = Config()
