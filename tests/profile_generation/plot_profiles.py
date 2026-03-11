from manim import *
import numpy as np
import sys
import os

# Add the assets/python directory to sys.path to import the profile_generator
sys.path.append(os.path.join(os.getcwd(), "assets", "python"))
from profile_generator import generate_profile

class TeProfiles(Scene):
    def construct(self):
        # 1. Generate three H-mode Te profiles
        psi_vals = np.linspace(0, 1.05, 256)
        prof1 = generate_profile(psi_vals, kind="H", model="three_region", seed=10)
        prof2 = generate_profile(psi_vals, kind="H", model="three_region", seed=20)
        prof3 = generate_profile(psi_vals, kind="H", model="three_region", seed=30)
        
        # 2. Setup Axes
        # Use Text for labels to avoid LaTeX dependency
        axes = Axes(
            x_range=[0, 1.1, 0.2],
            y_range=[0, 2.1, 0.5],
            x_length=9,
            y_length=6,
            axis_config={"include_tip": False},
            tips=False
        )
        
        # 3. Add Labels using Text (not Tex)
        x_label = Text("Radial coordinate", font_size=24).next_to(axes.x_axis, DOWN)
        y_label = Text("Temperature (keV)", font_size=24).rotate(90*DEGREES).next_to(axes.y_axis, LEFT)
        
        # Manually add axis numbers since add_coordinates() uses DecimalNumber (which uses Tex)
        x_vals = [0, 0.2, 0.4, 0.6, 0.8, 1.0]
        y_vals = [0, 0.5, 1.0, 1.5, 2.0]
        
        for x in x_vals:
            lbl = Text(str(x), font_size=16).next_to(axes.x_axis.n2p(x), DOWN)
            self.add(lbl)
            
        for y in y_vals:
            lbl = Text(str(y), font_size=16).next_to(axes.y_axis.n2p(y), LEFT)
            self.add(lbl)

        # 4. Plot the curves
        # Use plot_line_graph as it's more direct for discrete data
        curve1 = axes.plot_line_graph(prof1["psi"], prof1["Te"], add_vertex_dots=False, line_color=RED)
        curve2 = axes.plot_line_graph(prof2["psi"], prof2["Te"], add_vertex_dots=False, line_color=GREEN)
        curve3 = axes.plot_line_graph(prof3["psi"], prof3["Te"], add_vertex_dots=False, line_color=BLUE)
        
        # 5. Add to scene
        self.add(axes, x_label, y_label, curve1, curve2, curve3)
