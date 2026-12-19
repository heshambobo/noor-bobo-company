import os
from PIL import Image, ImageDraw

FIXED_IMAGE = "nor.webp"

def make_fallback(filename):
    img = Image.new("RGB", (1280, 720), (255, 214, 90))
    draw = ImageDraw.Draw(img)
    draw.ellipse([120, 80, 320, 280], fill=(255, 120, 150))
    draw.ellipse([950, 90, 1150, 290], fill=(90, 180, 255))
    draw.rectangle([0, 560, 1280, 720], fill=(140, 220, 140))
    img.save(filename)
    print("fallback image done:", filename)

def make_image(prompt, filename):
    if os.path.exists(FIXED_IMAGE):
        img = Image.open(FIXED_IMAGE).convert("RGB")
        img = img.resize((1280, 720))
        img.save(filename)
        print("fixed characters image done:", filename)
        return True
    make_fallback(filename)
    return True
