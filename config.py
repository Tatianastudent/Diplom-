import os
from dotenv import load_dotenv

load_dotenv(".env")

BASE_URL = "https://yougile.com/api-v2"

TOKEN = os.getenv("TOKEN")
if not TOKEN:
    raise ValueError("Проверьте ваш .env файл.")

EMAIL = os.getenv("EMAIL")
if not EMAIL:
    raise ValueError("Проверьте ваш .env файл.")

PASSWORD = os.getenv("PASSWORD")
if not PASSWORD:
    raise ValueError("Проверьте ваш .env файл.")
