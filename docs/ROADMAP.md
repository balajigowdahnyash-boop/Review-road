# Development roadmap

## Current baseline
A Streamlit dashboard using sample or validated user-supplied CSV road records and session-based issue reports, filtering, CSV exports and an illustrative repair cost estimator.

## Proposed milestones
- [x] Validate CSV survey data against a defined schema.
- [x] Add unit test cases for CSV validation.
- [x] Add unit tests for repair calculation and CSV export.
- [x] Add GitHub Actions test workflow (execution status not asserted).
- [x] Add optional ONNX image/video inference and local webcam adapter (trained weights required).
- [x] Add opt-in SQLite storage and PDF report exports.
- [x] Document local and cloud deployment.
- [ ] Verify CI results and add dashboard integration tests.
- [ ] Provision a hosted demo.
- [ ] Evaluate pothole detection with a licensed dataset and report reproducible precision and recall.
- [ ] Validate calibration and duplicate counting against ground truth.
- [ ] Add authenticated multi-user storage and privacy controls.
- [ ] Obtain feedback from real users and track genuine issues.

Checked milestones indicate code or documentation added, not validated production operation. Sample road health scores are not certified engineering measurements.
