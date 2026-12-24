from manim import *
import numpy as np

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9
config.frame_height = 16

BG = "#0b0e13"
ACC = "#e8b33c"
BLUE = "#7fb4c7"

class BirthdayParadox(Scene):
    def construct(self):
        self.camera.background_color = BG
        title = Text("23 people.\nOne shared birthday?", font_size=54, weight=BOLD).to_edge(UP, buff=0.9)
        sub = Text("23 December", font_size=32, color=ACC).next_to(title, DOWN, buff=0.35)
        self.play(Write(title), FadeIn(sub), run_time=1.4)

        n = 23
        center = DOWN * 0.6
        pts = [center + 3.1 * np.array([np.cos(2*np.pi*i/n), np.sin(2*np.pi*i/n), 0]) for i in range(n)]
        dots = VGroup(*[Dot(p, radius=0.09, color=WHITE) for p in pts])
        self.play(FadeIn(dots, lag_ratio=0.05), run_time=1.2)

        lines = VGroup()
        for i in range(n):
            for j in range(i+1, n):
                lines.add(Line(pts[i], pts[j], stroke_width=1, color=BLUE, stroke_opacity=0.35))
        self.play(Create(lines, lag_ratio=0.002), run_time=2.6)

        pair = Line(pts[3], pts[15], stroke_width=7, color=ACC)
        self.play(Create(pair), dots[3].animate.set_color(ACC).scale(1.7), dots[15].animate.set_color(ACC).scale(1.7), run_time=0.9)

        count = Text("253 pairs", font_size=64, weight=BOLD, color=ACC).to_edge(DOWN, buff=2.1)
        formula = Text("23 × 22 ÷ 2", font_size=38).next_to(count, DOWN, buff=0.3)
        self.play(Write(count), FadeIn(formula), run_time=1.1)
        self.wait(0.7)

        prob = Text("50.7%", font_size=110, weight=BOLD).move_to(UP*2.6)
        caption = Text("better than a coin flip", font_size=38, color=ACC).next_to(prob, DOWN, buff=0.4)
        self.play(FadeOut(VGroup(title, sub, lines, pair, count, formula)),
                  dots.animate.scale(0.42).move_to(DOWN*1.9), run_time=1.0)
        self.play(Write(prob), FadeIn(caption), run_time=1.2)

        end = Text("intuition counts people.\nmaths counts pairs.\nwait... think again.", font_size=36, line_spacing=1.3).to_edge(DOWN, buff=1.0)
        self.play(FadeIn(end, shift=UP*0.3), run_time=1.2)
        self.wait(1.6)
