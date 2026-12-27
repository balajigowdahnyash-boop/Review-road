"""Lightweight candidate tracking for consecutive sampled video frames.

Track IDs are local to one clip; they are not verified physical pothole IDs.
"""
from dataclasses import dataclass
import math


def overlap(a, b):
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    intersection = max(0, min(ax+aw,bx+bw)-max(ax,bx)) * max(0,min(ay+ah,by+bh)-max(ay,by))
    return intersection / (aw*ah+bw*bh-intersection)


@dataclass
class Track:
    box: tuple
    last_seen: int
    hits: int = 1


class CandidateTracker:
    """Greedy, one-to-one IoU matching, with bounded track lifetime."""
    def __init__(self, iou_threshold=0.25, max_missed=2, min_hits=2):
        if not 0 < iou_threshold <= 1 or max_missed < 0 or min_hits < 1:
            raise ValueError("Invalid tracker settings.")
        if not isinstance(max_missed,int) or not isinstance(min_hits,int):
            raise ValueError("Frame limits must be integers.")
        self.iou_threshold = iou_threshold
        self.max_missed = max_missed
        self.min_hits = min_hits
        self._step = 0
        self._next_id = 1
        self._active = {}
        self._confirmed = set()

    @property
    def confirmed_count(self):
        return len(self._confirmed)

    @property
    def created_count(self):
        return self._next_id - 1

    def update(self, detections):
        boxes = []
        for item in detections:
            box = tuple(item["box"])
            if len(box) != 4 or not all(math.isfinite(x) for x in box) or min(box[:2]) < 0 or min(box[2:]) <= 0:
                raise ValueError("Invalid detection box.")
            boxes.append(box)
        self._step += 1
        self._active = {key: track for key,track in self._active.items()
                        if self._step-track.last_seen <= self.max_missed+1}
        pairs = []
        for key, track in self._active.items():
            for index, box in enumerate(boxes):
                score = overlap(track.box,box)
                if score >= self.iou_threshold:
                    pairs.append((-score,key,index))
        assignments = {}
        matched_tracks = set()
        for _,key,index in sorted(pairs):
            if key in matched_tracks or index in assignments:
                continue
            matched_tracks.add(key)
            assignments[index] = key
            track = self._active[key]
            track.box = boxes[index]
            track.last_seen = self._step
            track.hits += 1
        results = []
        for index,item in enumerate(detections):
            if index not in assignments:
                key = self._next_id
                self._next_id += 1
                self._active[key] = Track(boxes[index],self._step)
            else:
                key = assignments[index]
            track = self._active[key]
            if track.hits >= self.min_hits:
                self._confirmed.add(key)
            results.append({**item,"track_id":key,"track_confirmed":key in self._confirmed})
        return results
