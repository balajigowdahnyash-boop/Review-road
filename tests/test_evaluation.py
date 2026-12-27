import unittest
from evaluation import box_iou, match_image, summarize


class EvaluationTests(unittest.TestCase):
    def test_overlap(self):
        self.assertEqual(box_iou([0,0,10,10], [0,0,10,10]), 1)
        self.assertEqual(box_iou([0,0,10,10], [10,0,10,10]), 0)
        self.assertAlmostEqual(box_iou([0,0,10,10], [5,0,10,10]), 1/3)

    def test_duplicate_is_false_positive(self):
        truth = [[0,0,10,10], [30,30,5,5]]
        detections = [{"box":[0,0,10,10],"confidence":0.9},
                      {"box":[0,0,10,10],"confidence":0.8}]
        counts = match_image(truth, detections)
        self.assertEqual(counts, {"tp":1,"fp":1,"fn":1})
        self.assertEqual(summarize([counts])["f1"], 0.5)

    def test_negatives_and_threshold(self):
        pred = [{"box":[0,0,2,2],"confidence":0.8}]
        self.assertEqual(match_image([], pred)["fp"], 1)
        self.assertEqual(match_image([], pred, confidence_threshold=0.9)["fp"], 0)
        self.assertIsNone(summarize([match_image([], [])])["recall"])

    def test_bad_data(self):
        with self.assertRaises(ValueError):
            box_iou([0,0,0,10], [0,0,10,10])
        with self.assertRaises(ValueError):
            match_image([], [{"box":[0,0,1,1],"confidence":float("nan")}])

    def test_one_detection_cannot_match_two_annotations(self):
        truth = [[0,0,10,10], [1,1,10,10]]
        detections = [{"box":[0,0,10,10],"confidence":0.9}]
        self.assertEqual(match_image(truth, detections), {"tp":1,"fp":0,"fn":1})
