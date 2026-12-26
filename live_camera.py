"""Optional local webcam preview (requires GUI-enabled OpenCV)."""
import argparse
import os

def main():
    import cv2
    from vision import load_model, detect, annotate
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", required=True)
    parser.add_argument("--labels", default="pothole")
    parser.add_argument("--camera", type=int, default=0)
    args = parser.parse_args()
    session = load_model(args.model)
    labels = [x.strip() for x in args.labels.split(",") if x.strip()]
    cap = cv2.VideoCapture(args.camera)
    try:
        if not cap.isOpened():
            raise RuntimeError("Camera could not be opened.")
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            result = annotate(frame, detect(session,frame,labels))
            cv2.imshow("Experimental pothole candidates - Q to quit", result)
            if cv2.waitKey(1) & 0xff == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
