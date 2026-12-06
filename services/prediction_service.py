from typing import Any

import pandas as pd

from config import MODEL_FEATURES
from utils.data_loader import load_price_model


def predict_price_per_sqft(land_record: pd.Series) -> float:
    missing_features = [name for name in MODEL_FEATURES if name not in land_record.index]
    if missing_features:
        raise ValueError(
            "Land record is missing model inputs: " + ", ".join(missing_features)
        )

    model: Any = load_price_model()
    expected_count = len(MODEL_FEATURES)
    if getattr(model, "n_features_in_", expected_count) != expected_count:
        raise ValueError(
            f"The price model must accept {expected_count} input features."
        )

    model_features = getattr(model, "feature_names_in_", None)
    if model_features is not None and list(model_features) != list(MODEL_FEATURES):
        raise ValueError("The price model input features do not match the configured order.")

    feature_values = [[float(land_record[name]) for name in MODEL_FEATURES]]
    prediction_input = pd.DataFrame(feature_values, columns=MODEL_FEATURES)
    return float(model.predict(prediction_input)[0])
