import unittest
from road_background import render_frames, WIDTH, HEIGHT

class RoadBackgroundTests(unittest.TestCase):
    def test_frame_format_and_motion(self):
        frames = render_frames()
        first, second = next(frames), next(frames)
        self.assertEqual(first.size,(WIDTH,HEIGHT))
        self.assertEqual(first.mode,"RGB")
        self.assertNotEqual(first.tobytes(),second.tobytes())
    def test_deterministic_first_frame(self):
        self.assertEqual(next(render_frames()).tobytes(),next(render_frames()).tobytes())
