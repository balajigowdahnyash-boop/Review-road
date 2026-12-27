"""CPU inference for trusted, locally configured YOLOv8 detection ONNX models.

Contract: fixed 640x640 RGB input; raw output [1, 4+C, N] or [1, N, 4+C],
xywh in input pixels, class probabilities, no objectness or embedded NMS.
Class names are supplied by the operator in training order.
"""
import numpy as np

def decode(raw, labels, width, height, confidence=0.4, iou=0.45):
    import cv2
    a = np.asarray(raw)
    if a.ndim != 3 or a.shape[0] != 1:
        raise ValueError("Expected one YOLOv8 raw detection output.")
    a = a[0]
    expected = 4 + len(labels)
    if a.shape[0] == expected:
        a = a.T
    elif a.shape[1] != expected:
        raise ValueError("Model output does not match the configured class names.")
    boxes, scores = [], []
    for row in a:
        if not np.isfinite(row).all():
            continue
        index = int(np.argmax(row[4:]))
        score = float(row[4 + index])
        if labels[index].strip().lower() != "pothole" or not confidence <= score <= 1:
            continue
        x,y,w,h = map(float, row[:4])
        x1 = max(0, min(width, round((x-w/2)*width/640)))
        x2 = max(0, min(width, round((x+w/2)*width/640)))
        y1 = max(0, min(height, round((y-h/2)*height/640)))
        y2 = max(0, min(height, round((y+h/2)*height/640)))
        if x2 > x1 and y2 > y1:
            boxes.append([x1,y1,x2-x1,y2-y1])
            scores.append(score)
    if not boxes:
        return []
    kept = cv2.dnn.NMSBoxes(boxes, scores, confidence, iou)
    return [{"box": boxes[int(i)], "confidence": scores[int(i)]} for i in np.asarray(kept).reshape(-1)]

def load_model(path):
    import onnxruntime as ort
    return ort.InferenceSession(path, providers=["CPUExecutionProvider"])

def detect(session, frame, labels, confidence=0.4):
    import cv2
    if frame is None or frame.ndim != 3:
        raise ValueError("Expected a color image.")
    h,w = frame.shape[:2]
    rgb = cv2.cvtColor(cv2.resize(frame,(640,640)), cv2.COLOR_BGR2RGB)
    tensor = np.ascontiguousarray(rgb.transpose(2,0,1)[None],dtype=np.float32)/255.0
    outputs = session.run(None,{session.get_inputs()[0].name:tensor})
    return decode(outputs[0],labels,w,h,confidence)

def annotate(frame, detections):
    import cv2
    output = frame.copy()
    for d in detections:
        x,y,w,h = d["box"]
        cv2.rectangle(output,(x,y),(x+w,y+h),(0,200,255),2)
        tag = f"Track {d['track_id']}" if "track_id" in d else "Pothole"
        cv2.putText(output,f"{tag} {d['confidence']:.2f}",(x,max(15,y-5)),
                    cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,200,255),2)
    return output
