"""
Segment 4: HELIOS + MATEY merge into IGNOS.

Shows the two models converging into a unified foundation model.
"""

from manim import *
import argparse


class IgnosFormation(Scene):
    def construct(self):
        self.camera.background_color = "#0d1b2a"

        # Phase 1: Two model boxes
        helios_box = RoundedRectangle(
            width=3.0, height=1.5, corner_radius=0.15,
            stroke_color="#3498db", stroke_width=3,
            fill_color="#3498db", fill_opacity=0.15
        )
        helios_box.move_to(LEFT * 4 + UP * 0.5)

        helios_label = Text("HELIOS", font_size=30, color="#3498db",
                             font="Arial", weight=BOLD)
        helios_label.move_to(helios_box)

        matey_box = RoundedRectangle(
            width=3.0, height=1.5, corner_radius=0.15,
            stroke_color="#2ecc71", stroke_width=3,
            fill_color="#2ecc71", fill_opacity=0.15
        )
        matey_box.move_to(RIGHT * 4 + UP * 0.5)

        matey_label = Text("MATEY", font_size=30, color="#2ecc71",
                            font="Arial", weight=BOLD)
        matey_label.move_to(matey_box)

        self.play(
            FadeIn(helios_box), FadeIn(helios_label),
            FadeIn(matey_box), FadeIn(matey_label),
            run_time=1.0
        )

        # Phase 2: Slide toward center, IGNOS emerges
        ignos_box = RoundedRectangle(
            width=5.0, height=2.0, corner_radius=0.2,
            stroke_color="#f1c40f", stroke_width=4,
            fill_color="#f1c40f", fill_opacity=0.1
        )
        ignos_box.move_to(UP * 0.5)

        ignos_title = Text("IGNOS", font_size=44, color="#f1c40f",
                            font="Arial", weight=BOLD)
        ignos_title.move_to(ignos_box.get_center() + UP * 0.3)

        ignos_sub = Text("Foundation Model for Fusion Energy", font_size=22,
                          color=WHITE, font="Arial")
        ignos_sub.move_to(ignos_box.get_center() + DOWN * 0.4)

        self.play(
            helios_box.animate.move_to(LEFT * 1.8 + UP * 0.5).scale(0.7),
            helios_label.animate.move_to(LEFT * 1.8 + UP * 0.5).scale(0.7),
            matey_box.animate.move_to(RIGHT * 1.8 + UP * 0.5).scale(0.7),
            matey_label.animate.move_to(RIGHT * 1.8 + UP * 0.5).scale(0.7),
            run_time=1.0
        )

        self.play(
            FadeIn(ignos_box), Write(ignos_title), FadeIn(ignos_sub),
            run_time=1.0
        )

        # Phase 3: Agentic orchestrator + XGC-SOLPS inset
        orchestrator_label = Text("Agentic Orchestrator", font_size=20,
                                   color=GRAY_B, font="Arial")
        orchestrator_label.next_to(ignos_box, UP, buff=0.2)

        # Connecting lines
        line_h = Line(
            helios_box.get_right(), ignos_box.get_left() + UP * 0.3,
            stroke_color="#3498db", stroke_width=2
        )
        line_m = Line(
            matey_box.get_left(), ignos_box.get_right() + UP * 0.3,
            stroke_color="#2ecc71", stroke_width=2
        )

        # XGC-SOLPS inset
        xgc_img = ImageMobject("assets/images/XGC-SOLPS-grids.png")
        xgc_img.scale_to_fit_height(2.0)
        xgc_img.move_to(RIGHT * 5 + DOWN * 1.8)

        xgc_border = SurroundingRectangle(
            xgc_img, buff=0.05,
            stroke_color=GRAY_B, stroke_width=1
        )

        self.play(
            Write(orchestrator_label),
            Create(line_h), Create(line_m),
            FadeIn(xgc_img), Create(xgc_border),
            run_time=1.5
        )

        # Phase 4: Genesis Mission badge
        genesis_badge = Text("Genesis Mission", font_size=24, color="#e74c3c",
                              font="Arial", weight=BOLD)
        genesis_badge.next_to(ignos_box, DOWN, buff=0.5)

        self.play(FadeIn(genesis_badge, shift=UP * 0.2), run_time=0.5)
        self.wait(1.0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="IGNOS Formation Animation")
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
    config.output_file = f"IgnosFormation_{args.quality}"

    print(f"Rendering at {args.quality} quality: {width}x{height} @ {fps}fps")
    scene = IgnosFormation()
    scene.render()

    if args.preview:
        import subprocess
        output_path = f"media/videos/{height}p{fps}/IgnosFormation_{args.quality}.mp4"
        subprocess.run(["open", output_path])
