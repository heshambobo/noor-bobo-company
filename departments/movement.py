import math
import os
from PIL import Image

def make_frames(image_path, action, out_dir, seconds=4, fps=24):
    os.makedirs(out_dir, exist_ok=True)
    base = Image.open(image_path).convert("RGB").resize((1280, 720))
    total = seconds * fps

    for i in range(total):
        t = i / fps
        frame = Image.new("RGB", (1280, 720), (255, 240, 200))

        if action == "happy_jump":
            y = -abs(math.sin(t * 6)) * 35
            x = 0
            scale = 1.0
        elif action == "sad":
            y = min(t * 8, 25)
            x = 0
            scale = 1.0
        elif action == "hug":
            y = 0
            x = 0
            scale = 1.0 + min(t * 0.04, 0.15)
        elif action == "clap":
            y = -abs(math.sin(t * 8)) * 15
            x = math.sin(t * 8) * 8
            scale = 1.0
        elif action == "point":
            y = 0
            x = math.sin(t * 2) * 20
            scale = 1.05
        else:  # wave
            y = -abs(math.sin(t * 4)) * 18
            x = math.sin(t * 4) * 10
            scale = 1.0

        w = int(1280 * scale)
        h = int(720 * scale)
        img = base.resize((w, h))
        frame.paste(img, (int((1280 - w) / 2 + x), int((720 - h) / 2 + y)))
        frame.save(f"{out_dir}/frame_{i:04d}.png")

    print("movement done:", action, total, "frames")
