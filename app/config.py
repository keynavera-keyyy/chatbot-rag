import os
from dotenv import load_dotenv

load_dotenv()  # lee el archivo .env de la carpeta actual

DATABASE_URL = os.environ["DATABASE_URL"]
OPENROUTER_API_KEY = os.environ["OPENROUTER_API_KEY"]
JWT_SECRET = os.environ["JWT_SECRET"]

OPENROUTER_URL = "https://openrouter.ai/api/v1"
EMBEDDING_MODEL = "baai/bge-m3"
EMBEDDING_DIM = 1024
LLM_MODEL = "mistralai/mistral-small-3.2-24b-instruct"
JWT_HORAS = 8
