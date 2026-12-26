# 3D road background

The dashboard hero has a six-second original, procedurally rendered road fly-through with textured asphalt, perspective and simulated potholes. It is stylized computer-generated imagery, not real road footage or AI detection output. No external video assets are downloaded.

The static poster appears by default. Visitors can opt in to the muted video with the Play 3D road background checkbox. Reduced-motion preferences pause/hide animation; video encoding failure falls back to the poster. The first animation request renders and caches the video on the server. This may take several seconds and uses CPU; public hosting performance and browser autoplay must be checked after review.

Local preview: python road_background.py road_background.mp4

The video uses original procedural art and H.264 MP4 encoding via imageio-ffmpeg. No credentials or private road imagery are needed.
