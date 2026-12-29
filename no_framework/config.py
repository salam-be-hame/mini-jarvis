from pathlib import Path 
import os
from dotenv import load_dotenv

load_dotenv(override=True)

MODEL_NAME = 'gpt-6-luna'
API_KEY = os.getenv('AVALAI_API_KEY')
BASE_URL = os.getenv('AVALAI_BASE_URL')

JARVIS_PATH = Path.home() / "Desktop" / "JARVIS folder"
MAX_ITERATIONS = 5