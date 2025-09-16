import os
import subprocess

def cut_to_mp4(src: str, start_s: float, end_s: float, dst: str | None = None) -> str:
    start_s = float(start_s)
    end_s = float(end_s)
    if end_s <= start_s:
        raise ValueError("end_s должен быть больше start_s")

    dur = end_s - start_s
    if not dst:
        root, _ = os.path.splitext(src)
        dst = f"{root}_{int(start_s)}-{int(end_s)}.mp4"
    elif not dst.lower().endswith(".mp4"):
        dst += ".mp4"

    copy_cmd = [
        "ffmpeg", "-hide_banner", "-loglevel", "error",
        "-ss", f"{start_s:.3f}", "-i", src,
        "-t", f"{dur:.3f}",
        "-map", "0:v:0?", "-map", "0:a:0?",
        "-c", "copy",
        "-movflags", "+faststart",
        "-avoid_negative_ts", "make_zero",
        dst
    ]
    try:
        subprocess.run(copy_cmd, check=True)
        return dst
    except subprocess.CalledProcessError:
        transcode_cmd = [
            "ffmpeg", "-hide_banner", "-loglevel", "error",
            "-ss", f"{start_s:.3f}", "-i", src,
            "-t", f"{dur:.3f}",
            "-map", "0:v:0?", "-map", "0:a:0?",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
            "-c:a", "aac", "-b:a", "192k",
            "-movflags", "+faststart",
            "-avoid_negative_ts", "make_zero",
            dst
        ]
        subprocess.run(transcode_cmd, check=True)
        return dst

out_path = cut_to_mp4("sources/video.mp4", 10, 25)          # -> input_10-25.mp4
