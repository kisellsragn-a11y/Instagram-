from manim import *
import numpy as np
config.pixel_width=1080; config.pixel_height=1920; config.frame_width=9; config.frame_height=16

class Germany(Scene):
    def construct(self):
        self.camera.background_color="#ffffff"
        title=Text("TIME IN GERMANY",font_size=58,weight=BOLD,color=BLACK).to_edge(UP,buff=0.7)
        sub=Text("reality has its own learning curve",font_size=32,color="#555555").next_to(title,DOWN,buff=0.2)
        self.play(Write(title),FadeIn(sub),run_time=0.9)
        ax=Axes(x_range=[0,10,2],y_range=[0,10,2],x_length=6.2,y_length=5.4,
                axis_config={"color":BLACK,"stroke_width":4,"include_tip":True},
                x_axis_config={"include_numbers":False},y_axis_config={"include_numbers":False})
        ax.move_to([-0.4,1.55,0])
        xlabel=Text("Time →",font_size=36,weight=BOLD,color=BLACK).next_to(ax,DOWN,buff=0.25)
        ylabel=Text("Level",font_size=36,weight=BOLD,color=BLACK).rotate(PI/2).next_to(ax,LEFT,buff=0.15)
        self.play(Create(ax),FadeIn(xlabel),FadeIn(ylabel),run_time=0.9)
        curves=[
            ("Paperwork", "#7d3c98", lambda x: 8.6+0.12*x),
            ("Trust in DB", "#2f7fc1", lambda x: max(0.2,8.2-1.75*x)),
            ("Jaywalking", "#e67e22", lambda x: max(0.2,1.2+1.5*x-0.42*x*x)),
            ("Saying “Genau”", "#e74c3c", lambda x: 1.0+0.62*x),
            ("German Skills", "#f2c007", lambda x: 0.7+0.085*x*x+0.22*np.sin(4*x)),
            ("Sparkling Water", "#27ae60", lambda x: 0.6+0.095*x*x),
        ]
        legend=VGroup()
        for i,(name,color,fn) in enumerate(curves):
            graph=ax.plot(fn,x_range=[0,10],color=color,stroke_width=7)
            dot=Dot(color=color,radius=0.11)
            label=Text(name,font_size=30,weight=BOLD,color=BLACK)
            row=VGroup(dot,label).arrange(RIGHT,buff=0.18)
            legend.add(row)
            self.play(Create(graph),run_time=1.15)
        legend.arrange(DOWN,aligned_edge=LEFT,buff=0.18).move_to([-0.6,-3.55,0])
        self.play(FadeIn(legend,lag_ratio=0.12),run_time=1.0)
        punch=Text("paperwork: forever.\ntrust in DB: gone by month two.",font_size=33,weight=BOLD,color=BLACK,line_spacing=1.3).move_to([0,-5.85,0])
        self.play(FadeIn(punch),run_time=0.8); self.wait(0.7)
        end=Text("wait... think again; what a waste",font_size=33,weight=BOLD,color="#c0392b").to_edge(DOWN,buff=0.45)
        self.play(Write(end),run_time=0.8); self.wait(1.6)
