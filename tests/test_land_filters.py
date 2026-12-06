import unittest

import pandas as pd

from utils.land_filters import filter_land_records


class FilterLandRecordsTests(unittest.TestCase):
    def setUp(self) -> None:
        self.records = pd.DataFrame(
            {
                "Land_ID": ["LW-001", "LW-002", "LW-003"],
                "District": ["Chennai", "Chennai", "Madurai"],
                "Area": ["Adyar", "Velachery", "Anna Nagar"],
                "Land_Type": ["Residential", "Agricultural", "Residential"],
                "Total_Land_Value_2026": [2_000_000, 900_000, 1_500_000],
            }
        )

    def test_filters_by_district_and_inclusive_budget(self) -> None:
        result = filter_land_records(
            self.records, district="Chennai", max_budget=2_000_000
        )

        self.assertEqual(result["Land_ID"].tolist(), ["LW-001", "LW-002"])

    def test_search_matches_id_area_and_type_without_case_sensitivity(self) -> None:
        by_area = filter_land_records(self.records, query="VELACHERY")
        by_id = filter_land_records(self.records, query="lw-003")
        by_type = filter_land_records(self.records, query="agricultural")

        self.assertEqual(by_area["Land_ID"].tolist(), ["LW-002"])
        self.assertEqual(by_id["Land_ID"].tolist(), ["LW-003"])
        self.assertEqual(by_type["Land_ID"].tolist(), ["LW-002"])

    def test_combined_filters_can_return_no_records(self) -> None:
        result = filter_land_records(
            self.records,
            district="Madurai",
            max_budget=1_000_000,
            query="residential",
        )

        self.assertTrue(result.empty)


if __name__ == "__main__":
    unittest.main()
