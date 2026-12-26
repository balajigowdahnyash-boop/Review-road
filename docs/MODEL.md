# Model integration

This repository contains inference code, not a trained model or a validated detector.

Use a trusted YOLOv8 **detection** ONNX model trained for potholes and licensed for your use. Do not use general COCO weights and claim that they detect potholes. Configure class names in exact training order, including a class named pothole. Do not accept arbitrary model uploads on public servers.

The adapter expects a fixed RGB float32 NCHW 1x3x640x640 input scaled to [0,1] and one raw detection output [1,4+C,N] or [1,N,4+C], with xywh coordinates in input pixels and class probabilities. No embedded NMS or objectness channel. Images are stretched to 640x640, so validate this preprocessing against the model. Non-maximum suppression is applied per frame. Experimental clip-local IoU candidate tracking is available for recorded video; see [tracking limitations](TRACKING.md). Verified physical pothole identity and calibrated measurements are not implemented.

Install optional dependencies: python -m pip install -r requirements-vision.txt

Linux/macOS: export ROAD_MODEL_PATH=/absolute/path/model.onnx
Windows PowerShell: $env:ROAD_MODEL_PATH="C:/models/model.onnx"

Set ROAD_MODEL_LABELS to comma-separated class names if the model has multiple classes. Then run python -m streamlit run app.py.

For local live webcam preview only, use a separate virtual environment with GUI-enabled opencv-python instead of opencv-python-headless; install only one OpenCV wheel. Run python live_camera.py --model /path/model.onnx --labels pothole. Press Q to stop. Do not operate a device while driving.

Evaluate on a held-out, appropriately licensed dataset before reporting precision, recall or accuracy. Annotated outputs are candidate detections only, not engineering assessments.
