import asyncio
import math
import os
import sys

from departments.story import make_story
from departments.images import make_image
from departments.voice import make_voice
from departments.movement import make_frames
from departments.editing import get_duration, make_scene, join_scenes
from departments import quality

channel = sys.argv[1] if len(sys.argv) > 1 else "noor"
os.makedirs("output", exist_ok=True)

scenes = make_story(channel)
quality.log("قسم القصص", f"عمل قصة من {len(scenes)} مشاهد")

scene_files = []
for i, scene in enumerate(scenes):
    if channel == "colors":
        prompt = "cute colorful cartoon planet for kids, happy colors, bright, 3d animation style"
    else:
        prompt = (
            "cute 3d cartoon little girl with curly brown hair and yellow dress "
            "with a small white cat with red bow, kids story, bright colors, "
            f"action: {scene['action']}"
        )

    image_path = f"output/scene_{i}.jpg"
    audio_path = f"output/scene_{i}.mp3"
    frames_dir = f"output/frames_{i}"
    scene_path = f"output/part_{i}.mp4"

    make_image(prompt, image_path)
    quality.check_file("قسم الصور", image_path)

    asyncio.run(make_voice(scene["text"], audio_path))
    quality.check_file("قسم الصوت", audio_path)

    seconds = math.ceil(get_duration(audio_path))
    make_frames(image_path, scene["action"], frames_dir, seconds=seconds)
    quality.log("قسم الحركة", f"مشهد {i + 1}: حركة {scene['action']}")

    make_scene(frames_dir, audio_path, scene_path)
    quality.check_file("قسم المونتاج", scene_path)
    scene_files.append(scene_path)

join_scenes(scene_files, "output/final_video.mp4")
quality.check_file("قسم المونتاج", "output/final_video.mp4")
quality.log("قسم النشر", "الفيديو جاهز، الرفع هيتفعل بعد ربط اليوتيوب")
quality.save_report(f"تقرير فيديو {channel}")
print("DONE: output/final_video.mp4")
