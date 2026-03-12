"""
Segment 5: Inner loop workflow walkthrough.

Animates the workflow diagram step-by-step with highlights and annotations.
Uses inner_loop_workflow.png as background with px_to_manim coordinate mapping.
"""

from manim import *
import argparse


# Workflow steps with approximate pixel centers in the 473x888 image
# (measured from top-left corner)
WORKFLOW_STEPS = [
    {"name": "TECE Profile\nGenerator",     "px": (237, 68),  "color": GREEN,   "desc": "Generate candidate Te profiles"},
    {"name": "HELIOS\nImputation",          "px": (237, 175), "color": "#3498db", "desc": "Impute diagnostics from HELIOS"},
    {"name": "ELM Check",                   "px": (237, 280), "color": "#f1c40f", "desc": "Verify ELM-free condition",
     "diamond": True},
    {"name": "Profile\nTransform",          "px": (237, 383), "color": "#3498db", "desc": "Transform Te(psi) to spatial coords"},
    {"name": "MATEY (XGC)",                 "px": (237, 475), "color": "#3498db", "desc": "Predict core-edge SOL T map"},
    {"name": "MATEY SOLPS\nInference",      "px": (237, 560), "color": "#3498db", "desc": "SOLPS inference for edge region"},
    {"name": "Verify\nOutputs",             "px": (237, 650), "color": "#f1c40f", "desc": "Check Te wall < damage threshold",
     "diamond": True},
    {"name": "Retry or Select\nCandidate",  "px": (237, 745), "color": "#3498db", "desc": "Accept or regenerate via HELIOS"},
    {"name": "Choose Best\nCandidate",      "px": (237, 810), "color": GREEN,   "desc": "Select optimal candidate"},
]


class WorkflowWalkthrough(Scene):
    def construct(self):
        self.camera.background_color = "#0d1b2a"

        # Image dimensions
        img_w, img_h = 473, 888

        # Load and position workflow image on left
        workflow_img = ImageMobject("assets/images/inner_loop_workflow.png")
        workflow_img.scale_to_fit_height(config.frame_height * 0.95)
        workflow_img.move_to(LEFT * 3.8)

        # Calculate scale for coordinate mapping
        displayed_height = config.frame_height * 0.95
        scale = displayed_height / img_h
        img_center_x = -3.8  # Manim x position of image center

        def px_to_manim(px_x, px_y):
            """Convert pixel coords (from top-left) to Manim coords."""
            mx = (px_x - img_w / 2) * scale + img_center_x
            my = (img_h / 2 - px_y) * scale
            return mx, my

        # Phase 1: Fade in workflow image + title
        title = Text("Core-Edge Plasma\nOptimization", font_size=36, color=WHITE,
                      font="Arial", weight=BOLD, line_spacing=1.2)
        title.move_to(RIGHT * 3.5 + UP * 3.2)

        self.play(FadeIn(workflow_img), Write(title), run_time=1.5)
        self.wait(0.5)

        # Phase 2: Step-by-step highlight
        prev_highlight = None
        prev_desc_group = None

        for i, step in enumerate(WORKFLOW_STEPS):
            mx, my = px_to_manim(*step["px"])

            # Create highlight
            if step.get("diamond"):
                highlight = Square(side_length=0.9, color=step["color"],
                                    stroke_width=3, fill_opacity=0.15)
                highlight.rotate(45 * DEGREES)
            else:
                highlight = RoundedRectangle(
                    width=2.2 * scale * 300, height=0.8,
                    corner_radius=0.1,
                    stroke_color=step["color"], stroke_width=3,
                    fill_color=step["color"], fill_opacity=0.12
                )

            highlight.move_to(RIGHT * mx + UP * my)

            # Step number + description on right
            step_num = Text(f"Step {i}", font_size=20, color=step["color"],
                            font="Arial", weight=BOLD)
            step_num.move_to(RIGHT * 2.5 + UP * 0.5)

            step_desc = Text(step["desc"], font_size=22, color=WHITE, font="Arial")
            step_desc.move_to(RIGHT * 3.5 + DOWN * 0.2)

            desc_group = VGroup(step_num, step_desc)

            # Build animations
            anims_in = [FadeIn(highlight)]

            if prev_highlight:
                anims_in.append(prev_highlight.animate.set_stroke(opacity=0.3).set_fill(opacity=0.05))
            if prev_desc_group:
                anims_in.append(FadeOut(prev_desc_group))

            anims_in.append(FadeIn(desc_group))

            # For decision diamonds, flash red then green
            if step.get("diamond"):
                self.play(*anims_in, run_time=0.6)
                self.play(
                    highlight.animate.set_stroke(color=RED),
                    run_time=0.2
                )
                self.play(
                    highlight.animate.set_stroke(color=GREEN),
                    run_time=0.2
                )
                self.wait(0.3)
            else:
                self.play(*anims_in, run_time=0.8)
                self.wait(0.5)

            prev_highlight = highlight
            prev_desc_group = desc_group

        # Phase 3: All steps lit, feedback loop pulse
        self.play(FadeOut(prev_desc_group), run_time=0.3)

        complete_text = Text("Complete Optimization Loop", font_size=28,
                              color="#f1c40f", font="Arial", weight=BOLD)
        complete_text.move_to(RIGHT * 3.5 + UP * 0.0)

        # Feedback arrow visual (left side of workflow image)
        feedback_arrow = Arrow(
            start=RIGHT * (img_center_x - 1.2) + DOWN * 2.5,
            end=RIGHT * (img_center_x - 1.2) + UP * 3.0,
            color="#f1c40f", stroke_width=3
        )

        self.play(
            Write(complete_text),
            Create(feedback_arrow),
            run_time=1.0
        )

        # Pulse the arrow
        self.play(
            feedback_arrow.animate.set_stroke(width=6, opacity=1),
            run_time=0.3
        )
        self.play(
            feedback_arrow.animate.set_stroke(width=3, opacity=0.7),
            run_time=0.3
        )

        self.wait(0.5)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Workflow Walkthrough Animation")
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
    config.output_file = f"WorkflowWalkthrough_{args.quality}"

    print(f"Rendering at {args.quality} quality: {width}x{height} @ {fps}fps")
    scene = WorkflowWalkthrough()
    scene.render()

    if args.preview:
        import subprocess
        output_path = f"media/videos/{height}p{fps}/WorkflowWalkthrough_{args.quality}.mp4"
        subprocess.run(["open", output_path])
