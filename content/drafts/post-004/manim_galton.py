from manim import *
import random
config.pixel_width=1080; config.pixel_height=1920; config.frame_width=9; config.frame_height=16
BG="#0b0e13"; ACC="#e8b33c"; BLUE="#7fb4c7"
ROWS=10; DX=0.62; DY=0.52; TOP=4.6

class Galton(Scene):
    def construct(self):
        self.camera.background_color=BG
        title=Text("every bounce is random",font_size=46,weight=BOLD).to_edge(UP,buff=0.8)
        self.play(Write(title),run_time=1.0)
        pegs=VGroup()
        for r in range(ROWS):
            for i in range(r+1):
                x=(i-r/2)*DX; y=TOP-r*DY
                pegs.add(Dot([x,y,0],radius=0.055,color=WHITE))
        self.play(FadeIn(pegs),run_time=0.8)
        # bins
        base_y=TOP-ROWS*DY-0.35
        bins_x=[(k-5)*DX for k in range(11)]
        walls=VGroup()
        for k in range(12):
            x=(k-5.5)*DX
            walls.add(Line([x,base_y,0],[x,base_y+1.1,0],stroke_width=3,color=GREY_B))
        floor=Line([bins_x[0]-DX/2,base_y,0],[bins_x[-1]+DX/2,base_y,0],stroke_width=4,color=WHITE)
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
            ball=Dot(pts[0],radius=0.075,color=ACC)
            path=VMobject().set_points_as_corners([np.array(p) for p in pts])
            rt=0.20 if b<20 else 0.055
            self.add(ball)
            self.play(MoveAlongPath(ball,path),run_time=rt,rate_func=linear)
            ball.set_color(BLUE).scale(0.75)
            landed.add(ball)
            if b==19:
                note=Text("one ball: unpredictable",font_size=36,color=BLUE).move_to([0,base_y-0.75,0])
                self.play(FadeIn(note),run_time=0.6)
        note2=Text("160 balls: same shape.",font_size=42,weight=BOLD,color=ACC).move_to([0,base_y-0.75,0])
        self.play(Transform(note,note2),run_time=0.8)
        end=Text("middle bin: about 24.6%\nwait... think again.",font_size=38,line_spacing=1.3).to_edge(DOWN,buff=0.9)
        self.play(FadeIn(end),run_time=1.0)
        self.wait(1.8)
