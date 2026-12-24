from manim import *
import numpy as np
config.pixel_width=1080; config.pixel_height=1920; config.frame_width=9; config.frame_height=16

IMGS=["assets/bankid.webp","assets/winter.webp","assets/fika.webp","assets/lagom.webp","assets/sfi.webp","assets/friends.webp"]
CURVES=[
    ("BankID & personnummer","#7d3c98",lambda x:9.2-7.8*np.exp(-0.55*x),"the key to everything.\nwithout it, you don't exist."),
    ("Trust winter will end","#2f7fc1",lambda x:max(0.3,8.4-1.65*x),"gone by February."),
    ("Fika addiction","#27ae60",lambda x:0.7+0.092*x*x,"coffee. bun. repeat.\nexponential."),
    ("Saying “lagom”","#e67e22",lambda x:0.9+0.66*x,"not too much. not too little.\njust lagom."),
    ("Swedish skills (SFI)","#d4a017",lambda x:0.6+0.082*x*x+0.2*np.sin(4*x),"slow... then suddenly\nyou dream in Swedish."),
    ("Swedish friends","#e74c3c",lambda x:0.4+0.045*x*x,"only 16% say it's easy.\nthe slowest curve."),
]

class SwedenSlides(Scene):
    def axes(self):
        ax=Axes(x_range=[0,10,2],y_range=[0,10,2],x_length=6.2,y_length=5.0,
                axis_config={"color":BLACK,"stroke_width":4,"include_tip":True})
        ax.move_to([-0.4,0.9,0])
        xl=Text("Time →",font_size=34,weight=BOLD,color=BLACK).next_to(ax,DOWN,buff=0.22)
        yl=Text("Level",font_size=34,weight=BOLD,color=BLACK).rotate(PI/2).next_to(ax,LEFT,buff=0.12)
        return ax,xl,yl
    def construct(self):
        self.camera.background_color="#ffffff"
        title=Text("TIME IN SWEDEN",font_size=58,weight=BOLD,color=BLACK).to_edge(UP,buff=0.65)
        sub=Text("a foreigner's learning curves",font_size=32,color="#555555").next_to(title,DOWN,buff=0.18)
        self.play(Write(title),FadeIn(sub),run_time=0.9)
        for (name,color,fn,note),img in zip(CURVES,IMGS):
            bg=ImageMobject(img).scale_to_fit_height(16).set_opacity(0.5)
            veil=Rectangle(width=9,height=16,fill_color=WHITE,fill_opacity=0.38,stroke_width=0)
            self.add(bg,veil)
            ax,xl,yl=self.axes()
            label=Text(name,font_size=42,weight=BOLD,color=color).move_to([0,4.55,0])
            graph=ax.plot(fn,x_range=[0,10],color=color,stroke_width=9)
            txt=Text(note,font_size=36,weight=BOLD,color=BLACK,line_spacing=1.3).move_to([0,-3.9,0])
            self.play(FadeIn(ax),FadeIn(xl),FadeIn(yl),Write(label),run_time=0.6)
            self.play(Create(graph),run_time=1.3)
            self.play(FadeIn(txt),run_time=0.6); self.wait(0.9)
            self.play(FadeOut(ax),FadeOut(xl),FadeOut(yl),FadeOut(label),FadeOut(graph),FadeOut(txt),FadeOut(bg),FadeOut(veil),run_time=0.45)
        # total with photo collage background
        collage=Group()
        for i,img in enumerate(IMGS):
            im=ImageMobject(img).scale_to_fit_height(16/3).scale_to_fit_width(4.5)
            im.move_to([-2.25+(i%2)*4.5, 5.33-(i//2)*5.33, 0]).set_opacity(0.5)
            collage.add(im)
        veil=Rectangle(width=9,height=16,fill_color=WHITE,fill_opacity=0.42,stroke_width=0)
        self.add(collage,veil)
        ax,xl,yl=self.axes()
        label=Text("all together",font_size=42,weight=BOLD,color=BLACK).move_to([0,4.55,0])
        self.play(FadeIn(ax),FadeIn(xl),FadeIn(yl),Write(label),run_time=0.6)
        legend=VGroup()
        for name,color,fn,note in CURVES:
            graph=ax.plot(fn,x_range=[0,10],color=color,stroke_width=7)
            legend.add(VGroup(Dot(color=color,radius=0.10),Text(name,font_size=30,weight=BOLD,color=BLACK)).arrange(RIGHT,buff=0.16))
            self.play(Create(graph),run_time=0.85)
        legend.arrange(DOWN,aligned_edge=LEFT,buff=0.16).move_to([-0.7,-4.15,0])
        self.play(FadeIn(legend,lag_ratio=0.1),run_time=0.8)
        punch=Text("everything works.\nexcept making friends.",font_size=36,weight=BOLD,color=BLACK,line_spacing=1.25).move_to([0,-6.45,0])
        self.play(FadeIn(punch),run_time=0.7); self.wait(0.6)
        end=Text("wait... think again; what a waste",font_size=33,weight=BOLD,color="#c0392b").to_edge(DOWN,buff=0.35)
        self.play(Write(end),run_time=0.8); self.wait(1.6)
