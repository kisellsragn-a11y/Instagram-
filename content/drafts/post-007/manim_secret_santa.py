from manim import *
import random, math
config.pixel_width=1080; config.pixel_height=1920; config.frame_width=9; config.frame_height=16
PALETTE=["#e4572e","#f2a007","#2f7fc1","#2ea36b","#e84393"]

class SecretSanta(Scene):
    def construct(self):
        self.camera.background_color="#ffffff"
        title=Text("Secret Santa maths",font_size=52,weight=BOLD,color=BLACK).to_edge(UP,buff=0.85)
        self.play(Write(title),run_time=0.9)
        body=Ellipse(width=1.35,height=1.9,fill_color=BLACK,fill_opacity=1,stroke_color=BLACK).move_to([-3.0,4.35,0])
        eyes=VGroup(Dot([-3.2,4.75,0],radius=0.06,color=WHITE),Dot([-2.8,4.75,0],radius=0.06,color=WHITE))
        legs=VGroup(Line([-3.3,3.4,0],[-3.3,2.55,0],stroke_width=7,color=BLACK),Line([-2.7,3.4,0],[-2.7,2.55,0],stroke_width=7,color=BLACK))
        hat=Polygon([-3.65,5.2,0],[-2.35,5.2,0],[-2.55,6.05,0],fill_color="#c0392b",fill_opacity=1,stroke_color=BLACK,stroke_width=3)
        pom=Dot([-2.55,6.05,0],radius=0.15,color=WHITE,stroke_color=BLACK,stroke_width=3)
        gift=VGroup(Rectangle(width=1.0,height=0.85,fill_color=PALETTE[3],fill_opacity=1,stroke_color=BLACK,stroke_width=3).move_to([-1.55,3.7,0]),
                    Line([-1.55,3.27,0],[-1.55,4.12,0],stroke_width=6,color="#f2a007"),
                    Line([-2.05,3.7,0],[-1.05,3.7,0],stroke_width=6,color="#f2a007"))
        self.play(FadeIn(VGroup(legs,body,eyes,hat,pom,gift)),run_time=0.8)
        q=Text("10 friends draw names.\nchance NOBODY\ndraws themselves?",font_size=44,weight=BOLD,color=BLACK,line_spacing=1.3).move_to([1.65,4.15,0])
        self.play(Write(q),run_time=1.0)
        # simulate
        random.seed(24); ok=0; N=10000
        for _ in range(N):
            p=list(range(10)); random.shuffle(p)
            ok+=all(p[i]!=i for i in range(10))
        pct=ok/N*100
        sim=Text(f"we simulated {N:,} draws",font_size=38,color=PALETTE[2]).move_to([0,1.55,0])
        self.play(Write(sim),run_time=0.8)
        # bar
        bg=Rectangle(width=7.0,height=0.75,fill_color=GREY_A,fill_opacity=1,stroke_color=BLACK,stroke_width=3).move_to([0,0.55,0])
        fill=Rectangle(width=7.0*pct/100,height=0.75,fill_color="#2ea36b",fill_opacity=1,stroke_width=0).align_to(bg,LEFT).set_y(0.55)
        self.play(FadeIn(bg),run_time=0.4); self.play(GrowFromEdge(fill,LEFT),run_time=1.2)
        result=Text(f"{pct:.1f}%",font_size=84,weight=BOLD,color="#2ea36b").move_to([0,-0.85,0])
        self.play(Write(result),run_time=0.9)
        twist=Text("with 100 friends?\nstill about 36.8%.",font_size=46,weight=BOLD,color=BLACK,line_spacing=1.3).move_to([0,-2.55,0])
        self.play(FadeIn(twist),run_time=0.9)
        why=Text("it settles at 1/e —\nthe same constant as compound interest.",font_size=36,color=GREY_D,line_spacing=1.3).move_to([0,-4.05,0])
        self.play(FadeIn(why),run_time=0.9)
        end=Text("god jul. wait... think again.",font_size=38,weight=BOLD,color="#c0392b").to_edge(DOWN,buff=0.75)
        self.play(Write(end),run_time=0.8); self.wait(1.8)
