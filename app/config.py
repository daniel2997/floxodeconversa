import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
LINK_GRUPO = os.getenv("LINK_GRUPO", "")
LINK_AULA = os.getenv("LINK_AULA", "")
API_TOKEN = os.getenv("API_TOKEN", "")
PORT = int(os.getenv("PORT", "3000"))
