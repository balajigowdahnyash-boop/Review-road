"""Original procedural road fly-through; no external assets."""
from pathlib import Path
import subprocess
import numpy as np
from PIL import Image, ImageDraw

WIDTH, HEIGHT, FPS, SECONDS = 640, 360, 24, 6
PERIOD = 36.0

def render_frames():
    rng = np.random.default_rng(27)
    y, x = np.mgrid[:HEIGHT, :WIDTH]
    horizon, focal, camera_height = 143, 330.0, 1.65
    depth = camera_height * focal / np.maximum(y - horizon, 1)
    world_x = (x - WIDTH / 2) * depth / focal
    ground = y > horizon
    road = np.abs(world_x) < 3.6
    shoulder = (np.abs(world_x) >= 3.6) & (np.abs(world_x) < 4.25)
    fog = np.clip(np.exp(-depth / 90), 0, 1)[..., None]
    texture = rng.normal(0, 1, (1152, 512))
    coarse = np.asarray(Image.fromarray(rng.integers(0, 255, (72, 32), dtype=np.uint8)).resize((512, 1152), Image.Resampling.BILINEAR), dtype=float) / 127.5 - 1
    xi = np.floor((world_x + 8) * 32).astype(int) % 512
    sky = np.zeros((HEIGHT, WIDTH, 3), np.uint8)
    t = np.clip(y / horizon, 0, 1)[..., None]
    sky[:] = (np.array([34, 59, 91]) * (1-t) + np.array([204, 175, 142]) * t).astype(np.uint8)
    sky_im = Image.fromarray(sky)
    draw = ImageDraw.Draw(sky_im)
    for layer, color in [(0, (112,121,124)), (1,(75,93,92))]:
        points = [(0,horizon+2)]
        for u in range(0, WIDTH+16, 16):
            ridge = horizon - 9 - (8+layer*3)*np.sin(u/67 + layer*2) - 5*np.sin(u/23+layer)
            points.append((u, int(ridge)))
        points.extend([(WIDTH,horizon+4),(0,horizon+4)])
        draw.polygon(points,fill=color)
    sky = np.asarray(sky_im).copy()
    for frame in range(FPS*SECONDS):
        z = depth + PERIOD*frame/(FPS*SECONDS)
        zi = np.floor(z*32).astype(int) % 1152
        fine = texture[zi,xi] * 8 * np.minimum(1,12/np.maximum(depth,1))
        grain = fine + coarse[zi,xi]*15
        base = np.empty((HEIGHT, WIDTH, 3), float)
        base[:] = (70,90,62)
        base[shoulder] = (130,116,91)
        base[road] = (53,57,60)
        base += grain[...,None]
        edge = (np.abs(np.abs(world_x)-3.43) < 0.055) & road
        center = (np.abs(world_x) < 0.055) & (np.mod(z, 9) < 3.5) & road
        base[edge|center] = (204,199,179)
        for cx, cz, rx, rz in [(-1.15,7.5,.57,.78),(1.25,20.5,.74,.95),(-.65,30,.35,.58)]:
            dx = (world_x-cx)/rx
            dz = ((z-cz+PERIOD/2)%PERIOD-PERIOD/2)/rz
            angle = np.arctan2(dz,dx)
            radius = np.sqrt(dx*dx+dz*dz) / (1+.10*np.sin(angle*5)+.06*np.cos(angle*9))
            rim = (radius<1.13)&(radius>=.88)&road
            hole = (radius<.88)&road
            base[rim] = base[rim]*.72 + np.array([31,28,24])
            shade = np.clip(13+22*(dz+1)/2+grain*.3,7,45)
            base[hole] = np.stack([shade,shade*.94,shade*.86],axis=-1)[hole]
        mixed = base*fog + np.array([142,145,135])*(1-fog)
        image = sky.copy()
        image[ground] = np.clip(mixed[ground],0,255).astype(np.uint8)
        im = Image.fromarray(image)
        d = ImageDraw.Draw(im)
        for dist in sorted([((k*9-PERIOD*frame/(FPS*SECONDS))%PERIOD)+3 for k in range(4)],reverse=True):
            for side in (-1,1):
                px = WIDTH/2 + side*4.15*focal/dist
                py = horizon + camera_height*focal/dist
                height = .75*focal/dist
                w = max(1,.10*focal/dist)
                if -w<px<WIDTH+w:
                    d.rectangle((px-w/2,py-height,px+w/2,py),fill=(179,179,160))
                    d.rectangle((px-w/2,py-height*.85,px+w/2,py-height*.60),fill=(45,49,48))
        yield im

def create_video(path):
    import imageio_ffmpeg
    args = [imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-loglevel','error','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{WIDTH}x{HEIGHT}','-framerate',str(FPS),'-i','-','-an','-c:v','libx264','-preset','fast','-crf','24','-pix_fmt','yuv420p','-movflags','+faststart',str(path)]
    process = subprocess.Popen(args, stdin=subprocess.PIPE)
    try:
        for im in render_frames():
            process.stdin.write(im.tobytes())
        process.stdin.close()
        if process.wait() != 0:
            raise RuntimeError('Video encoding failed')
    finally:
        if process.poll() is None:
            process.kill()
            process.wait()
    return Path(path)

if __name__ == '__main__':
    import sys
    create_video(sys.argv[1] if len(sys.argv)>1 else 'road_background.mp4')
