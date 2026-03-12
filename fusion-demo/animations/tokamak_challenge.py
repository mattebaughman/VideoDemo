"""
Segment 2: Tokamak video with animated text overlays.

Uses Manim VideoMobject to play tokamak footage with Write/FadeIn text.
If VideoMobject fails, use build_tokamak_composite.py as ffmpeg fallback.
"""

from manim import *
import argparse


class TokamakChallenge(Scene):
    def construct(self):
        self.camera.background_color = "#0d1b2a"

        # Load tokamak video as background
        video = VideoMobject(
            "assets/videos/tokamak-video.mp4",
            speed=1.0,
        )
        video.scale_to_fit_height(config.frame_height)
        video.move_to(ORIGIN)

        # Semi-transparent dark overlay for text readability
        overlay = Rectangle(
            width=config.frame_width, height=config.frame_height,
            fill_color=BLACK, fill_opacity=0.3, stroke_width=0
        )
        overlay.move_to(ORIGIN)

        self.add(video)
        self.add(overlay)

        # Phase 1: Brief hold with just the video
        self.wait(1.0)

        # Phase 2: First text
        text1 = Text(
            "Fusion energy: nearly unlimited,\nsafe, reliable power",
            font_size=36, color=WHITE, font="Arial",
            line_spacing=1.3
        )
        text1.to_edge(DOWN, buff=1.0)

        # Add dark background behind text for readability
        text1_bg = Rectangle(
            width=text1.width + 0.6, height=text1.height + 0.4,
            fill_color=BLACK, fill_opacity=0.6, stroke_width=0,
            corner_radius=0.1
        )
        text1_bg.move_to(text1)

        self.play(FadeIn(text1_bg), Write(text1), run_time=1.5)
        self.wait(1.0)

        # Phase 3: Transition to second text
        text2 = Text(
            "But simulations run for days\non the largest supercomputers",
            font_size=36, color=WHITE, font="Arial",
            line_spacing=1.3
        )
        text2.to_edge(DOWN, buff=1.0)

        text2_bg = Rectangle(
            width=text2.width + 0.6, height=text2.height + 0.4,
            fill_color=BLACK, fill_opacity=0.6, stroke_width=0,
            corner_radius=0.1
        )
        text2_bg.move_to(text2)

        self.play(
            FadeOut(text1), FadeOut(text1_bg),
            FadeIn(text2_bg), Write(text2),
            run_time=1.5
        )
        self.wait(1.0)

        # Phase 4: Third text (highlight in gold)
        text3 = Text(
            "AI + HPC can now produce\nresults in seconds",
            font_size=40, color="#f1c40f", font="Arial",
            weight=BOLD, line_spacing=1.3
        )
        text3.to_edge(DOWN, buff=1.0)

        text3_bg = Rectangle(
            width=text3.width + 0.6, height=text3.height + 0.4,
            fill_color=BLACK, fill_opacity=0.6, stroke_width=0,
            corner_radius=0.1
        )
        text3_bg.move_to(text3)

        self.play(
            FadeOut(text2), FadeOut(text2_bg),
            FadeIn(text3_bg), Write(text3),
            run_time=1.5
        )
        self.wait(1.5)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Tokamak Challenge Animation")
    parser.add_argument("quality", nargs="?", default="low",
                        choices=["low", "medium", "high", "4k"])
    parser.add_argument("--preview", "-p", action="store_true")
    args = parser.parse_args()

    QUALITY_MAP = {
        "low": (480, 854, 15),
        "medium": (720, 1280, 30),
        "high": (1080, 1920, 60),
        "4k": (2160, 3840, 60),
    }

    height, width, fps = QUALITY_MAP[args.quality]
    config.pixel_height = height
    config.pixel_width = width
    config.frame_rate = fps
    config.output_file = f"TokamakChallenge_{args.quality}"

    print(f"Rendering at {args.quality} quality: {width}x{height} @ {fps}fps")
    scene = TokamakChallenge()
    scene.render()

    if args.preview:
        import subprocess
        output_path = f"media/videos/{height}p{fps}/TokamakChallenge_{args.quality}.mp4"
        subprocess.run(["open", output_path])
