# Pothole detector evaluation

This optional command evaluates a trusted, compatible local pothole ONNX model against a held-out annotated dataset. No model weights, road photos or dataset are bundled. Before use, verify the source license permits evaluation and any intended redistribution; keep private imagery local.

Install with Python 3.11 and python -m pip install -r requirements-vision.txt. Follow MODEL.md for the required ONNX input/output contract.

Create a UTF-8 JSON manifest in a local dataset directory, with relative image paths and pixel-space [x,y,width,height] pothole boxes (top-left origin). For example, the following is illustrative, not a supplied dataset:

```json
[
  {"image": "images/road_a.jpg", "boxes": [[100,120,80,40]]},
  {"image": "images/negative.jpg", "boxes": []}
]
```

Include genuine negative examples, annotate every visible pothole under a consistent annotation policy, and split by road segment or recording to avoid leakage from adjacent video frames. Review labels for completeness. Do not tune thresholds on the held-out test set.

```bash
python evaluate_model.py --model /path/to/potholes.onnx --manifest /path/to/eval.json --labels pothole
```

Supply all model class names in training order for multiclass models. The command prints JSON with true positives, false positives, false negatives, precision, recall and F1 at a fixed confidence threshold (default 0.4) and IoU threshold (default 0.5). Predictions are matched to annotations once per image in descending confidence order; duplicate unmatched predictions count as false positives. Undefined metrics are null. Model and manifest SHA-256 hashes and thresholds are recorded; preserve the exact dataset version and image hashes separately for full reproducibility.

This is fixed-threshold single-class evaluation, not mAP, tracking accuracy, physical measurement accuracy or safety certification. Cross-frame duplicate counts remain unresolved. No actual accuracy is claimed until a compatible model and held-out labeled images are available and evaluated.

Run synthetic unit tests with python -m unittest discover -s tests -v.
