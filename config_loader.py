import os
from dotenv import load_dotenv

load_dotenv()

YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
NUTRITIONIX_API_KEY = os.getenv("NUTRITIONIX_API_KEY")
NUTRITIONIX_ID = os.getenv("NUTRITIONIX_ID")
USDA_FOOD_DATA_CENTRAL_API_KEY = os.getenv("USDA_FOOD_DATA_CENTRAL_API_KEY")
