import unittest
from survey import parse_survey

HEADER = "Road,Road Health,Potholes,Waterlogging,Priority\n"

class SurveyTests(unittest.TestCase):
    def test_valid(self):
        rows = parse_survey(HEADER + "Road A,85,2,no,high\n")
        self.assertEqual(rows[0]["Potholes"], 2)
        self.assertEqual(rows[0]["Priority"], "High")

    def test_invalid_rows(self):
        for row in ["A,101,2,No,Low", "A,nan,2,No,Low", "A,50,-1,No,Low", "A,50,2,Maybe,Low", "A,50,2,No,Unknown", ",50,2,No,Low", "A,50,2,No", "A,50,2,No,Low,extra"]:
            with self.subTest(row=row), self.assertRaises(ValueError):
                parse_survey(HEADER + row)

    def test_empty_and_schema(self):
        for text in ["", HEADER, "Road,Score\nA,50"]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_survey(text)

if __name__ == "__main__":
    unittest.main()
