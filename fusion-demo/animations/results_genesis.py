"""
Segment 8: Results and Genesis-aligned capabilities.

Shows speedup stats and Genesis integration capabilities as cards.
"""

from manim import *
import argparse


CARD_COLORS = ["#3498db", "#2ecc71", "#e67e22", "#9b59b6", "#1abc9c"]


class ResultsGenesis(Scene):
    def construct(self):
        self.camera.background_color = "#0d1b2a"

        # Phase 1: Results stats
        results_title = Text("IGNOS Results", font_size=36, color=WHITE,
                              font="Arial", weight=BOLD)
        results_title.to_edge(UP, buff=0.5)

        stat1 = Text("Single profile: < 1 minute on 1 GPU", font_size=28,
                       color=WHITE, font="Arial")
        stat1.move_to(UP * 1.2)

        stat2 = Text("Traditional approach: weeks to months", font_size=28,
                       color=GRAY_B, font="Arial")
        stat2.move_to(UP * 0.3)

        speedup = Text("100-1000x speedup", font_size=36, color="#f1c40f",
                         font="Arial", weight=BOLD)
        speedup.move_to(DOWN * 0.7)

        self.play(Write(results_title), run_time=0.5)
        self.play(FadeIn(stat1, shift=UP * 0.2), run_time=0.6)
        self.play(FadeIn(stat2, shift=UP * 0.2), run_time=0.6)
        self.play(Write(speedup), run_time=0.8)
        self.wait(0.5)

        # Transition
        self.play(
            FadeOut(results_title), FadeOut(stat1), FadeOut(stat2), FadeOut(speedup),
            run_time=0.5
        )

        # Phase 2: Genesis capabilities
        genesis_title = Text("Genesis-Aligned Capabilities", font_size=32,
                              color=WHITE, font="Arial", weight=BOLD)
        genesis_title.to_edge(UP, buff=0.5)
        self.play(Write(genesis_title), run_time=0.5)

        capabilities = [
            "Workflow\nCoordination",
            "Data\nStandardization",
            "Scalable\nRuntime",
            "Agentic\nCapabilities",
            "FusionBench\nEvaluation",
        ]

        cards = VGroup()
        for i, cap in enumerate(capabilities):
            box = RoundedRectangle(
                width=2.2, height=1.6, corner_radius=0.15,
                stroke_color=CARD_COLORS[i], stroke_width=2,
                fill_color=CARD_COLORS[i], fill_opacity=0.12
            )

            label = Text(cap, font_size=16, color=WHITE, font="Arial",
                          line_spacing=1.1)
            label.move_to(box)

            card = VGroup(box, label)
            cards.add(card)

        # Arrange in row (with wrap)
        row1 = VGroup(cards[0], cards[1], cards[2])
        row1.arrange(RIGHT, buff=0.4)
        row1.move_to(UP * 0.3)

        row2 = VGroup(cards[3], cards[4])
        row2.arrange(RIGHT, buff=0.4)
        row2.move_to(DOWN * 1.6)

        for card in cards:
            self.play(FadeIn(card, shift=UP * 0.3), run_time=0.5)

        # Phase 3: AmSC center node
        amsc = RoundedRectangle(
            width=3.0, height=0.8, corner_radius=0.1,
            stroke_color="#f1c40f", stroke_width=2,
            fill_color="#f1c40f", fill_opacity=0.15
        )
        amsc.move_to(DOWN * 0.6)

        amsc_label = Text("American Science Cloud", font_size=18, color="#f1c40f",
                           font="Arial", weight=BOLD)
        amsc_label.move_to(amsc)

        self.play(FadeIn(amsc), FadeIn(amsc_label), run_time=0.5)

        # Connection lines from AmSC to cards
        lines = VGroup()
        for card in cards:
            line = DashedLine(
                amsc.get_center(), card[0].get_center(),
                dash_length=0.1, stroke_color=GRAY_B, stroke_width=1
            )
            lines.add(line)

        self.play(Create(lines), run_time=0.8)

        # Phase 4: Speedup callout
        speedup_text = Text("10x training speedup expected", font_size=24,
                             color="#f1c40f", font="Arial", weight=BOLD)
        speedup_text.to_edge(DOWN, buff=0.4)

        self.play(Write(speedup_text), run_time=0.5)
        self.wait(1.0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Results & Genesis Animation")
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
    config.output_file = f"ResultsGenesis_{args.quality}"

    print(f"Rendering at {args.quality} quality: {width}x{height} @ {fps}fps")
    scene = ResultsGenesis()
    scene.render()

    if args.preview:
        import subprocess
        output_path = f"media/videos/{height}p{fps}/ResultsGenesis_{args.quality}.mp4"
        subprocess.run(["open", output_path])
