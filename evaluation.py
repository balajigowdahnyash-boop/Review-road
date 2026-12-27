"""Single-class pothole detection evaluation with one-to-one box matching."""
import math


def validate_box(box):
    if not isinstance(box, (list, tuple)) or len(box) != 4:
        raise ValueError("Box must be [x, y, width, height].")
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) for v in box):
        raise ValueError("Box coordinates must be finite numbers.")
    x, y, w, h = box
    if x < 0 or y < 0 or w <= 0 or h <= 0:
        raise ValueError("Box origin must be nonnegative and dimensions positive.")
    return x, y, w, h


def box_iou(a, b):
    ax, ay, aw, ah = validate_box(a)
    bx, by, bw, bh = validate_box(b)
    w = max(0, min(ax + aw, bx + bw) - max(ax, bx))
    h = max(0, min(ay + ah, by + bh) - max(ay, by))
    intersection = w * h
    return intersection / (aw * ah + bw * bh - intersection)


def match_image(ground_truth, predictions, iou_threshold=0.5, confidence_threshold=0.4):
    """Match by descending confidence; each annotation can match only once."""
    if not 0 < iou_threshold <= 1 or not 0 <= confidence_threshold <= 1:
        raise ValueError("Invalid matching thresholds.")
    truth = [validate_box(box) for box in ground_truth]
    candidates = []
    for prediction in predictions:
        box = validate_box(prediction["box"])
        score = prediction["confidence"]
        if isinstance(score, bool) or not isinstance(score, (int, float)) or not math.isfinite(score) or not 0 <= score <= 1:
            raise ValueError("Confidence must be between 0 and 1.")
        if score >= confidence_threshold:
            candidates.append((score, box))
    remaining = set(range(len(truth)))
    tp = fp = 0
    for _, box in sorted(candidates, key=lambda item: item[0], reverse=True):
        best = max(sorted(remaining), key=lambda i: box_iou(box, truth[i]), default=None)
        if best is not None and box_iou(box, truth[best]) >= iou_threshold:
            remaining.remove(best)
            tp += 1
        else:
            fp += 1
    return {"tp": tp, "fp": fp, "fn": len(remaining)}


def summarize(counts):
    totals = {key: sum(row[key] for row in counts) for key in ("tp", "fp", "fn")}
    tp, fp, fn = (totals[key] for key in ("tp", "fp", "fn"))
    precision = tp / (tp + fp) if tp + fp else None
    recall = tp / (tp + fn) if tp + fn else None
    f1 = 2 * tp / (2 * tp + fp + fn) if 2 * tp + fp + fn else None
    return {**totals, "precision": precision, "recall": recall, "f1": f1}
