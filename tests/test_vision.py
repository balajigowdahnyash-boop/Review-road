import unittest
try:
    import numpy as np
    import cv2
    from vision import decode
    HAS_VISION = True
except ImportError:
    HAS_VISION = False

@unittest.skipUnless(HAS_VISION, "Optional vision dependencies not installed")
class VisionTests(unittest.TestCase):
    def test_decode(self):
        raw = np.array([[[320,320,100,100,.9],[321,321,100,100,.8],[100,100,20,20,.1]]])
        result = decode(raw, ["pothole"], 640, 640)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["box"], [270,270,100,100])
    def test_wrong_shape(self):
        with self.assertRaises(ValueError):
            decode(np.zeros((1,3,7)), ["pothole"], 640,640)
