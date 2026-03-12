"""
Segment 6: Temperature profile evolutionary optimization.

Shows Te profiles being generated, evaluated (ELM check), and refined
across generations. Uses profile_generator.py for realistic plasma profiles.
"""

from manim import *
import numpy as np
import sys
import os
import argparse

# Import profile generator
sys.path.append(os.path.join(os.getcwd(), "assets", "python"))
from profile_generator import generate_profile


# Profile colors per generation
GEN1_COLORS = [RED, GREEN, BLUE]
GEN2_COLORS = ["#e74c3c", "#27ae60", "#2980b9", "#8e44ad"]
GOLD = "#f1c40f"


class ProfileEvolution(Scene):
    def construct(self):
        self.camera.background_color = "#0d1b2a"

        psi_vals = np.linspace(0, 1.05, 256)

        # Title
        title = Text("Temperature Profile Optimization", font_size=32,
                      color=WHITE, font="Arial", weight=BOLD)
        title.to_edge(UP, buff=0.3)

        # Setup axes
        axes = Axes(
            x_range=[0, 1.1, 0.2],
            y_range=[0, 2.5, 0.5],
            x_length=8,
            y_length=5,
            axis_config={"include_tip": False, "color": GRAY_B},
            tips=False
        )
        axes.move_to(DOWN * 0.3)

        x_label = Text("Normalized radius (psi)", font_size=20, color=GRAY_B,
                         font="Arial")
        x_label.next_to(axes.x_axis, DOWN, buff=0.3)

        y_label = Text("Te (keV)", font_size=20, color=GRAY_B, font="Arial")
        y_label.rotate(90 * DEGREES).next_to(axes.y_axis, LEFT, buff=0.3)

        # Axis tick labels
        for x in [0, 0.2, 0.4, 0.6, 0.8, 1.0]:
            lbl = Text(str(x), font_size=14, color=GRAY_B, font="Arial")
            lbl.next_to(axes.x_axis.n2p(x), DOWN, buff=0.1)
            self.add(lbl)

        for y in [0, 0.5, 1.0, 1.5, 2.0]:
            lbl = Text(str(y), font_size=14, color=GRAY_B, font="Arial")
            lbl.next_to(axes.y_axis.n2p(y), LEFT, buff=0.1)
            self.add(lbl)

        self.play(Write(title), Create(axes), FadeIn(x_label), FadeIn(y_label),
                  run_time=1.5)

        # Phase 1: Generate 3 initial profiles
        gen_label = Text("Generation 1", font_size=24, color=GRAY_B, font="Arial")
        gen_label.to_corner(UR, buff=0.5)
        self.play(FadeIn(gen_label), run_time=0.3)

        profiles_gen1 = []
        curves_gen1 = []
        seeds = [10, 20, 30]

        for i, seed in enumerate(seeds):
            prof = generate_profile(psi_vals, kind="H", model="three_region", seed=seed)
            profiles_gen1.append(prof)

            curve = axes.plot_line_graph(
                prof["psi"], prof["Te"],
                add_vertex_dots=False,
                line_color=GEN1_COLORS[i],
                stroke_width=3
            )
            curves_gen1.append(curve)

        self.play(
            *[Create(c) for c in curves_gen1],
            run_time=2.0
        )

        # Phase 2: ELM Check - reject one profile
        elm_label = Text("ELM Check", font_size=22, color="#f1c40f",
                          font="Arial", weight=BOLD)
        elm_label.next_to(gen_label, DOWN, buff=0.3)
        self.play(FadeIn(elm_label), run_time=0.3)

        # Flash rejected profile red
        self.play(
            curves_gen1[0].animate.set_color(RED).set_stroke(width=5),
            run_time=0.3
        )

        # X mark on rejected
        x_mark = Text("X", font_size=40, color=RED, font="Arial", weight=BOLD)
        x_mark.move_to(axes.c2p(0.3, profiles_gen1[0]["Te"][70]))
        self.play(FadeIn(x_mark), run_time=0.2)

        self.play(Uncreate(curves_gen1[0]), FadeOut(x_mark), run_time=0.8)

        # Check marks on survivors
        for i in [1, 2]:
            check = Text("OK", font_size=18, color=GREEN, font="Arial", weight=BOLD)
            peak_idx = np.argmax(profiles_gen1[i]["Te"])
            check.move_to(axes.c2p(
                profiles_gen1[i]["psi"][peak_idx],
                profiles_gen1[i]["Te"][peak_idx] + 0.15
            ))
            self.play(FadeIn(check), run_time=0.2)
            self.wait(0.1)
            self.play(FadeOut(check), run_time=0.2)

        status = Text("2/3 pass ELM stability", font_size=18, color=GREEN, font="Arial")
        status.next_to(elm_label, DOWN, buff=0.2)
        self.play(FadeIn(status), run_time=0.3)
        self.wait(0.5)

        # Phase 3: Generation 2 - spawn children
        self.play(FadeOut(gen_label), FadeOut(elm_label), FadeOut(status), run_time=0.3)

        gen2_label = Text("Generation 2: Spawn + Evaluate", font_size=22,
                           color=GRAY_B, font="Arial")
        gen2_label.to_corner(UR, buff=0.5)
        self.play(FadeIn(gen2_label), run_time=0.3)

        # Spawn 4 children from surviving profiles
        child_seeds = [21, 22, 31, 32]
        curves_gen2 = []

        for i, seed in enumerate(child_seeds):
            prof = generate_profile(psi_vals, kind="H", model="three_region", seed=seed)
            curve = axes.plot_line_graph(
                prof["psi"], prof["Te"],
                add_vertex_dots=False,
                line_color=GEN2_COLORS[i],
                stroke_width=2
            )
            curves_gen2.append(curve)

        self.play(
            *[Create(c) for c in curves_gen2],
            run_time=1.5
        )

        # Reject one child
        self.wait(0.3)
        self.play(
            curves_gen2[2].animate.set_color(RED).set_stroke(width=4),
            run_time=0.3
        )
        self.play(Uncreate(curves_gen2[2]), run_time=0.5)

        matey_label = Text("MATEY evaluates plasma edge", font_size=18,
                            color="#2ecc71", font="Arial")
        matey_label.next_to(gen2_label, DOWN, buff=0.3)
        self.play(FadeIn(matey_label), run_time=0.3)
        self.wait(0.8)

        # Phase 4: Convergence
        self.play(FadeOut(gen2_label), FadeOut(matey_label), run_time=0.3)

        gen3_label = Text("Generation 3: Convergence", font_size=22,
                           color=GRAY_B, font="Arial")
        gen3_label.to_corner(UR, buff=0.5)
        self.play(FadeIn(gen3_label), run_time=0.3)

        # Fade out weaker profiles, highlight best
        remaining_gen2 = [curves_gen2[0], curves_gen2[1], curves_gen2[3]]
        self.play(
            *[c.animate.set_stroke(opacity=0.3) for c in remaining_gen2],
            *[c.animate.set_stroke(opacity=0.3) for c in curves_gen1[1:]],
            run_time=0.8
        )

        # Highlight the "best" profile
        best_prof = generate_profile(psi_vals, kind="H", model="three_region", seed=22)
        best_curve = axes.plot_line_graph(
            best_prof["psi"], best_prof["Te"],
            add_vertex_dots=False,
            line_color=GOLD,
            stroke_width=4
        )
        self.play(Create(best_curve), run_time=1.0)

        speed_text = Text("< 1 min per profile on single GPU", font_size=18,
                           color=GRAY_B, font="Arial")
        speed_text.next_to(gen3_label, DOWN, buff=0.3)
        self.play(FadeIn(speed_text), run_time=0.5)
        self.wait(1.0)

        # Phase 5: Optimal found
        self.play(FadeOut(gen3_label), FadeOut(speed_text), run_time=0.3)

        # Clear old curves
        self.play(
            *[FadeOut(c) for c in remaining_gen2],
            *[FadeOut(c) for c in curves_gen1[1:]],
            run_time=0.5
        )

        optimal_label = Text("Optimal Profile Found", font_size=28,
                              color=GOLD, font="Arial", weight=BOLD)
        optimal_label.to_corner(UR, buff=0.5)

        speedup = Text("100-1000x faster than\ntraditional simulation", font_size=20,
                        color=WHITE, font="Arial", line_spacing=1.3)
        speedup.next_to(optimal_label, DOWN, buff=0.4)

        self.play(Write(optimal_label), run_time=0.5)
        self.play(FadeIn(speedup), run_time=0.5)

        # Pulse best curve
        self.play(
            best_curve.animate.set_stroke(width=6),
            run_time=0.3
        )
        self.play(
            best_curve.animate.set_stroke(width=4),
            run_time=0.3
        )

        self.wait(1.0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Profile Evolution Animation")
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
    config.output_file = f"ProfileEvolution_{args.quality}"

    print(f"Rendering at {args.quality} quality: {width}x{height} @ {fps}fps")
    scene = ProfileEvolution()
    scene.render()

    if args.preview:
        import subprocess
        output_path = f"media/videos/{height}p{fps}/ProfileEvolution_{args.quality}.mp4"
        subprocess.run(["open", output_path])
