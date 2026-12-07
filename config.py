
import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
ENV_FILE = BASE_DIR / ".env"
DATASET_PATH = BASE_DIR / "data" / "land_dataset_with_predictions.csv"
MODEL_PATH = BASE_DIR / "models" / "land_price_model_final.pkl"
LOGO_PATH = BASE_DIR / "assets" / "logo.png"

load_dotenv(ENV_FILE)


def get_config_value(key, default=None):
    try:
        value = st.secrets.get(key, default)
    except Exception:
        value = None

    return value or os.getenv(key, default)


MODEL_FEATURES = (
    "Price_Per_Sqft_2022",
    "Price_Per_Sqft_2023",
    "Price_Per_Sqft_2024",
    "Price_Per_Sqft_2025",
)

IBM_API_KEY = get_config_value("IBM_API_KEY")
IBM_PROJECT_ID = get_config_value("IBM_PROJECT_ID")
IBM_URL = get_config_value("IBM_URL")
GRANITE_MODEL_ID = get_config_value(
    "GRANITE_MODEL_ID", "ibm/granite-4-h-small"
)

IBM_IAM_TOKEN_URL = "https://iam.cloud.ibm.com/identity/token"
IBM_API_VERSION = "2025-10-25"
