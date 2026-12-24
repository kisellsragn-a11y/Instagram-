from manim import *
config.pixel_width=1080; config.pixel_height=1920; config.frame_width=9; config.frame_height=16
BG="#0b0e13"; ACC="#e8b33c"; BLUE="#7fb4c7"; RED="#c75b39"

def door(x,label):
    r=RoundedRectangle(corner_radius=0.12,width=2.1,height=3.4,stroke_color=WHITE,stroke_width=4,fill_color="#1a2230",fill_opacity=1).move_to([x,0.8,0])
    t=Text(label,font_size=54,weight=BOLD).move_to([x,2.0,0])
    knob=Dot([x+0.75,0.8,0],radius=0.09,color=ACC)
    return VGroup(r,t,knob)

class MontyHall(Scene):
    def construct(self):
        self.camera.background_color=BG
        title=Text("3 doors. 1 car.\n2 goats.",font_size=54,weight=BOLD).to_edge(UP,buff=0.8)
        self.play(Write(title),run_time=1.2)
        doors=VGroup(door(-2.6,"1"),door(0,"2"),door(2.6,"3"))
        self.play(FadeIn(doors,lag_ratio=0.2),run_time=1.0)
        pick=Text("you pick door 1",font_size=40,color=ACC).next_to(doors,DOWN,buff=0.6)
        self.play(doors[0][0].animate.set_stroke(ACC,8),Write(pick),run_time=0.9)
        self.wait(0.5)
        goat=Text("🐐",font_size=90).move_to([0,0.8,0])
        host=Text("host opens door 2: a goat",font_size=38).next_to(pick,DOWN,buff=0.35)
        self.play(doors[1][0].animate.set_fill(BG,1),FadeIn(goat),Write(host),run_time=1.0)
        q=Text("stay with 1 — or switch to 3?",font_size=42,weight=BOLD,color=ACC).next_to(host,DOWN,buff=0.5)
        self.play(Write(q),run_time=0.9); self.wait(1.0)
        # simulation result
        self.play(FadeOut(VGroup(title,doors,pick,goat,host,q)),run_time=0.8)
        head=Text("we played 900 games",font_size=46,weight=BOLD).to_edge(UP,buff=1.1)
        self.play(Write(head),run_time=0.9)
        # bars: stay 279 (31%), switch 621 (69%)
        base=DOWN*3.2
        stay_bar=Rectangle(width=2.2,height=2.2,fill_color=BLUE,fill_opacity=1,stroke_width=0).move_to(LEFT*1.9+DOWN*2.1)
        switch_bar=Rectangle(width=2.2,height=4.9,fill_color=ACC,fill_opacity=1,stroke_width=0).move_to(RIGHT*1.9+DOWN*0.75)
        stay_lab=Text("STAY\n279 wins\n31%",font_size=38,line_spacing=1.25).next_to(stay_bar,UP,buff=0.35)
        switch_lab=Text("SWITCH\n621 wins\n69%",font_size=38,weight=BOLD,line_spacing=1.25).next_to(switch_bar,UP,buff=0.35)
        self.play(GrowFromEdge(stay_bar,DOWN),GrowFromEdge(switch_bar,DOWN),run_time=1.6)
        self.play(FadeIn(stay_lab),FadeIn(switch_lab),run_time=0.9)
        why=Text("your first pick was right 1 time in 3.\nswitching wins the other 2.",font_size=36,line_spacing=1.3).to_edge(DOWN,buff=1.5)
        end=Text("wait... think again.",font_size=40,color=ACC,weight=BOLD).to_edge(DOWN,buff=0.75)
        self.play(FadeIn(why),run_time=1.0); self.play(Write(end),run_time=0.8); self.wait(1.6)
