import pandas as pd


ALL_DISTRICTS = "All districts"


def filter_land_records(
    data: pd.DataFrame,
    district: str = ALL_DISTRICTS,
    max_budget: float | None = None,
    query: str = "",
) -> pd.DataFrame:
    filtered = data

    if district != ALL_DISTRICTS:
        filtered = filtered[filtered["District"] == district]
    if max_budget is not None:
        filtered = filtered[filtered["Total_Land_Value_2026"] <= max_budget]

    search_term = query.strip()
    if search_term:
        searchable = (
            filtered["Land_ID"].astype("string").fillna("")
            + " "
            + filtered["Area"].astype("string").fillna("")
            + " "
            + filtered["Land_Type"].astype("string").fillna("")
        )
        filtered = filtered[searchable.str.contains(search_term, case=False, regex=False)]

    return filtered.sort_values("Land_ID").reset_index(drop=True)
