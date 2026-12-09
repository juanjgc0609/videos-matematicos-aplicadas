"""Cierra V000 y dirige al laboratorio interactivo de sucesiones de secantes."""

from pathlib import Path

import numpy as np
from manim import *


class CierreYLaboratorio(Scene):
    def construct(self):
        self.camera.background_color = "#08111F"
        root = Path(__file__).resolve().parents[3]
        self.add_sound(str(root / "media" / "audio" / "V000_Alex" / "escena_08.wav"))
        cyan, amber, red = "#54D6E8", "#FFC857", "#FF5A68"
        muted, white = "#8EA3B7", "#EAF2F8"

        title=Text("LA MISMA PREGUNTA, EN MUCHOS SISTEMAS",font_size=22,color=muted)
        title.to_edge(UP,buff=0.34)
        self.play(FadeIn(title,shift=0.12*DOWN),run_time=0.55)

        # Six applications return as connected nodes around the sampled signal.
        labels=["RED","CIRCUITO","CONTROL","MECÁNICA","QUÍMICA","MODELO"]
        centers=[
            LEFT*4.5+UP*0.9,LEFT*2.7+UP*1.75,RIGHT*0.1+UP*1.75,
            RIGHT*3.0+UP*0.85,RIGHT*3.7+DOWN*1.0,LEFT*0.2+DOWN*1.65,
        ]
        nodes=VGroup()
        for name,center in zip(labels,centers):
            ring=Circle(radius=0.42,color="#31536B",stroke_width=2).move_to(center)
            dot=Dot(center,radius=0.12,color=cyan)
            tag=Text(name,font_size=13,color=muted).next_to(ring,DOWN,buff=0.06)
            nodes.add(VGroup(ring,dot,tag))
        hub=Dot(ORIGIN,radius=0.14,color=amber)
        spokes=VGroup(*[Line(center,ORIGIN,color="#28445B",stroke_width=2) for center in centers])
        self.play(Create(spokes),LaggedStart(*[FadeIn(node,scale=0.5) for node in nodes],lag_ratio=0.1),
                  FadeIn(hub),run_time=1.4)
        self.play(LaggedStart(*[Indicate(node[1],color=amber,scale_factor=1.5) for node in nodes],
                              lag_ratio=0.2),run_time=3.2)
        unifying=Text("Una rapidez de cambio.",font_size=22,color=white).move_to(DOWN*2.55)
        self.play(FadeIn(unifying,shift=0.1*UP),run_time=0.5)
        self.wait(1.5)

        # The hub becomes a graph, where the derivative is still estimated by secants.
        self.play(FadeOut(nodes),FadeOut(spokes),FadeOut(hub),FadeOut(unifying),run_time=0.6)
        axes=Axes(x_range=[0,10,2],y_range=[-1.4,1.4,1],x_length=8.2,y_length=3.7,
                  axis_config={"color":"#54718B","include_ticks":False},tips=False).shift(DOWN*0.45)
        f=lambda x:0.38*np.sin(0.72*x)+0.04*x
        curve=axes.plot(f,x_range=[0,10],color=cyan,stroke_width=4)
        self.play(Create(axes),Create(curve),run_time=1.3)
        x0=4.4
        h=ValueTracker(3.5)
        point0=axes.c2p(x0,f(x0))
        def point1():
            x=x0+h.get_value()
            return axes.c2p(x,f(x))
        d0=Dot(point0,radius=0.09,color=amber)
        d1=always_redraw(lambda:Dot(point1(),radius=0.09,color=amber))
        secant=always_redraw(lambda:Line(point0,point1(),color=amber,stroke_width=3))
        self.play(FadeIn(d0),FadeIn(d1),Create(secant),run_time=0.6)
        discrete=MathTex(r"\frac{f(t+h)-f(t)}{h}",color=amber,font_size=32).to_corner(UR,buff=0.65)
        derivative=MathTex(r"f'(t)=\lim_{h\to0}\frac{f(t+h)-f(t)}{h}",color=white,font_size=31).to_corner(UL,buff=0.55).shift(DOWN*0.7)
        self.play(Write(discrete),Write(derivative),run_time=0.85)
        self.play(h.animate.set_value(0.55),run_time=3.1,rate_func=smooth)
        self.play(Indicate(secant,color=amber),run_time=0.8)
        self.wait(1.7)

        # The instrument and its noise are part of the practical choice.
        band=axes.plot(lambda x:f(x)+0.06*np.sin(9*x),x_range=[0,10],color=red,stroke_width=2)
        error_tags=VGroup(
            Text("aproximación",font_size=16,color=cyan),
            Text("ruido",font_size=16,color=red),
        ).arrange(RIGHT,buff=0.8).to_edge(DOWN,buff=0.38)
        slider=Line(LEFT*3.4+UP*2.2,RIGHT*3.4+UP*2.2,color="#54718B",stroke_width=3)
        knob=Dot(LEFT*2.7+UP*2.2,radius=0.12,color=amber)
        sample_tag=Text("intervalo de muestreo",font_size=16,color=muted).next_to(slider,UP,buff=0.12)
        self.play(Create(band),FadeIn(error_tags),Create(slider),FadeIn(knob),FadeIn(sample_tag),run_time=0.9)
        self.play(knob.animate.move_to(RIGHT*2.8+UP*2.2),h.animate.set_value(2.1),run_time=1.5)
        self.play(knob.animate.move_to(ORIGIN+UP*2.2),h.animate.set_value(0.55),run_time=1.5,rate_func=smooth)
        self.play(Indicate(error_tags,color=amber),run_time=0.8)

        # A travelling point becomes the lab cursor and its epsilon test.
        particle=Dot(axes.c2p(x0+0.55,f(x0+0.55)),radius=0.16,color=white)
        epsilon=DashedLine(axes.c2p(x0-0.1,f(x0)-0.18),axes.c2p(x0+0.1,f(x0)+0.18),
                           color=amber,dash_length=0.055,stroke_width=3)
        self.play(FadeIn(particle,scale=0.3),particle.animate.move_to(axes.c2p(x0+0.55,f(x0+0.55))),
                  FadeIn(epsilon),run_time=1.2)
        self.play(Transform(particle,Dot(axes.c2p(x0+1.4,f(x0+1.4)),radius=0.16,color=amber)),run_time=1.4)

        # The lab is an invitation to experiment, not a static end card.
        self.play(FadeOut(axes),FadeOut(curve),FadeOut(band),FadeOut(d0),FadeOut(d1),
                  FadeOut(secant),FadeOut(discrete),FadeOut(derivative),FadeOut(error_tags),
                  FadeOut(slider),FadeOut(knob),FadeOut(sample_tag),FadeOut(particle),FadeOut(epsilon),run_time=0.7)
        lab=VGroup(
            Text("LABORATORIO 1",font_size=25,color=amber,weight=BOLD),
            Text("explora la sucesión de secantes",font_size=20,color=white),
            MathTex(r"|m_n-L|<\varepsilon",color=cyan,font_size=35),
            Text("cambia h · fija ε · comprueba el código",font_size=17,color=muted),
        ).arrange(DOWN,buff=0.18)
        lab.move_to(UP*0.15)
        cursor=Dot(lab[2].get_left()+LEFT*0.5,color=red,radius=0.11)
        self.play(FadeIn(lab[0],shift=0.12*UP),run_time=0.55)
        self.play(Write(lab[1]),run_time=0.8)
        self.play(Write(lab[2]),FadeIn(cursor),run_time=0.9)
        self.play(cursor.animate.move_to(lab[2].get_right()+RIGHT*0.5),Write(lab[3]),run_time=1.4)
        self.wait(1.0)

        question=Text("¿QUÉ TAN CERCA BASTA?",font_size=34,color=white,weight=BOLD)
        question.move_to(DOWN*2.35)
        self.play(ReplacementTransform(lab,question),FadeOut(cursor),run_time=0.75)
        self.wait(3.1)
        self.play(FadeOut(Group(*self.mobjects)),run_time=0.4)
