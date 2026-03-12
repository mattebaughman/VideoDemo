"""
Segment 9: Closing slide with future directions.

Shows what comes next, then fades to the title slide with team credits.
"""

from manim import *
import argparse


class ClosingSlide(Scene):
    def construct(self):
        self.camera.background_color = "#0d1b2a"

        # Phase 1: Future directions
        title = Text("What Comes Next", font_size=36, color=WHITE,
                      font="Arial", weight=BOLD)
        title.to_edge(UP, buff=0.8)

        bullets = [
            "LLM-based agentic orchestration layer",
            "Full experimental + simulation data training",
            "NSTX-U digital twin integration",
            "Fusion Knowledge Agent",
        ]

        bullet_texts = VGroup()
        for i, txt in enumerate(bullets):
            bullet = Text(f"  {txt}", font_size=24, color=WHITE, font="Arial")
            bullet.move_to(UP * (1.0 - i * 0.8))
            bullet.align_to(LEFT * 4, LEFT)
            bullet_texts.add(bullet)

        self.play(Write(title), run_time=0.5)
        for bt in bullet_texts:
            self.play(FadeIn(bt, shift=RIGHT * 0.3), run_time=0.5)

        self.wait(0.5)

        # Phase 2: IGNOS in gold
        ignos_text = Text("IGNOS", font_size=72, color="#f1c40f",
                           font="Arial", weight=BOLD)
        ignos_text.move_to(DOWN * 2.0)

        self.play(Write(ignos_text), run_time=1.0)
        self.wait(1.5)

        # Phase 3: Fade to title slide
        self.play(
            FadeOut(title), FadeOut(bullet_texts), FadeOut(ignos_text),
            run_time=0.8
        )

        # Show team credits via title slide
        title_slide = ImageMobject("assets/images/title_slide.png")
        title_slide.scale_to_fit_height(config.frame_height)
        title_slide.move_to(ORIGIN)
        title_slide.set_opacity(0)

        self.add(title_slide)
        self.play(title_slide.animate.set_opacity(1), run_time=1.0)
        self.wait(3.0)

        # Fade to black
        self.play(title_slide.animate.set_opacity(0), run_time=1.5)
        self.wait(0.5)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Closing Slide Animation")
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
    config.output_file = f"ClosingSlide_{args.quality}"

    print(f"Rendering at {args.quality} quality: {width}x{height} @ {fps}fps")
    scene = ClosingSlide()
    scene.render()

    if args.preview:
        import subprocess
        output_path = f"media/videos/{height}p{fps}/ClosingSlide_{args.quality}.mp4"
        subprocess.run(["open", output_path])
