import random
import time
import urllib.parse
import requests
from PIL import Image, ImageDraw

def make_fallback(filename):
    img = Image.new("RGB", (1280, 720), (255, 214, 90))
    draw = ImageDraw.Draw(img)
    draw.ellipse([120, 80, 320, 280], fill=(255, 120, 150))
    draw.ellipse([950, 90, 1150, 290], fill=(90, 180, 255))
    draw.rectangle([0, 560, 1280, 720], fill=(140, 220, 140))
    draw.ellipse([520, 220, 760, 460], fill=(255, 255, 255))
    img.save(filename)
    print("fallback image done:", filename)

def make_image(prompt, filename):
    for attempt in range(3):
        try:
            seed = random.randint(1, 999999)
            url = "https://image.pollinations.ai/prompt/" + urllib.parse.quote(prompt)
            url += f"?width=1280&height=720&nologo=true&seed={seed}"
            response = requests.get(url, timeout=120)
            if response.status_code == 200 and len(response.content) > 10000:
                with open(filename, "wb") as f:
                    f.write(response.content)
                print("image done:", filename)
                return True
            print("image try failed:", response.status_code)
        except Exception as e:
            print("image failed, retrying:", e)
        time.sleep(5)
    make_fallback(filename)
    return True
