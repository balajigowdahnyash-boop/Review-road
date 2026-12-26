import unittest
from pdf_report import make_pdf

class PDFTests(unittest.TestCase):
    def test_pdf(self):
        data = make_pdf([{"road":"Road <A> & B","issue":"Pothole","details":"Sample"}])
        self.assertTrue(data.startswith(b"%PDF"))
