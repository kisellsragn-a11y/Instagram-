from manim import *
import random
config.pixel_width=1080; config.pixel_height=1920; config.frame_width=9; config.frame_height=16
BG="#ffffff"; ACC="#e8b33c"; BLUE="#2f7fc1"
PALETTE=["#e4572e","#f2a007","#2f7fc1","#2ea36b","#8e44ad","#e84393"]
ROWS=10; DX=0.62; DY=0.52; TOP=4.6

class Galton(Scene):
    def construct(self):
        self.camera.background_color=BG
        title=Text("every bounce is random",font_size=46,weight=BOLD,color=BLACK).to_edge(UP,buff=0.8)
        self.play(Write(title),run_time=1.0)

        # Xiaohei: black blob, white dot eyes, thin legs, on a ladder pouring
        body=Ellipse(width=0.95,height=1.35,fill_color=BLACK,fill_opacity=1,stroke_color=BLACK,stroke_width=3).move_to([-3.15,5.55,0])
        eyes=VGroup(Dot([-3.30,5.78,0],radius=0.045,color=WHITE),Dot([-3.02,5.78,0],radius=0.045,color=WHITE))
        legs=VGroup(Line([-3.35,4.88,0],[-3.35,4.25,0],stroke_width=5,color=BLACK),Line([-2.95,4.88,0],[-2.95,4.25,0],stroke_width=5,color=BLACK))
        ladder=VGroup(Line([-3.62,4.25,0],[-3.85,2.45,0],stroke_width=4,color=BLUE),Line([-2.68,4.25,0],[-2.91,2.45,0],stroke_width=4,color=BLUE))
        for i in range(4):
            y=3.95-i*0.42; ladder.add(Line([-3.66-(3.95-y)*0.13,y,0],[-2.72-(3.95-y)*0.13,y,0],stroke_width=3,color=BLUE))
        bucket=Polygon([-2.55,5.55,0],[-1.75,5.15,0],[-1.95,4.55,0],[-2.65,4.85,0],stroke_color=BLACK,stroke_width=4,fill_color="#f2a007",fill_opacity=1)
        arm=Line([-2.75,5.45,0],[-2.15,5.30,0],stroke_width=5,color=BLACK)
        xiaohei=VGroup(ladder,legs,body,eyes,bucket,arm).scale(1.25,about_point=np.array([-3.15,5.0,0]))
        self.play(FadeIn(xiaohei,shift=DOWN*0.2),run_time=0.9)
        pegs=VGroup()
        for r in range(ROWS):
            for i in range(r+1):
                x=(i-r/2)*DX; y=TOP-r*DY
                pegs.add(Dot([x,y,0],radius=0.06,color=PALETTE[r%len(PALETTE)]))
        self.play(FadeIn(pegs),run_time=0.8)
        # bins
        base_y=TOP-ROWS*DY-0.35
        bins_x=[(k-5)*DX for k in range(11)]
        walls=VGroup()
        for k in range(12):
            x=(k-5.5)*DX
            walls.add(Line([x,base_y,0],[x,base_y+1.1,0],stroke_width=3,color=BLUE))
        floor=Line([bins_x[0]-DX/2,base_y,0],[bins_x[-1]+DX/2,base_y,0],stroke_width=4,color=BLACK)
        self.play(Create(walls),Create(floor),run_time=0.7)

        random.seed(4)
        counts=[0]*11
        landed=VGroup()
        # animate in batches: each ball path as moving dot, then leave small dot in bin
        NB=160
        for b in range(NB):
            steps=[1 if random.random()<0.5 else -1 for _ in range(ROWS)]
            k=sum(1 for s in steps if s>0)
            # path points
            pts=[[0,TOP+0.55,0]]
            x=0
            for r,s in enumerate(steps):
                x+=s*DX/2
                pts.append([x,TOP-r*DY-0.18,0])
            stack=counts[k]; counts[k]+=1
            land_y=base_y+0.10+stack*0.045
            pts.append([bins_x[k],land_y,0])
            ball=Dot(pts[0],radius=0.08,color=PALETTE[b%len(PALETTE)])
            path=VMobject().set_points_as_corners([np.array(p) for p in pts])
            rt=0.20 if b<20 else 0.055
            self.add(ball)
            self.play(MoveAlongPath(ball,path),run_time=rt,rate_func=linear)
            ball.scale(0.8)
            landed.add(ball)
            if b==19:
                note=Text("one ball: unpredictable",font_size=36,color=BLUE).move_to([0,base_y-0.75,0])
                self.play(FadeIn(note),run_time=0.6)
        note2=Text("160 balls: same shape.",font_size=42,weight=BOLD,color=ACC).move_to([0,base_y-0.75,0])
        self.play(Transform(note,note2),run_time=0.8)
        end=Text("middle bin: about 24.6%\nwait... think again.",font_size=38,color=BLACK,line_spacing=1.3).to_edge(DOWN,buff=0.9)
        self.play(FadeIn(end),run_time=1.0)
        self.wait(1.8)
