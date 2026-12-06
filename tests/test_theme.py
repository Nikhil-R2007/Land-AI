import json
import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest


class ThemeToggleTests(unittest.TestCase):
    def test_theme_selection_persists_across_page_reruns(self) -> None:
        app_path = Path(__file__).resolve().parents[1] / "app.py"
        app = AppTest.from_file(str(app_path)).run(timeout=30)
        self.assertFalse(app.exception)
        self.assertEqual(app.session_state["theme_mode"], "Light")

        app.segmented_control(key="theme_mode").set_value("Dark").run(timeout=30)
        self.assertFalse(app.exception)
        self.assertEqual(app.session_state["theme_mode"], "Dark")

        app.button(key="landwise_nav_price_analysis").click().run(timeout=30)
        self.assertFalse(app.exception)
        self.assertEqual(app.session_state["theme_mode"], "Dark")
        self.assertEqual(app.session_state["active_page"], "Price Analysis")

    def test_plotly_templates_follow_selected_theme(self) -> None:
        app_path = Path(__file__).resolve().parents[1] / "app.py"
        app = AppTest.from_file(str(app_path)).run(timeout=30)

        light_spec = json.loads(app.get("plotly_chart")[0].proto.spec)
        light_template = light_spec["layout"]["template"]["layout"]
        self.assertEqual(light_template["paper_bgcolor"], "white")

        app.segmented_control(key="theme_mode").set_value("Dark").run(timeout=30)
        dark_spec = json.loads(app.get("plotly_chart")[0].proto.spec)
        dark_template = dark_spec["layout"]["template"]["layout"]
        self.assertEqual(dark_template["paper_bgcolor"], "rgb(17,17,17)")


if __name__ == "__main__":
    unittest.main()
