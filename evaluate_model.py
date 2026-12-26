"""Evaluate a trusted local ONNX model against a held-out JSON manifest."""
import argparse
import hashlib
import json
from pathlib import Path

from evaluation import match_image, summarize, validate_box


def file_sha256(path):
    with open(path, "rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", required=True, type=Path)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--labels", required=True, help="Comma-separated model classes in training order")
    parser.add_argument("--confidence", type=float, default=0.4)
    parser.add_argument("--iou", type=float, default=0.5)
    args = parser.parse_args()
    labels = [label.strip() for label in args.labels.split(",")]
    if not all(labels) or sum(label.lower() == "pothole" for label in labels) != 1:
        parser.error("Exactly one pothole label is required; supply all classes in training order.")
    if not 0 <= args.confidence <= 1 or not 0 < args.iou <= 1:
        parser.error("Invalid thresholds.")
    import cv2
    from vision import detect, load_model
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    if not isinstance(manifest, list) or not manifest:
        parser.error("Manifest must contain at least one annotated image.")
    root = args.manifest.resolve().parent
    session = load_model(str(args.model))
    counts = []
    seen = set()
    for item in manifest:
        image = (root / item["image"]).resolve()
        if not image.is_relative_to(root) or image in seen:
            raise ValueError("Image paths must stay in the manifest directory and be unique.")
        seen.add(image)
        frame = cv2.imread(str(image))
        if frame is None:
            raise ValueError(f"Cannot read image: {item['image']}")
        height, width = frame.shape[:2]
        truth = item["boxes"]
        if not isinstance(truth, list):
            raise ValueError("Every image needs an explicit annotation list, including negatives.")
        for box in truth:
            x, y, w, h = validate_box(box)
            if x + w > width or y + h > height:
                raise ValueError("Ground-truth box extends outside the image.")
        predictions = detect(session, frame, labels, args.confidence)
        counts.append(match_image(truth, predictions, args.iou, args.confidence))
    result = summarize(counts)
    result.update({"images": len(counts), "confidence_threshold": args.confidence,
                   "iou_threshold": args.iou, "model_sha256": file_sha256(args.model),
                   "manifest_sha256": file_sha256(args.manifest), "labels": labels})
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
