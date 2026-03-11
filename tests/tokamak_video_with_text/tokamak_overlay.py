from manim import *

class TokamakOverlay(Scene):
    def construct(self):
        # 1. Load the video
        # We'll use an ImageMobject of the first frame or a VideoMobject if available.
        # However, Manim's VideoMobject is often used with a file path.
        video = VideoMobject("assets/videos/tokamak-video.mp4")
        
        # 2. Create the text
        text = Text("Real tokamak data", font_size=24, color=WHITE)
        
        # 3. Position the text in the lower-right corner
        # Using a small buffer from the edge
        text.to_corner(DR, buff=0.5)
        
        # 4. Add to scene
        self.add(video)
        self.add(text)
        
        # 5. Play the video duration
        # We need to wait for the length of the video. 
        # The previous ffmpeg output said the duration is 31.80s.
        self.wait(31.80)
