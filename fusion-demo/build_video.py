"""
Build final IGNOS demo video.

Combines video segments according to config.yaml timing.
Adapted from caf-example/build_video_with_audio.py.
"""

import subprocess
import os
import argparse
import yaml

# Quality settings
QUALITY_MAP = {
    "low": {"dir": "480p15", "suffix": "low", "width": 854, "height": 480, "fps": 15},
    "medium": {"dir": "720p30", "suffix": "medium", "width": 1280, "height": 720, "fps": 30},
    "high": {"dir": "1080p60", "suffix": "high", "width": 1920, "height": 1080, "fps": 60},
    "4k": {"dir": "2160p60", "suffix": "4k", "width": 3840, "height": 2160, "fps": 60},
}

TEMP_DIR = "/tmp/fusion_build"


def get_video_duration(path):
    """Get video duration in seconds."""
    result = subprocess.run(
        ["ffprobe", "-v", "quiet", "-show_entries", "format=duration", "-of", "csv=p=0", path],
        capture_output=True, text=True
    )
    return float(result.stdout.strip())


def generate_placeholder(output_path, duration, width, height, fps, text="GUI Demo - Placeholder"):
    """Generate a dark placeholder video (plain dark frame, no drawtext needed)."""
    subprocess.run([
        "ffmpeg", "-y",
        "-f", "lavfi", "-i",
        f"color=c=0x0d1b2a:s={width}x{height}:d={duration}:r={fps}",
        "-c:v", "libx264", "-preset", "fast", "-crf", "18",
        "-pix_fmt", "yuv420p",
        output_path
    ], capture_output=True)
    print(f"  Generated placeholder: {output_path}")


def build_video(quality):
    """Build the final video at the specified quality."""
    q = QUALITY_MAP[quality]
    width, height, fps = q["width"], q["height"], q["fps"]
    scale_filter = f"scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height}"

    # Load config
    with open("config.yaml") as f:
        config = yaml.safe_load(f)

    output_file = f"{config['output_filename']}_{quality}.mp4"

    os.makedirs(TEMP_DIR, exist_ok=True)

    segment_files = []

    for i, seg in enumerate(config["segments"]):
        target_duration = seg["duration"]
        output_seg = f"{TEMP_DIR}/seg_{i:02d}.mp4"

        # Resolve path placeholders
        source = seg["source"].format(dir=q["dir"], suffix=q["suffix"])

        # Check if source exists
        if not os.path.exists(source):
            print(f"Segment {i+1} ({seg['name']}): source not found: {source}")
            print(f"  Generating placeholder...")
            generate_placeholder(output_seg, target_duration, width, height, fps,
                                 text=seg["name"].replace("_", " ").title())
            segment_files.append(output_seg)
            continue

        # Handle static image
        if seg["type"] == "slide":
            print(f"Segment {i+1} ({seg['name']}): {source} (static image)")
            subprocess.run([
                "ffmpeg", "-y",
                "-loop", "1", "-i", source,
                "-t", str(target_duration),
                "-vf", scale_filter,
                "-c:v", "libx264", "-preset", "fast", "-crf", "18",
                "-pix_fmt", "yuv420p",
                output_seg
            ], capture_output=True)
            print(f"  Created {target_duration:.1f}s video from image")
            segment_files.append(output_seg)
            continue

        # Handle video/animation
        video_duration = get_video_duration(source)
        print(f"Segment {i+1} ({seg['name']}): {source}")
        print(f"  Video duration: {video_duration:.1f}s, Target: {target_duration:.1f}s")

        if video_duration >= target_duration:
            subprocess.run([
                "ffmpeg", "-y", "-i", source,
                "-t", str(target_duration),
                "-vf", scale_filter,
                "-c:v", "libx264", "-preset", "fast", "-crf", "18",
                "-an",
                output_seg
            ], capture_output=True)
            print(f"  Trimmed to {target_duration:.1f}s")
        else:
            speed_factor = video_duration / target_duration
            pts_factor = 1 / speed_factor
            subprocess.run([
                "ffmpeg", "-y", "-i", source,
                "-vf", f"setpts={pts_factor}*PTS,{scale_filter}",
                "-c:v", "libx264", "-preset", "fast", "-crf", "18",
                "-an",
                output_seg
            ], capture_output=True)
            print(f"  Slowed by {speed_factor:.2f}x to fit {target_duration:.1f}s")

        segment_files.append(output_seg)

    # Concatenate all segments using concat demuxer (more reliable than filter_complex)
    print("\nConcatenating segments...")
    concat_list = f"{TEMP_DIR}/concat_list.txt"
    with open(concat_list, "w") as f:
        for seg_file in segment_files:
            f.write(f"file '{seg_file}'\n")

    cmd = [
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0",
        "-i", concat_list,
        "-c:v", "libx264", "-preset", "fast", "-crf", "18",
        "-pix_fmt", "yuv420p",
        output_file
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Concatenation error: {result.stderr[-500:]}")
        return

    # Report
    final_duration = get_video_duration(output_file)
    file_size = os.path.getsize(output_file) / (1024 * 1024)

    print(f"\nDone! Output: {output_file}")
    print(f"Resolution: {width}x{height}")
    print(f"Duration: {final_duration:.1f}s ({final_duration/60:.1f} min)")
    print(f"Size: {file_size:.1f} MB")
    print(f"\nTemp files kept in {TEMP_DIR} for debugging")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build IGNOS fusion demo video")
    parser.add_argument(
        "quality",
        nargs="?",
        default="low",
        choices=["low", "medium", "high", "4k"],
        help="Output quality (default: low)"
    )
    args = parser.parse_args()

    print(f"Building video at {args.quality} quality...")
    build_video(args.quality)
