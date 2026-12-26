import os
import tempfile
from pathlib import Path
import streamlit as st

st.set_page_config(page_title="Road AI Detection", layout="wide")
st.title("AI-assisted pothole inspection")
st.caption("Experimental image and recorded-video inference. Results require human verification; detections across frames are not unique potholes.")
model = os.getenv("ROAD_MODEL_PATH", "")
labels = [v.strip() for v in os.getenv("ROAD_MODEL_LABELS", "pothole").split(",") if v.strip()]
if not model or not Path(model).is_file():
    st.warning("No trained model configured. See docs/MODEL.md. This repository does not ship model weights.")
    st.stop()
try:
    import cv2
    import numpy as np
    from vision import load_model, detect, annotate
except ImportError:
    st.error("Install requirements-vision.txt to enable detection.")
    st.stop()

@st.cache_resource
def session_for(path, modified):
    return load_model(path)

threshold = st.slider("Confidence threshold", 0.1, 0.95, 0.4, 0.05)
kind = st.radio("Source", ["Image", "Recorded video", "Camera snapshot"])
uploaded = st.camera_input("Capture a road photo") if kind == "Camera snapshot" else st.file_uploader("Choose media (up to 50 MB)", type=["jpg","jpeg","png"] if kind == "Image" else ["mp4","avi","mov"])
if uploaded and st.button("Analyze"):
    if uploaded.size > 50 * 1024 * 1024:
        st.error("File too large.")
        st.stop()
    try:
        session = session_for(model, Path(model).stat().st_mtime)
        if kind != "Recorded video":
            frame = cv2.imdecode(np.frombuffer(uploaded.getvalue(), np.uint8), cv2.IMREAD_COLOR)
            if frame is None or frame.shape[0]*frame.shape[1] > 20_000_000:
                raise ValueError("Invalid image or image exceeds 20 megapixels.")
            found = detect(session, frame, labels, threshold)
            st.image(annotate(frame, found), channels="BGR")
            st.metric("Candidate potholes in image", len(found))
        else:
            from inspection import safe_csv
            with tempfile.TemporaryDirectory() as tmp:
                path = str(Path(tmp)/("input"+Path(uploaded.name).suffix.lower()))
                Path(path).write_bytes(uploaded.getvalue())
                cap = cv2.VideoCapture(path)
                preview = st.empty()
                rows = []
                frames = 0
                sampled = 0
                try:
                    if not cap.isOpened():
                        raise ValueError("Unable to open video.")
                    while frames < 900 and sampled < 60:
                        ok, frame = cap.read()
                        if not ok:
                            break
                        frames += 1
                        if frames % 15 != 1:
                            continue
                        if frame.shape[0]*frame.shape[1] > 20_000_000:
                            raise ValueError("Video frame exceeds size limit.")
                        found = detect(session, frame, labels, threshold)
                        sampled += 1
                        preview.image(annotate(frame, found), channels="BGR")
                        for item in found:
                            rows.append({"Frame": frames, "Confidence": item["confidence"], "Box": str(item["box"])})
                finally:
                    cap.release()
                if not sampled:
                    raise ValueError("Video contained no readable frames.")
                st.write(f"Analyzed {sampled} sampled frames; {len(rows)} frame-level candidates. Repeated sightings may refer to the same pothole.")
                st.download_button("Download candidate detections", safe_csv(rows, ["Frame","Confidence","Box"]), "detections.csv", "text/csv")
    except Exception as exc:
        st.error(f"Analysis failed ({type(exc).__name__}). Check the model contract, media format and operator logs.")
