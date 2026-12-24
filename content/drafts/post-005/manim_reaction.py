from manim import *
config.pixel_width=1080; config.pixel_height=1920; config.frame_width=9; config.frame_height=16
PALETTE=["#e4572e","#f2a007","#2f7fc1","#2ea36b","#8e44ad","#e84393"]

class Reaction(Scene):
    def construct(self):
        self.camera.background_color="#ffffff"
        title=Text("POV: the coin won't stop",font_size=44,weight=BOLD,color=BLACK).to_edge(UP,buff=0.8)
        self.play(Write(title),run_time=0.9)
        # Xiaohei big, left, blank
        body=Ellipse(width=1.7,height=2.4,fill_color=BLACK,fill_opacity=1,stroke_color=BLACK).move_to([-2.7,2.6,0])
        eyes=VGroup(Dot([-2.95,3.05,0],radius=0.07,color=WHITE),Dot([-2.45,3.05,0],radius=0.07,color=WHITE))
        legs=VGroup(Line([-3.05,1.4,0],[-3.05,0.35,0],stroke_width=7,color=BLACK),Line([-2.35,1.4,0],[-2.35,0.35,0],stroke_width=7,color=BLACK))
        arm=Line([-1.9,2.5,0],[-0.9,2.0,0],stroke_width=7,color=BLACK)
        xiaohei=VGroup(legs,body,eyes,arm)
        self.play(FadeIn(xiaohei,shift=UP*0.2),run_time=0.8)
        face=Text("his face:",font_size=34,color=GREY_D).move_to([-2.7,-0.15,0])
        self.play(FadeIn(face),run_time=0.5)
        # coin area right
        streak=Text("HEADS × 0",font_size=48,weight=BOLD,color=BLACK).move_to([1.7,4.6,0])
        odds=Text("odds: 1 in 1",font_size=36,color=PALETTE[2]).move_to([1.7,3.95,0])
        self.play(FadeIn(streak),FadeIn(odds),run_time=0.6)
        history=VGroup()
        for n in range(1,11):
            coin=Circle(radius=0.85,fill_color="#f2a007",fill_opacity=1,stroke_color=BLACK,stroke_width=5).move_to([1.7,2.2,0])
            h=Text("H",font_size=72,weight=BOLD,color=BLACK).move_to([1.7,2.2,0])
            self.play(FadeIn(coin,scale=0.4),FadeIn(h,scale=0.4),run_time=0.28)
            self.play(coin.animate.shift(UP*0.55),h.animate.shift(UP*0.55),run_time=0.18,rate_func=there_and_back)
            new_streak=Text(f"HEADS × {n}",font_size=48,weight=BOLD,color=PALETTE[n%len(PALETTE)]).move_to([1.7,4.6,0])
            new_odds=Text(f"odds: 1 in {2**n:,}",font_size=36,color=PALETTE[2]).move_to([1.7,3.95,0])
            chip=Circle(radius=0.26,fill_color="#f2a007",fill_opacity=1,stroke_color=BLACK,stroke_width=3).move_to([-3.6+(n-1)*0.8,-1.55,0])
            ch=Text("H",font_size=28,weight=BOLD,color=BLACK).move_to(chip.get_center())
            self.play(Transform(streak,new_streak),Transform(odds,new_odds),FadeOut(coin),FadeOut(h),FadeIn(chip),FadeIn(ch),run_time=0.32)
            history.add(chip,ch)
        unchanged=Text("unchanged.",font_size=44,weight=BOLD,color=BLACK).move_to([-2.7,-0.75,0])
        self.play(Write(unchanged),run_time=0.7); self.wait(0.6)
        q=Text("flip 11: tails is due, right?",font_size=42,weight=BOLD,color=BLACK).move_to([0,-2.35,0])
        self.play(Write(q),run_time=0.9); self.wait(0.7)
        coin=Circle(radius=0.85,fill_color="#f2a007",fill_opacity=1,stroke_color=BLACK,stroke_width=5).move_to([1.7,2.2,0])
        h=Text("H",font_size=72,weight=BOLD,color=BLACK).move_to([1.7,2.2,0])
        self.play(FadeIn(coin,scale=0.4),FadeIn(h,scale=0.4),run_time=0.35)
        ans=Text("no. still 50 / 50.\nthe coin has no memory.",font_size=44,weight=BOLD,color=PALETTE[0],line_spacing=1.3).move_to([0,-3.75,0])
        self.play(Write(ans),run_time=1.0)
        end=Text("wait... think again.",font_size=40,weight=BOLD,color=BLACK).to_edge(DOWN,buff=0.8)
        self.play(Write(end),run_time=0.8); self.wait(1.8)
