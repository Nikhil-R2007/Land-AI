import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest


class SidebarNavigationTests(unittest.TestCase):
    def test_filters_are_only_shown_on_explore_and_persist_between_pages(self) -> None:
        app_path = Path(__file__).resolve().parents[1] / "app.py"
        app = AppTest.from_file(str(app_path)).run(timeout=30)
        self.assertFalse(app.exception)
        self.assertNotIn("district_filter_input", [widget.key for widget in app.selectbox])
        self.assertNotIn("max_budget_input", [widget.key for widget in app.number_input])
        self.assertNotIn("record_search_input", [widget.key for widget in app.text_input])
        self.assertNotIn("selected_land_input", [widget.key for widget in app.selectbox])
        self.assertNotIn("Selected land risk", [metric.label for metric in app.metric])

        app.button(key="landwise_nav_explore_lands").click().run(timeout=30)
        self.assertFalse(app.exception)
        self.assertIsNone(app.number_input(key="max_budget_input").value)
        self.assertIsNone(app.selectbox(key="selected_land_input").value)

        district = app.selectbox(key="district_filter_input").options[1]
        app.selectbox(key="district_filter_input").select(district).run(timeout=30)
        app.number_input(key="max_budget_input").set_value(25_000_000).run(timeout=30)

        pages = [
            (
                "Price Analysis",
                "landwise_nav_price_analysis",
                "Historical prices and model estimate",
            ),
            (
                "AI Assistant",
                "landwise_nav_ai_assistant",
                "IBM Granite assistant",
            ),
            (
                "About",
                "landwise_nav_about",
                "A transparent view of the data",
            ),
            ("Dashboard", "landwise_nav_dashboard", "Portfolio overview"),
        ]
        for title, key, heading in pages:
            app.button(key=key).click().run(timeout=30)
            self.assertFalse(app.exception)
            self.assertEqual(app.session_state["active_page"], title)
            self.assertNotIn("district_filter_input", [widget.key for widget in app.selectbox])
            self.assertNotIn("max_budget_input", [widget.key for widget in app.number_input])
            self.assertNotIn("record_search_input", [widget.key for widget in app.text_input])
            self.assertNotIn("selected_land_input", [widget.key for widget in app.selectbox])
            self.assertEqual(app.session_state["district_filter"], district)
            self.assertEqual(app.session_state["max_budget"], 25_000_000)
            self.assertIn(heading, [item.value for item in app.subheader])

        app.button(key="landwise_nav_explore_lands").click().run(timeout=30)
        self.assertFalse(app.exception)
        self.assertEqual(app.selectbox(key="district_filter_input").value, district)
        self.assertEqual(app.number_input(key="max_budget_input").value, 25_000_000)

    def test_explore_updates_details_for_the_selected_land_record(self) -> None:
        app_path = Path(__file__).resolve().parents[1] / "app.py"
        app = AppTest.from_file(str(app_path)).run(timeout=30)
        app.button(key="landwise_nav_explore_lands").click().run(timeout=30)
        self.assertFalse(app.exception)

        self.assertIsNone(app.selectbox(key="selected_land_input").value)
        self.assertFalse(
            any("Property details for dataset record" in item.value for item in app.table)
        )
        land_ids = app.selectbox(key="selected_land_input").options
        selected_id = land_ids[1]
        app.selectbox(key="selected_land_input").select(selected_id).run(timeout=30)

        self.assertFalse(app.exception)
        self.assertEqual(app.session_state["selected_land_id"], selected_id)
        self.assertIn(selected_id, app.dataframe[0].value["Land ID"].tolist())
        self.assertTrue(
            any(selected_id in item.value for item in app.subheader)
        )
        self.assertTrue(
            any(
                "Select any row to see its details below" in item.value
                for item in app.caption
            )
        )

        app.button(key="landwise_nav_dashboard").click().run(timeout=30)
        self.assertFalse(app.exception)
        self.assertEqual(app.session_state["selected_land_id"], selected_id)
        self.assertTrue(
            any(metric.label == "Selected land risk" for metric in app.metric)
        )
        self.assertNotIn(
            "district_filter_input", [widget.key for widget in app.selectbox]
        )

        app.button(key="landwise_nav_explore_lands").click().run(timeout=30)
        self.assertFalse(app.exception)
        self.assertEqual(app.selectbox(key="selected_land_input").value, selected_id)


if __name__ == "__main__":
    unittest.main()
