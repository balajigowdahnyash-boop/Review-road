import unittest
from tracking import CandidateTracker


def detection(x, y=10, w=20, h=20):
    return {"box":[x,y,w,h],"confidence":0.9}


class TrackerTests(unittest.TestCase):
    def test_repeated_sightings_keep_id(self):
        tracker = CandidateTracker()
        first = tracker.update([detection(10)])[0]
        second = tracker.update([detection(12)])[0]
        self.assertEqual(first["track_id"], second["track_id"])
        self.assertFalse(first["track_confirmed"])
        self.assertTrue(second["track_confirmed"])
        self.assertEqual(tracker.confirmed_count, 1)

    def test_separate_candidates(self):
        tracker = CandidateTracker()
        first = tracker.update([detection(10), detection(80)])
        second = tracker.update([detection(81), detection(11)])
        self.assertEqual([x["track_id"] for x in second], [first[1]["track_id"], first[0]["track_id"]])
        self.assertEqual(tracker.confirmed_count, 2)

    def test_one_to_one(self):
        tracker = CandidateTracker()
        tracker.update([detection(10)])
        rows = tracker.update([detection(10),detection(11)])
        self.assertNotEqual(rows[0]["track_id"],rows[1]["track_id"])
        self.assertEqual(tracker.created_count,2)

    def test_gap_and_expiration(self):
        tracker = CandidateTracker(max_missed=1)
        first = tracker.update([detection(10)])[0]
        tracker.update([])
        same = tracker.update([detection(10)])[0]
        self.assertEqual(first["track_id"],same["track_id"])
        tracker.update([])
        tracker.update([])
        new = tracker.update([detection(10)])[0]
        self.assertNotEqual(new["track_id"],same["track_id"])

    def test_invalid_box(self):
        tracker = CandidateTracker()
        with self.assertRaises(ValueError):
            tracker.update([detection(10,w=0)])
        self.assertEqual(tracker.created_count,0)

    def test_empty_and_clip_reset(self):
        tracker = CandidateTracker()
        self.assertEqual(tracker.update([]),[])
        self.assertEqual(tracker.confirmed_count,0)
        self.assertEqual(tracker.update([detection(10)])[0]["track_id"],1)
        self.assertEqual(CandidateTracker().created_count,0)
