"""
Segment 1: Title slide with fade-in animation.

Shows the IGNOS title slide with a subtle highlight pulse.
"""

from manim import *
import argparse


class TitleIntro(Scene):
    def construct(self):
        self.camera.background_color = "#0d1b2a"

        # Load title slide
        bg = ImageMobject("assets/images/title_slide.png")
        bg.scale_to_fit_height(config.frame_height)
        bg.move_to(ORIGIN)
        bg.set_opacity(0)

        # Phase 1: Fade in title slide
        self.add(bg)
        self.play(bg.animate.set_opacity(1), run_time=2.0)

        # Phase 2: Subtle highlight pulse on IGNOS area
        # The title "IGNOS - Demo" is roughly in the upper-left area of the slide
        highlight = RoundedRectangle(
            width=5.5, height=1.2, corner_radius=0.2,
            stroke_color=YELLOW, stroke_width=3,
            fill_color=YELLOW, fill_opacity=0.0
        )
        highlight.move_to(LEFT * 2.8 + UP * 2.2)

        self.play(
            highlight.animate.set_fill(opacity=0.08).set_stroke(opacity=0.6),
            run_time=1.0
        )
        self.play(
            highlight.animate.set_fill(opacity=0.0).set_stroke(opacity=0.0),
            run_time=1.0
        )

        # Phase 3: Hold
        self.wait(2.0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Title Intro Animation")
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
    config.output_file = f"TitleIntro_{args.quality}"

    print(f"Rendering at {args.quality} quality: {width}x{height} @ {fps}fps")
    scene = TitleIntro()
    scene.render()

    if args.preview:
        import subprocess
        output_path = f"media/videos/{height}p{fps}/TitleIntro_{args.quality}.mp4"
        subprocess.run(["open", output_path])
