import unittest
from pathlib import Path
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]

class DashboardTests(unittest.TestCase):
    def test_dashboard_starts(self):
        app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=30).run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(app.metric[0].value, "4")
        self.assertEqual(app.metric[1].value, "64/100")
        self.assertEqual(app.metric[2].value, "15")

    def test_repair_estimate_and_filter(self):
        app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=30).run()
        app.multiselect[0].set_value(["Critical"]).run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(len(app.dataframe[0].value), 1)
        app.number_input[0].set_value(3.0).run()
        self.assertEqual(len(app.exception), 0)
        self.assertIn("4,800.00", app.metric[5].value)
