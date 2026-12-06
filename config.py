import os
from pathlib import Path

from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent
ENV_FILE = BASE_DIR / ".env"
DATASET_PATH = BASE_DIR / "data" / "land_dataset_with_predictions.csv"
MODEL_PATH = BASE_DIR / "models" / "land_price_model_final.pkl"
LOGO_PATH = BASE_DIR / "assets" / "logo.png"

load_dotenv(ENV_FILE)

MODEL_FEATURES = (
    "Price_Per_Sqft_2022",
    "Price_Per_Sqft_2023",
    "Price_Per_Sqft_2024",
    "Price_Per_Sqft_2025",
)

IBM_API_KEY = os.getenv("IBM_API_KEY")
IBM_PROJECT_ID = os.getenv("IBM_PROJECT_ID")
IBM_URL = os.getenv("IBM_URL")
GRANITE_MODEL_ID = os.getenv("GRANITE_MODEL_ID") or "ibm/granite-4-h-small"
IBM_IAM_TOKEN_URL = "https://iam.cloud.ibm.com/identity/token"
IBM_API_VERSION = "2025-10-25"
