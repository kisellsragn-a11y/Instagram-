from manim import *
import random
config.pixel_width=1080; config.pixel_height=1920; config.frame_width=9; config.frame_height=16
PALETTE=["#e4572e","#f2a007","#2f7fc1","#2ea36b","#8e44ad","#e84393"]
GOLD="#f2a007"; RED="#e4572e"; GREEN="#2ea36b"; BLUE="#2f7fc1"

def house(x,y,color):
    body=Square(side_length=0.72,fill_color=color,fill_opacity=0.9,stroke_color=BLACK,stroke_width=3).move_to([x,y,0])
    roof=Polygon([x-0.48,y+0.36,0],[x+0.48,y+0.36,0],[x,y+0.78,0],fill_color=BLACK,fill_opacity=1,stroke_color=BLACK)
    door=Rectangle(width=0.22,height=0.34,fill_color=WHITE,fill_opacity=1,stroke_color=BLACK,stroke_width=2).move_to([x,y-0.16,0])
    return VGroup(body,roof,door)

def flames(x,y,s=1.0):
    g=VGroup()
    for dx,h,c in [(-0.28,0.75,RED),(0,1.05,"#f27607"),(0.28,0.8,GOLD)]:
        g.add(Polygon([x+dx-0.2*s,y,0],[x+dx+0.2*s,y,0],[x+dx,y+h*s,0],fill_color=c,fill_opacity=0.95,stroke_color=c))
    return g

def xiaohei(cx,cy,s=1.0):
    body=Ellipse(width=1.25*s,height=1.75*s,fill_color=BLACK,fill_opacity=1,stroke_color=BLACK).move_to([cx,cy,0])
    eyes=VGroup(Dot([cx-0.22*s,cy+0.35*s,0],radius=0.07*s,color=WHITE),Dot([cx+0.22*s,cy+0.35*s,0],radius=0.07*s,color=WHITE))
    legs=VGroup(Line([cx-0.3*s,cy-0.85*s,0],[cx-0.3*s,cy-1.55*s,0],stroke_width=7,color=BLACK),
                Line([cx+0.3*s,cy-0.85*s,0],[cx+0.3*s,cy-1.55*s,0],stroke_width=7,color=BLACK))
    armL=Line([cx-0.55*s,cy+0.1*s,0],[cx-1.05*s,cy-0.55*s,0],stroke_width=7,color=BLACK)
    armR=Line([cx+0.55*s,cy+0.1*s,0],[cx+1.15*s,cy+0.55*s,0],stroke_width=7,color=BLACK)
    return VGroup(legs,body,eyes,armL,armR),eyes,armL,armR

class Skewness(Scene):
    def construct(self):
        self.camera.background_color=WHITE
        title=Text("Right 90%. Still broke.",font_size=54,weight=BOLD,color=BLACK).move_to([0,6.15,0])
        sub=Text("FOOLED BY RANDOMNESS - Ep.4",font_size=30,color=BLUE).move_to([0,5.45,0])
        # 10 houses: 5 top, 5 second; 10th burns from frame 1
        houses=VGroup(); pos=[]
        for i in range(10):
            x=-3.2+(i%5)*1.6; y=4.15-(i//5)*1.55; pos.append((x,y))
            houses.add(house(x,y,PALETTE[i%6]))
        fire=flames(pos[9][0],pos[9][1]+0.35,0.9)
        xh,eyes,armL,armR=xiaohei(-2.65,-0.55,1.25)
        bucket=Polygon([-0.55,-1.15,0],[1.85,-1.15,0],[1.55,-2.55,0],[-0.25,-2.55,0],
                       fill_color="#d9d9d9",fill_opacity=1,stroke_color=BLACK,stroke_width=5)
        counter=Text("+0",font_size=64,weight=BOLD,color=GREEN).move_to([2.85,-0.35,0])
        cap=Text("he insures 10 houses",font_size=40,color=BLACK).move_to([0,-3.25,0])
        self.add(title,sub,houses,fire,xh,bucket,counter,cap)
        self.play(fire.animate.scale(1.18,about_point=np.array([pos[9][0],pos[9][1]+0.35,0])),
                  xh.animate.shift(UP*0.12),run_time=0.8,rate_func=there_and_back)
        # 9 premiums drop coins to bucket, counter climbs - numbers by 5s
        bucket_coins=VGroup()
        for i in range(9):
            x,y=pos[i]
            coin=Circle(radius=0.30,fill_color=GOLD,fill_opacity=1,stroke_color=BLACK,stroke_width=3).move_to([x,y-0.55,0])
            plus=Text("+100",font_size=24,weight=BOLD,color=BLACK).move_to(coin.get_center())
            cg=VGroup(coin,plus)
            target=np.array([-0.1+(i%3)*0.62,-1.45-(i//3)*0.34,0])
            newcounter=Text(f"+{(i+1)*100}",font_size=64,weight=BOLD,color=GREEN).move_to(counter.get_center())
            self.play(cg.animate.move_to(target).scale(0.62),Transform(counter,newcounter),run_time=0.34,rate_func=linear)
            bucket_coins.add(cg)
            if i==2:
                self.play(Transform(cap,Text("+100 premium x 9 = +900",font_size=42,weight=BOLD,color=GREEN).move_to(cap.get_center())),run_time=0.3)
        self.play(Transform(cap,Text("9 wins. genius?",font_size=46,weight=BOLD,color=BLUE).move_to(cap.get_center())),
                  xh.animate.shift(UP*0.18),run_time=0.55,rate_func=there_and_back)
        # fire grows
        bigfire=flames(pos[9][0],pos[9][1]+0.3,1.7)
        self.play(Transform(fire,bigfire),
                  Transform(cap,Text("one fire. -1000 claim.",font_size=48,weight=BOLD,color=RED).move_to(cap.get_center())),
                  run_time=0.8)
        # red avalanche empties bucket
        random.seed(49); reds=VGroup()
        for i in range(22):
            c=Circle(radius=0.20,fill_color=RED,fill_opacity=1,stroke_color=BLACK,stroke_width=2).move_to([pos[9][0]+random.uniform(-0.4,0.4),pos[9][1]-0.4,0])
            reds.add(c)
        self.add(reds)
        anims=[]
        for i,c in enumerate(reds):
            anims.append(c.animate.move_to([random.uniform(-0.3,1.7),random.uniform(-2.4,-1.3),0]))
        self.play(*anims,run_time=0.9,rate_func=linear)
        neg=Text("-100",font_size=72,weight=BOLD,color=RED).move_to(counter.get_center())
        self.play(FadeOut(bucket_coins),FadeOut(reds),Transform(counter,neg),
                  bucket.animate.rotate(-0.35,about_point=np.array([0.65,-2.55,0])),
                  Transform(cap,Text("net -100. 90% right.",font_size=48,weight=BOLD,color=RED).move_to(cap.get_center())),
                  run_time=0.8)
        # head in hands: arms up to head, eyes down
        self.play(armL.animate.put_start_and_end_on(np.array([-3.3,-0.45,0]),np.array([-3.05,0.35,0])),
                  armR.animate.put_start_and_end_on(np.array([-1.95,-0.45,0]),np.array([-2.25,0.35,0])),
                  eyes.animate.shift(DOWN*0.22),run_time=0.7)
        self.wait(0.5)
        # end card
        self.play(FadeOut(VGroup(houses,fire,xh,bucket,counter,cap,sub)),run_time=0.5)
        rule=Text("Frequency != magnitude.",font_size=42,weight=BOLD,color=BLACK).move_to([0,2.2,0])
        q=Text("Win often or win big?",font_size=54,weight=BOLD,color=RED).move_to([0,0.9,0])
        sign=VGroup(Text("wait... think again;",font_size=46,weight=BOLD,color=BLACK),Text("what a waste",font_size=46,weight=BOLD,color=BLACK)).arrange(DOWN,buff=0.25).move_to([0,-1.15,0])
        self.play(FadeIn(rule,shift=UP*0.2),run_time=0.6)
        self.play(FadeIn(q,shift=UP*0.2),run_time=0.6)
        self.play(FadeIn(sign,shift=UP*0.2),run_time=0.6)
        self.wait(1.4)
