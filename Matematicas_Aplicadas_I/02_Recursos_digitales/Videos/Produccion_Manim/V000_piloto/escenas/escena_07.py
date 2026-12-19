"""Visualiza el equilibrio entre error de secante y ruido de medición."""

from pathlib import Path

import numpy as np
from manim import *


class CompromisoDeError(Scene):
    def construct(self):
        self.camera.background_color = "#08111F"
        root = Path(__file__).resolve().parents[3]
        self.add_sound(str(root / "media" / "audio" / "V000_Andres" / "escena_07.wav"))
        cyan, amber, red = "#54D6E8", "#FFC857", "#FF5A68"
        muted, white = "#8EA3B7", "#EAF2F8"

        header = Text("¿CUÁNTO CONVIENE ACERCARSE?", font_size=23, color=white, weight=BOLD)
        header.to_edge(UP,buff=0.34)
        self.play(FadeIn(header,shift=0.12*DOWN),run_time=0.6)

        # With an ideal signal, shorter secants approach the local tangent.
        axes=Axes(x_range=[-4,4,2],y_range=[-1.5,1.5,1],x_length=7.3,y_length=3.4,
                  axis_config={"color":"#54718B","include_ticks":False},tips=False).shift(LEFT*0.6+DOWN*0.35)
        f=lambda x:0.48*np.sin(0.75*x)+0.05*x
        curve=axes.plot(f,x_range=[-4,4],color=cyan,stroke_width=4)
        label=Text("señal ideal",font_size=16,color=cyan).to_corner(UL,buff=0.5).shift(DOWN*0.75)
        x0=0.25
        h=ValueTracker(2.7)
        a=axes.c2p(x0,f(x0))
        def b():
            x=x0+h.get_value()
            return axes.c2p(x,f(x))
        da=Dot(a,radius=0.09,color=amber)
        db=always_redraw(lambda:Dot(b(),radius=0.09,color=amber))
        secant=always_redraw(lambda:Line(a,b(),color=amber,stroke_width=3))
        self.play(Create(axes),Create(curve),FadeIn(label),run_time=1.4)
        self.play(FadeIn(da),FadeIn(db),Create(secant),run_time=0.7)
        self.play(h.animate.set_value(0.3),run_time=3.4,rate_func=smooth)
        ideal_note=Text("datos perfectos → h pequeño mejora la aproximación",font_size=17,color=amber)
        ideal_note.to_edge(DOWN,buff=0.38)
        self.play(FadeIn(ideal_note),run_time=0.5)
        self.wait(3.4)

        # A noisy instrument does not trace the same curve twice.
        noisy=axes.plot(lambda x:f(x)+0.12*np.sin(11*x)+0.045*np.sin(21*x),
                        x_range=[-4,4],color=red,stroke_width=2.5)
        sensor=VGroup(
            RoundedRectangle(width=1.8,height=1.05,corner_radius=0.12,color="#54718B",
                             fill_color="#102537",fill_opacity=1),
            Text("SENSOR",font_size=17,color=white,weight=BOLD),
            MathTex(r"f_k+\varepsilon_k",font_size=23,color=red),
        )
        sensor[1].move_to(sensor[0].get_top()+DOWN*0.28)
        sensor[2].move_to(sensor[0].get_center()+DOWN*0.18)
        sensor.to_corner(UR,buff=0.5).shift(DOWN*0.75)
        noise_note=Text("cada lectura trae ruido",font_size=16,color=red).next_to(sensor,DOWN,buff=0.15)
        self.play(FadeOut(ideal_note),Create(noisy),FadeIn(sensor,shift=0.12*LEFT),FadeIn(noise_note),run_time=1.0)
        self.play(h.animate.set_value(0.08),Indicate(db,color=red),run_time=2.0,rate_func=smooth)
        delta_formula=MathTex(r"\frac{(f_k+\varepsilon_k)-(f_{k-1}+\varepsilon_{k-1})}{h}",
                              color=white,font_size=26).to_edge(DOWN,buff=0.38)
        self.play(Write(delta_formula),run_time=1.0)
        self.play(Indicate(delta_formula,color=red),run_time=0.8)
        self.wait(3.8)

        # Two error channels are functions of the selected interval h.
        self.play(FadeOut(Group(*self.mobjects)),run_time=0.65)
        sim_badge=Text("SIMULACIÓN SINTÉTICA",font_size=15,color=amber,weight=BOLD).to_corner(UR,buff=0.4)
        chart_title=Text("EL INTERVALO CAMBIA DOS ERRORES",font_size=21,color=white)
        chart_title.to_edge(UP,buff=0.35)
        chart=Axes(x_range=[0.005,0.1,0.015],y_range=[0,0.04,0.01],x_length=8.5,y_length=4.3,
                   axis_config={"color":"#54718B","include_ticks":False},tips=False).shift(DOWN*0.25)
        h_label=MathTex(r"h\ (\mathrm{s})",color=muted,font_size=24).next_to(chart.x_axis,RIGHT,buff=0.12)
        e_label=Text("error relativo",font_size=16,color=muted).next_to(chart.y_axis,UP,buff=0.1)
        # Illustrative model chosen to put this simulation's minimum at h=0.02 s.
        approximation=lambda z:0.3*z
        noise=lambda z:0.00012/z
        total=lambda z:approximation(z)+noise(z)
        e_approx=chart.plot(approximation,x_range=[0.005,0.1],color=cyan,stroke_width=4)
        e_noise=chart.plot(noise,x_range=[0.005,0.1],color=red,stroke_width=4)
        e_total=chart.plot(total,x_range=[0.005,0.1],color=amber,stroke_width=5)
        legend=VGroup(
            Text("aproximación",font_size=16,color=cyan),
            Text("ruido amplificado",font_size=16,color=red),
            Text("error total",font_size=16,color=amber,weight=BOLD),
        ).arrange(DOWN,aligned_edge=LEFT,buff=0.12).to_corner(UL,buff=0.45).shift(DOWN*0.8)
        self.play(FadeIn(chart_title),FadeIn(sim_badge),Create(chart),FadeIn(h_label),FadeIn(e_label),run_time=1.0)
        self.play(Create(e_approx),FadeIn(legend[0]),run_time=1.6)
        self.play(Create(e_noise),FadeIn(legend[1]),run_time=1.6)
        self.play(Create(e_total),FadeIn(legend[2]),run_time=1.6)
        self.wait(1.5)

        # A particle rolls down the total-error curve to its minimum.
        minimum_h=0.02
        min_point=chart.c2p(minimum_h,total(minimum_h))
        particle=Dot(chart.c2p(0.095,total(0.095)),radius=0.13,color=white)
        path=VMobject().set_points_as_corners([
            chart.c2p(hh,total(hh)) for hh in np.linspace(0.095,minimum_h,80)
        ])
        self.add(particle)
        self.play(MoveAlongPath(particle,path),run_time=5.2,rate_func=smooth)
        minimum_dot=Dot(min_point,radius=0.11,color=amber)
        vertical=DashedLine(chart.c2p(minimum_h,0),min_point,color=amber,dash_length=0.08)
        min_text=MathTex(r"h\approx0.02\,\mathrm{s}",color=amber,font_size=29).next_to(minimum_dot,DOWN,buff=0.28)
        caveat=Text("mínimo ilustrativo; depende de la señal, el sensor y el ruido",
                    font_size=16,color=white).to_edge(DOWN,buff=0.32)
        self.play(FadeIn(minimum_dot),Create(vertical),FadeIn(min_text),run_time=0.75)
        self.play(FadeIn(caveat),run_time=0.55)
        self.wait(5.2)

        # The dial reinforces that no interval works for every instrument.
        self.play(FadeOut(Group(*self.mobjects)),run_time=0.7)
        decision=Text("EL MEJOR INTERVALO DEPENDE DEL SISTEMA",font_size=23,color=white,weight=BOLD)
        decision.to_edge(UP,buff=0.38)
        rail=Line(LEFT*4.5,RIGHT*4.5,color="#54718B",stroke_width=5).shift(DOWN*0.1)
        knob=Dot(LEFT*4.3+DOWN*0.1,radius=0.23,color=amber)
        endpoints=VGroup(
            Text("pequeño",font_size=17,color=red).next_to(rail,DOWN,buff=0.25).to_edge(LEFT,buff=1.25),
            Text("grande",font_size=17,color=cyan).next_to(rail,DOWN,buff=0.25).to_edge(RIGHT,buff=1.25),
        )
        domains=VGroup(
            Text("SEÑAL",font_size=18,color=cyan,weight=BOLD),
            Text("SENSOR",font_size=18,color=amber,weight=BOLD),
            Text("RUIDO",font_size=18,color=red,weight=BOLD),
        ).arrange(RIGHT,buff=0.8).move_to(DOWN*1.45)
        self.play(FadeIn(decision),Create(rail),FadeIn(knob),FadeIn(endpoints),run_time=0.8)
        self.play(knob.animate.move_to(RIGHT*3.8+DOWN*0.1),run_time=4.0)
        self.play(knob.animate.move_to(ORIGIN+DOWN*0.1),FadeIn(domains),run_time=2.5,rate_func=smooth)
        self.play(Indicate(domains,color=amber),run_time=1.5)
        closing=Text("Elegir h es una decisión de ingeniería.",font_size=21,color=white).to_edge(DOWN,buff=0.35)
        self.play(FadeIn(closing,shift=0.12*UP),run_time=0.9)
        self.wait(4.0)
        self.play(FadeOut(Group(*self.mobjects)),run_time=0.4)
