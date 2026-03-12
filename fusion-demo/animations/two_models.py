"""
Segment 3: Introduce HELIOS and MATEY as two pillars of IGNOS.

Side-by-side boxes with bullet points and data flow particles.
"""

from manim import *
import argparse
import numpy as np


COLORS = {
    "helios": "#3498db",
    "matey": "#2ecc71",
    "particle_exp": "#e67e22",
    "particle_sim": "#1abc9c",
}


class TwoModelsIntro(Scene):
    def construct(self):
        self.camera.background_color = "#0d1b2a"

        # Phase 1: Title and two model boxes
        title = Text("Two AI Models for Fusion", font_size=40, color=WHITE,
                      font="Arial", weight=BOLD)
        title.to_edge(UP, buff=0.4)

        # HELIOS box (left)
        helios_box = RoundedRectangle(
            width=5.5, height=4.5, corner_radius=0.2,
            stroke_color=COLORS["helios"], stroke_width=3,
            fill_color=COLORS["helios"], fill_opacity=0.1
        )
        helios_box.move_to(LEFT * 3.5 + DOWN * 0.5)

        helios_title = Text("HELIOS", font_size=36, color=COLORS["helios"],
                             font="Arial", weight=BOLD)
        helios_title.move_to(helios_box.get_top() + DOWN * 0.5)

        helios_sub = Text("Experimental Data", font_size=22, color=GRAY_B, font="Arial")
        helios_sub.next_to(helios_title, DOWN, buff=0.2)

        # MATEY box (right)
        matey_box = RoundedRectangle(
            width=5.5, height=4.5, corner_radius=0.2,
            stroke_color=COLORS["matey"], stroke_width=3,
            fill_color=COLORS["matey"], fill_opacity=0.1
        )
        matey_box.move_to(RIGHT * 3.5 + DOWN * 0.5)

        matey_title = Text("MATEY", font_size=36, color=COLORS["matey"],
                            font="Arial", weight=BOLD)
        matey_title.move_to(matey_box.get_top() + DOWN * 0.5)

        matey_sub = Text("Simulation Data", font_size=22, color=GRAY_B, font="Arial")
        matey_sub.next_to(matey_title, DOWN, buff=0.2)

        self.play(
            Write(title),
            run_time=0.8
        )
        self.play(
            FadeIn(helios_box, shift=RIGHT * 0.5),
            FadeIn(helios_title), FadeIn(helios_sub),
            FadeIn(matey_box, shift=LEFT * 0.5),
            FadeIn(matey_title), FadeIn(matey_sub),
            run_time=1.2
        )

        # Phase 2: Bullet points
        helios_bullets = [
            "Flow-matching model",
            "Diagnostics imputation",
            "Trained on tokamak data",
        ]
        matey_bullets = [
            "Multi-scale transformer",
            "Plasma-state evolution",
            "Trained on XGC + SOLPS",
        ]

        h_bullet_group = VGroup()
        for i, txt in enumerate(helios_bullets):
            bullet = Text(f"  {txt}", font_size=20, color=WHITE, font="Arial")
            bullet.move_to(helios_box.get_center() + UP * (0.5 - i * 0.6) + LEFT * 0.2)
            bullet.align_to(helios_box.get_left() + RIGHT * 0.4, LEFT)
            h_bullet_group.add(bullet)

        m_bullet_group = VGroup()
        for i, txt in enumerate(matey_bullets):
            bullet = Text(f"  {txt}", font_size=20, color=WHITE, font="Arial")
            bullet.move_to(matey_box.get_center() + UP * (0.5 - i * 0.6) + LEFT * 0.2)
            bullet.align_to(matey_box.get_left() + RIGHT * 0.4, LEFT)
            m_bullet_group.add(bullet)

        for hb, mb in zip(h_bullet_group, m_bullet_group):
            self.play(Write(hb), Write(mb), run_time=0.8)

        self.wait(0.5)

        # Phase 3: MATEY architecture inset
        matey_diagram = ImageMobject("assets/images/matey_diagram.png")
        matey_diagram.scale_to_fit_width(4.5)
        matey_diagram.move_to(matey_box.get_bottom() + DOWN * 0.3 + RIGHT * 0.0)
        # Position at bottom of matey box area
        matey_diagram.move_to(DOWN * 3.2 + RIGHT * 3.5)

        diagram_border = SurroundingRectangle(
            matey_diagram, buff=0.05,
            stroke_color=COLORS["matey"], stroke_width=1.5
        )

        self.play(FadeIn(matey_diagram), Create(diagram_border), run_time=1.5)
        self.wait(1.0)

        # Phase 4: Data flow particles
        np.random.seed(42)

        def create_particle(color):
            outer = Dot(radius=0.08, color=color, fill_opacity=0.3)
            inner = Dot(radius=0.05, color=color, fill_opacity=1.0)
            return VGroup(outer, inner)

        # Particles flowing into HELIOS from left
        particles_h = []
        for _ in range(5):
            p = create_particle(COLORS["particle_exp"])
            start = LEFT * 7 + UP * np.random.uniform(-1.5, 0.5)
            p.move_to(start)
            target = helios_box.get_left() + RIGHT * 0.3 + UP * np.random.uniform(-0.5, 0.5)
            particles_h.append((p, target))
            self.add(p)

        # Particles flowing into MATEY from right
        particles_m = []
        for _ in range(5):
            p = create_particle(COLORS["particle_sim"])
            start = RIGHT * 7 + UP * np.random.uniform(-1.5, 0.5)
            p.move_to(start)
            target = matey_box.get_right() + LEFT * 0.3 + UP * np.random.uniform(-0.5, 0.5)
            particles_m.append((p, target))
            self.add(p)

        anims = []
        for p, target in particles_h + particles_m:
            anims.append(p.animate.move_to(target))

        self.play(LaggedStart(*anims, lag_ratio=0.1), run_time=2.0)

        # Fade out particles
        self.play(
            *[FadeOut(p) for p, _ in particles_h + particles_m],
            run_time=0.5
        )

        self.wait(0.5)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Two Models Animation")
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
    config.output_file = f"TwoModelsIntro_{args.quality}"

    print(f"Rendering at {args.quality} quality: {width}x{height} @ {fps}fps")
    scene = TwoModelsIntro()
    scene.render()

    if args.preview:
        import subprocess
        output_path = f"media/videos/{height}p{fps}/TwoModelsIntro_{args.quality}.mp4"
        subprocess.run(["open", output_path])
