### Can re-run with different quality settings with
### $> manim -q[l|m|h|p|k] curve_replacement.py

from manim import *
import numpy as np

class CurveReplacement(Scene):
    def construct(self):
        # 1. Setup Axes
        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[0, 10, 1],
            x_length=8,
            y_length=6,
            axis_config={"color": BLUE},
            tips=False
        )
        
        # 2. Define Functions
        # Initial curve f(x) = 3 * exp(-0.4 * x)
        # This is higher on the left and smoothly decreases.
        def f(x):
            return 3 * np.exp(-0.4 * x)
            
        # Replacement curve g(x) = f(x) + 0.6 * (x - 1)^2
        # It connects to f(x) at x=1 (2/3 of the way from -3 to 3)
        # It is C1 continuous at x=1 because h(1)=0 and h'(1)=0 where h(x) = 0.6(x-1)^2
        def g(x):
            return f(x) + 0.6 * (x - 1)**2

        # 3. Create Mobjects
        x_min, x_max = -3, 3
        split_x = 1 # 2/3 from -3 is 1: (-3) + (2/3)*(3 - (-3)) = -3 + 4 = 1
        
        # Initial full curve
        initial_curve = axes.plot(f, x_range=[x_min, x_max], color=WHITE)
        
        # Left part to be removed
        left_part_initial = axes.plot(f, x_range=[x_min, split_x], color=WHITE)
        # Right part to remain
        right_part_initial = axes.plot(f, x_range=[split_x, x_max], color=WHITE)
        
        # New replacement part (different color: YELLOW)
        new_left_part = axes.plot(g, x_range=[x_min, split_x], color=YELLOW)
        
        # 4. Animation Sequence
        # Show initial curve
        self.play(Create(initial_curve))
        self.wait(1)
        
        # Prepare for removal: swap full curve with its segments
        self.remove(initial_curve)
        self.add(left_part_initial, right_part_initial)
        
        # Remove leftmost two-thirds
        self.play(Uncreate(left_part_initial), run_time=1.5)
        self.wait(0.5)
        
        # Replace with new curve segment
        self.play(Create(new_left_part), run_time=1.5)
        self.wait(2)
