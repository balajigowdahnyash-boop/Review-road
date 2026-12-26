"""Optional silent video hero, with a static fallback and motion controls."""
import base64
import io
import tempfile
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

@st.cache_data(show_spinner=False)
def poster_url():
    from road_background import render_frames
    buffer = io.BytesIO()
    next(render_frames()).save(buffer, format="JPEG", quality=85)
    return "data:image/jpeg;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")

@st.cache_data(show_spinner="Preparing the six-second road animation…")
def video_url():
    from road_background import create_video
    with tempfile.TemporaryDirectory() as tmp:
        video = create_video(Path(tmp) / "background.mp4")
        return "data:video/mp4;base64," + base64.b64encode(video.read_bytes()).decode("ascii")

def show_road_hero():
    animate = st.checkbox("Play 3D road background", value=False,
                          help="Optional silent animation. Keep off to reduce motion and data use.")
    poster = poster_url()
    source = ""
    if animate:
        try:
            source = video_url()
        except Exception:
            st.info("Animation unavailable; showing the static scene.")
    video = (f'<video id="road" muted loop playsinline preload="metadata" poster="{poster}" '
             f'src="{source}" aria-hidden="true"></video>' if source else "")
    html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
*{{box-sizing:border-box}} body{{margin:0;font-family:system-ui,sans-serif}}
.hero{{position:relative;height:255px;overflow:hidden;border-radius:16px;background:#172b34 url('{poster}') center/cover no-repeat;display:flex;align-items:flex-end;color:white}}
video{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.shade{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(8,19,26,.90),rgba(8,19,26,.30)),linear-gradient(0deg,rgba(8,19,26,.58),transparent)}}
.copy{{position:relative;padding:24px;max-width:620px}}
.eyebrow{{font-size:11px;letter-spacing:.18em;font-weight:700;color:#8ff5d0}}
h2{{font-size:clamp(25px,5vw,42px);line-height:1.08;margin:10px 0}}
p{{font-size:13px;line-height:1.5;margin:0;color:#e4eef0}}
@media(prefers-reduced-motion:reduce){{video{{display:none}}}}
</style></head><body><section class="hero" aria-label="Road inspection project introduction">{video}
<div class="shade"></div><div class="copy"><div class="eyebrow">REVIVE ROAD · INSPECTION PROTOTYPE</div>
<h2>Safer roads.<br>Smarter inspections.</h2>
<p>Explore road condition surveys, inspection reports and repair planning. Simulated road scene.</p></div></section>
<script>
const v=document.getElementById('road');
const preference=window.matchMedia('(prefers-reduced-motion: reduce)');
function playback(){{if(!v)return;if(preference.matches){{v.pause();}}else{{v.play().catch(()=>{{}});}}}}
playback();if(preference.addEventListener)preference.addEventListener('change',playback);
</script></body></html>"""
    components.html(html, height=260, scrolling=False)
