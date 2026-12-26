import tempfile
import unittest
from pathlib import Path
from storage import save_report, list_reports, delete_report

class StorageTests(unittest.TestCase):
    def test_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/"test.sqlite3"
            self.assertEqual(list_reports(path), [])
            report_id = save_report(path, "Road A", "Pothole", "Example")
            self.assertEqual(list_reports(path)[0]["id"], report_id)
            self.assertEqual(list_reports(path)[0]["details"], "Example")
            self.assertTrue(delete_report(path, report_id))
            self.assertEqual(list_reports(path), [])
    def test_invalid(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                save_report(Path(tmp)/"test.sqlite3", "", "Pothole", "Example")
