from manim import *
import random
config.pixel_width=1080; config.pixel_height=1920; config.frame_width=9; config.frame_height=16
PALETTE=["#e4572e","#f2a007","#2f7fc1","#2ea36b","#e84393"]

class Survivorship(Scene):
    def construct(self):
        self.camera.background_color="#ffffff"
        kicker=Text("FOOLED BY RANDOMNESS — Ep.1",font_size=34,weight=BOLD,color="#c0392b").to_edge(UP,buff=0.7)
        title=Text("100 traders.\nflip a coin.",font_size=54,weight=BOLD,color=BLACK,line_spacing=1.25).next_to(kicker,DOWN,buff=0.35)
        self.play(FadeIn(kicker),Write(title),run_time=1.0)
        random.seed(49)
        dots={}
        group=VGroup()
        for i in range(100):
            r,c=divmod(i,10)
            d=Dot([-3.15+c*0.7,2.55-r*0.62,0],radius=0.21,color=BLACK)
            e=VGroup(Dot(d.get_center()+[-0.07,0.05,0],radius=0.035,color=WHITE),Dot(d.get_center()+[0.07,0.05,0],radius=0.035,color=WHITE))
            m=VGroup(d,e); dots[i]=m; group.add(m)
        self.play(FadeIn(group,lag_ratio=0.01),run_time=1.2)
        rule=Text("tails = fired. heads = genius?",font_size=40,weight=BOLD,color=BLACK).move_to([0,-3.55,0])
        self.play(Write(rule),run_time=0.8)
        alive=list(range(100)); rnd=0
        counter=Text("alive: 100",font_size=42,weight=BOLD,color=PALETTE[2]).move_to([0,-4.35,0])
        self.play(FadeIn(counter),run_time=0.5)
        while len(alive)>1 and rnd<9:
            rnd+=1
            survivors=[i for i in alive if random.random()<0.5] or [alive[0]]
            dead=[i for i in alive if i not in survivors]
            alive=survivors
            new=Text(f"round {rnd} — alive: {len(alive)}",font_size=42,weight=BOLD,color=PALETTE[rnd%5]).move_to([0,-4.35,0])
            self.play(*[dots[i].animate.set_opacity(0.08) for i in dead],Transform(counter,new),run_time=0.85)
            self.wait(0.25)
        winner=dots[alive[0]]
        self.play(winner.animate.scale(3.2).move_to([0,0.6,0]),FadeOut(rule),run_time=1.0)
        crown=Text("👑",font_size=72).next_to(winner,UP,buff=0.15)
        self.play(FadeIn(crown),run_time=0.5)
        punch=Text("meet the genius.\nhe flipped heads 9 times.\nskill? or survivorship?",font_size=44,weight=BOLD,color=BLACK,line_spacing=1.3).move_to([0,-2.6,0])
        self.play(FadeIn(punch),run_time=1.0); self.wait(0.8)
        end=Text("wait... think again; what a waste",font_size=40,weight=BOLD,color="#c0392b").to_edge(DOWN,buff=0.8)
        self.play(Write(end),run_time=0.9); self.wait(1.8)
