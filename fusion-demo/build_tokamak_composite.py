"""
Build tokamak video with text overlay.

Renders text overlay frames via Manim (transparent background),
then composites them onto the tokamak video with ffmpeg overlay filter.
"""

import subprocess
import os
import argparse
from manim import *


QUALITY_MAP = {
    "low": {"width": 854, "height": 480, "fps": 15, "suffix": "low"},
    "medium": {"width": 1280, "height": 720, "fps": 30, "suffix": "medium"},
    "high": {"width": 1920, "height": 1080, "fps": 60, "suffix": "high"},
    "4k": {"width": 3840, "height": 2160, "fps": 60, "suffix": "4k"},
}

TEMP_DIR = "/tmp/fusion_build"
TOKAMAK_VIDEO = "assets/videos/tokamak-video.mp4"
DURATION = 10


class TokamakTextOverlay(Scene):
    """Render text overlay with semi-transparent background."""

    def construct(self):
        self.camera.background_color = BLACK

        # Semi-transparent overlay bar at bottom
        bar = Rectangle(
            width=config.frame_width, height=1.8,
            fill_color=BLACK, fill_opacity=0.65, stroke_width=0
        )
        bar.to_edge(DOWN, buff=0)
        self.add(bar)

        # Phase 1: First text
        self.wait(1.0)

        text1 = Text(
            "Fusion energy: nearly unlimited,\nsafe, reliable power",
            font_size=32, color=WHITE, font="Arial", line_spacing=1.2
        )
        text1.to_edge(DOWN, buff=0.4)

        self.play(Write(text1), run_time=1.0)
        self.wait(1.5)

        # Phase 2: Second text
        text2 = Text(
            "But simulations run for days\non the largest supercomputers",
            font_size=32, color=WHITE, font="Arial", line_spacing=1.2
        )
        text2.to_edge(DOWN, buff=0.4)

        self.play(FadeOut(text1), run_time=0.3)
        self.play(Write(text2), run_time=1.0)
        self.wait(1.5)

        # Phase 3: Third text (gold)
        text3 = Text(
            "AI + HPC can now produce results in seconds",
            font_size=36, color="#f1c40f", font="Arial", weight=BOLD
        )
        text3.to_edge(DOWN, buff=0.5)

        self.play(FadeOut(text2), run_time=0.3)
        self.play(Write(text3), run_time=1.0)
        self.wait(1.4)


def build_composite(quality):
    q = QUALITY_MAP[quality]
    w, h = q["width"], q["height"]
    fps = q["fps"]
    output = f"{TEMP_DIR}/tokamak_composite_{q['suffix']}.mp4"

    os.makedirs(TEMP_DIR, exist_ok=True)

    # Step 1: Render text overlay via Manim
    config.pixel_height = h
    config.pixel_width = w
    config.frame_rate = fps
    config.output_file = f"TokamakTextOverlay_{q['suffix']}"

    print(f"Rendering text overlay at {quality}...")
    scene = TokamakTextOverlay()
    scene.render()

    overlay_path = f"media/videos/{h}p{fps}/TokamakTextOverlay_{q['suffix']}.mp4"

    # Step 2: Scale tokamak video
    scaled_tokamak = f"{TEMP_DIR}/tokamak_scaled_{q['suffix']}.mp4"
    subprocess.run([
        "ffmpeg", "-y",
        "-i", TOKAMAK_VIDEO,
        "-t", str(DURATION),
        "-vf", f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}",
        "-c:v", "libx264", "-preset", "fast", "-crf", "18",
        "-pix_fmt", "yuv420p", "-an",
        "-r", str(fps),
        scaled_tokamak
    ], capture_output=True)

    # Step 3: Overlay text on tokamak video
    # Use blend mode since we don't have alpha: lighter areas from overlay show on top
    subprocess.run([
        "ffmpeg", "-y",
        "-i", scaled_tokamak,
        "-i", overlay_path,
        "-filter_complex",
        f"[0:v][1:v]overlay=0:0:shortest=1[outv]",
        "-map", "[outv]",
        "-c:v", "libx264", "-preset", "fast", "-crf", "18",
        "-t", str(DURATION),
        output
    ], capture_output=True)

    if os.path.exists(output):
        print(f"Built tokamak composite: {output}")
    else:
        print("ERROR: Composite failed, check ffmpeg output")

    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build tokamak video composite")
    parser.add_argument("quality", nargs="?", default="low",
                        choices=["low", "medium", "high", "4k"])
    args = parser.parse_args()
    build_composite(args.quality)
