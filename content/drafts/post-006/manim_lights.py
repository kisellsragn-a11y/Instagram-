from manim import *
import random
config.pixel_width=1080; config.pixel_height=1920; config.frame_width=9; config.frame_height=16
PALETTE=["#e4572e","#f2a007","#2f7fc1","#2ea36b","#e84393"]

class Lights(Scene):
    def construct(self):
        self.camera.background_color="#ffffff"
        title=Text("why Christmas lights\nALWAYS die",font_size=48,weight=BOLD,color=BLACK,line_spacing=1.25).to_edge(UP,buff=0.8)
        self.play(Write(title),run_time=1.0)
        # Xiaohei with plug
        body=Ellipse(width=1.35,height=1.9,fill_color=BLACK,fill_opacity=1,stroke_color=BLACK).move_to([-3.0,2.9,0])
        eyes=VGroup(Dot([-3.2,3.3,0],radius=0.06,color=WHITE),Dot([-2.8,3.3,0],radius=0.06,color=WHITE))
        legs=VGroup(Line([-3.3,1.95,0],[-3.3,1.0,0],stroke_width=7,color=BLACK),Line([-2.7,1.95,0],[-2.7,1.0,0],stroke_width=7,color=BLACK))
        hat=Polygon([-3.65,3.75,0],[-2.35,3.75,0],[-2.55,4.65,0],fill_color="#c0392b",fill_opacity=1,stroke_color=BLACK,stroke_width=3)
        pom=Dot([-2.55,4.65,0],radius=0.16,color=WHITE,stroke_color=BLACK,stroke_width=3)
        self.play(FadeIn(VGroup(legs,body,eyes,hat,pom)),run_time=0.8)
        # string of 20 bulbs in 2 rows shown, represent 100
        bulbs=VGroup()
        for row in range(3):
            y=3.6-row*1.05
            pts=[]
            for i in range(8):
                x=-0.9+i*0.68
                yy=y-0.22*np.sin(i/7*np.pi)
                pts.append([x,yy,0])
                bulbs.add(Dot([x,yy-0.22,0],radius=0.17,color=PALETTE[(i+row)%5],stroke_color=BLACK,stroke_width=2))
            wire=VMobject().set_points_smoothly([np.array(p) for p in pts]).set_stroke(BLACK,3)
            self.play(Create(wire),run_time=0.35)
        self.play(FadeIn(bulbs,lag_ratio=0.03),run_time=0.9)
        lab=Text("100 bulbs. each 99% reliable.",font_size=40,weight=BOLD,color=BLACK).move_to([0,0.15,0])
        self.play(Write(lab),run_time=0.8); self.wait(0.5)
        # one dies, all out (series)
        dead=bulbs[13]
        cross=VGroup(Line(dead.get_center()+[-0.22,-0.22,0],dead.get_center()+[0.22,0.22,0],stroke_width=6,color="#c0392b"),
                     Line(dead.get_center()+[-0.22,0.22,0],dead.get_center()+[0.22,-0.22,0],stroke_width=6,color="#c0392b"))
        self.play(Create(cross),run_time=0.5)
        self.play(*[b.animate.set_fill(GREY_B,1) for b in bulbs],run_time=0.7)
        one=Text("one dies = all die. (series circuit)",font_size=38,color="#c0392b",weight=BOLD).move_to([0,-0.75,0])
        self.play(Write(one),run_time=0.8)
        maths=Text("all 100 survive: 0.99¹⁰⁰",font_size=44,color=BLACK).move_to([0,-1.85,0])
        result=Text("= 36.6%",font_size=72,weight=BOLD,color=PALETTE[0]).move_to([0,-2.85,0])
        self.play(Write(maths),run_time=0.8); self.play(Write(result),run_time=0.8)
        punch=Text("it's not bad luck.\nit's multiplication.",font_size=42,weight=BOLD,color=BLACK,line_spacing=1.3).move_to([0,-4.35,0])
        self.play(FadeIn(punch),run_time=0.9)
        end=Text("god jul. wait... think again.",font_size=38,weight=BOLD,color="#2ea36b").to_edge(DOWN,buff=0.75)
        self.play(Write(end),run_time=0.8); self.wait(1.8)
