import os
import subprocess

def get_duration(audio_path):
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", audio_path],
        capture_output=True, text=True,
    )
    return float(result.stdout.strip())

def make_scene(frames_dir, audio_path, out_path):
    duration = get_duration(audio_path)
    fade_out_start = max(duration - 0.4, 0)
    cmd = [
        "ffmpeg", "-y",
        "-framerate", "24",
        "-i", f"{frames_dir}/frame_%04d.png",
        "-i", audio_path,
        "-vf", f"fade=t=in:st=0:d=0.4,fade=t=out:st={fade_out_start}:d=0.4",
        "-af", "loudnorm",
        "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-c:a", "aac",
        "-t", str(duration),
        out_path,
    ]
    subprocess.run(cmd, check=True)
    print("scene done:", out_path, duration, "seconds")

def join_scenes(scene_files, out_path):
    with open("list.txt", "w
