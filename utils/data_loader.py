from typing import Any

import joblib
import pandas as pd
import streamlit as st

from config import DATASET_PATH, MODEL_PATH
from utils.helpers import validate_land_data


@st.cache_data
def load_land_data() -> pd.DataFrame:
    if not DATASET_PATH.is_file():
        raise FileNotFoundError(f"Land dataset was not found: {DATASET_PATH}")
    return validate_land_data(pd.read_csv(DATASET_PATH))


@st.cache_resource
def load_price_model() -> Any:
    if not MODEL_PATH.is_file():
        raise FileNotFoundError(f"Land price model was not found: {MODEL_PATH}")
    return joblib.load(MODEL_PATH)
