import pandas as pd

from config import MODEL_FEATURES


REQUIRED_LAND_COLUMNS = (
    "Land_ID",
    "District",
    "Area",
    "Land_Type",
    "Land_Use_Zoning",
    "Land_Size_Sqft",
    *MODEL_FEATURES,
    "Price_Per_Sqft_2026",
    "Total_Land_Value_2026",
    "Road_Access",
    "Water_Availability",
    "Electricity_Availability",
    "Hospital_Distance_KM",
    "School_Distance_KM",
    "Highway_Distance_KM",
    "Flood_Risk",
    "Land_Approval_Status",
    "Risk_Category",
)


def validate_land_data(data: pd.DataFrame) -> pd.DataFrame:
    missing_columns = [column for column in REQUIRED_LAND_COLUMNS if column not in data]
    if missing_columns:
        raise ValueError(
            "Land dataset is missing required columns: " + ", ".join(missing_columns)
        )
    if data.empty:
        raise ValueError("Land dataset contains no records.")
    if data["Land_ID"].isna().any():
        raise ValueError("Land dataset contains a record without a Land ID.")
    if data["Land_ID"].duplicated().any():
        raise ValueError("Land dataset contains duplicate Land IDs.")
    return data


def format_currency(amount: float, decimals: int = 0) -> str:
    return f"₹{amount:,.{decimals}f}"


def format_land_size(size_sqft: float) -> str:
    return f"{size_sqft:,.0f} sqft"


def format_distance(distance_km: float) -> str:
    return f"{distance_km:,.1f} km"
