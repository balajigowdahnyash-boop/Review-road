# Video candidate tracking

Recorded video uses a lightweight, clip-local IoU tracker to group overlapping pothole detections across sampled frames. The tracker matches boxes one-to-one, retains an ID for up to two missed sampled frames, and confirms a candidate track after two sightings. The output distinguishes frame-level detections, tentative tracks and confirmed candidate tracks. IDs reset for each analysis.

Sampling is configurable; lower frame intervals may help retain overlap as the camera moves but analyze a shorter portion of the clip under the existing 60-sample/900-frame limits.

This is not ByteTrack or a validated unique-pothole counter. Large camera motion, occlusion, similar nearby potholes and repeated visits can split or merge tracks; candidate counts may overcount or undercount physical damage. No real-world tracking accuracy is claimed. A trained compatible model and annotated clips are needed to evaluate it. Use human review and do not infer certified repair quantities from track counts.

Run synthetic tests: python -m unittest discover -s tests -v
