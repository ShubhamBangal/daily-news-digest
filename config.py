import os
from dotenv import load_dotenv

load_dotenv()  # Loads variables from .env file

NEWS_API_KEY = os.getenv("NEWS_API_KEY")

NEWS_API_URL = "https://newsapi.org/v2/top-headlines"
COUNTRY = "us"
CATEGORY = "technology"
PAGE_SIZE = 10
