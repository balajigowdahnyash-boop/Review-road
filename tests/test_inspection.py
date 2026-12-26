import csv
import io
import unittest
from inspection import estimate_repair, safe_csv


class InspectionTests(unittest.TestCase):
    def test_estimate(self):
        result = estimate_repair(2, 0.05, 12000, 2, 1500)
        self.assertAlmostEqual(result['volume'], 0.1)
        self.assertAlmostEqual(result['total'], 4200)

    def test_invalid(self):
        for values in [(-1, .05, 1, 1, 1), (1, 0, 1, 1, 1), (1, .05, 1, 1.5, 1), (float('nan'), .05, 1, 1, 1)]:
            with self.subTest(values=values), self.assertRaises(ValueError):
                estimate_repair(*values)

    def test_export(self):
        rows = list(csv.DictReader(io.StringIO(safe_csv([{'Road': '=1+1', 'Potholes': 2}], ['Road', 'Potholes']))))
        self.assertEqual(rows[0]['Road'], "'=1+1")
        self.assertEqual(rows[0]['Potholes'], '2')
