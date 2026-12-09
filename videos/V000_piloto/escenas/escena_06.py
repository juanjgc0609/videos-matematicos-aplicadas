"""Datos sintéticos para explicar la incidencia y el promedio móvil semanal."""

from pathlib import Path

import numpy as np
from manim import *


class CasosYPromedioSemanal(Scene):
    def construct(self):
        self.camera.background_color = "#08111F"
        root = Path(__file__).resolve().parents[3]
        self.add_sound(str(root / "media" / "audio" / "V000_Alex" / "escena_06.wav"))
        cyan, amber, red = "#54D6E8", "#FFC857", "#FF5A68"
        muted, white = "#8EA3B7", "#EAF2F8"

        title = Text("CASOS ACUMULADOS, RITMOS DIARIOS", font_size=21, color=white)
        title.to_edge(UP,buff=0.3)
        synthetic = Text("DATOS SINTÉTICOS · ILUSTRACIÓN, NO CASOS REALES",
                         font_size=15, color=amber, weight=BOLD).to_corner(UR,buff=0.35)
        self.play(FadeIn(title,shift=0.12*DOWN),FadeIn(synthetic),run_time=0.65)

        values = [2,3,4,5,4,1,10,3,4,5,6,5,2,12]
        days = list("LMXJVSD") * 2
        accum = np.cumsum(values).tolist()
        # Left: reported new cases arrive in uneven packets, with weekend delays.
        daily_axes = Axes(x_range=[0,14,1],y_range=[0,13,2],x_length=6.0,y_length=3.25,
                          axis_config={"color":"#54718B","include_ticks":False},tips=False)
        daily_axes.to_edge(LEFT,buff=0.55).shift(DOWN*0.55)
        daily_label=Text("CASOS NOTIFICADOS POR DÍA",font_size=17,color=muted).next_to(daily_axes,UP,buff=0.12)
        daily_bars=VGroup()
        day_labels=VGroup()
        x_positions=[]
        for i,val in enumerate(values):
            x=i+0.5
            x_positions.append(x)
            bar=Rectangle(width=0.34,height=val*0.22,color=cyan,fill_color=cyan,
                          fill_opacity=0.75,stroke_width=1).move_to(daily_axes.c2p(x,val/2))
            if i%7 in (5,6):
                bar.set_color(amber).set_fill(amber,opacity=0.8)
            daily_bars.add(bar)
            lab=Text(days[i%7],font_size=11,color=muted).next_to(daily_axes.c2p(x,0),DOWN,buff=0.05)
            day_labels.add(lab)
        self.play(Create(daily_axes),FadeIn(daily_label),run_time=0.7)
        self.play(LaggedStart(*[GrowFromEdge(bar,DOWN) for bar in daily_bars],lag_ratio=0.05),
                  FadeIn(day_labels),run_time=1.8)

        # An irregular stream of notification tokens calls attention to the calendar.
        tokens=VGroup(*[
            Dot(daily_axes.c2p(x,values[i]*0.22+0.25),radius=0.055,
                color=amber if i%7 in (5,6,0) else cyan)
            for i,x in enumerate(x_positions)
        ])
        self.play(LaggedStart(*[FadeIn(d,scale=0.3) for d in tokens],lag_ratio=0.07),run_time=1.4)
        weekend_note=Text("fin de semana: menos reportes",font_size=14,color=amber).next_to(daily_axes,DOWN,buff=0.28)
        monday_note=Text("lunes: llegan avisos atrasados",font_size=14,color=white).move_to(weekend_note)
        self.play(FadeIn(weekend_note),Indicate(VGroup(*daily_bars[5:7]),color=amber),run_time=0.8)
        self.play(Transform(weekend_note,monday_note),Indicate(daily_bars[7],color=red),run_time=0.9)
        self.wait(2.5)

        # Right: the accumulated count smooths the same synthetic daily inputs.
        cumulative_axes=Axes(x_range=[0,14,2],y_range=[0,70,10],x_length=6.0,y_length=3.25,
                             axis_config={"color":"#54718B","include_ticks":False},tips=False)
        cumulative_axes.to_edge(RIGHT,buff=0.55).shift(DOWN*0.55)
        cumulative_label=Text("CASOS ACUMULADOS",font_size=17,color=muted).next_to(cumulative_axes,UP,buff=0.12)
        points=[cumulative_axes.c2p(i+1,accum[i]) for i in range(len(accum))]
        cum_curve=VMobject(color=cyan,stroke_width=4).set_points_as_corners(points)
        self.play(Create(cumulative_axes),FadeIn(cumulative_label),Create(cum_curve),run_time=2.5)
        tracker=Dot(points[0],radius=0.09,color=white)
        self.add(tracker)
        self.play(MoveAlongPath(tracker,cum_curve.copy(),run_time=4.8,rate_func=linear))
        self.play(Indicate(cum_curve,color=cyan),run_time=0.9)
        self.wait(1.2)

        # The seven-day window rolls across daily bars and averages a full week.
        window=RoundedRectangle(width=3.05,height=3.05,corner_radius=0.1,
                                color=amber,stroke_width=3).move_to(daily_axes.c2p(3.5,6.2))
        week_label=Text("VENTANA MÓVIL · 7 DÍAS",font_size=17,color=amber,weight=BOLD)
        week_label.to_edge(DOWN,buff=0.52)
        avg=MathTex(r"\overline{c}_{7}=\frac{c_1+c_2+\cdots+c_7}{7}",color=white,font_size=29)
        avg.to_corner(UR,buff=0.55).shift(DOWN*0.95)
        self.play(Create(window),FadeIn(week_label),Write(avg),run_time=0.9)
        self.play(window.animate.move_to(daily_axes.c2p(10.5,6.2)),
                  tracker.animate.move_to(points[7]),run_time=6.6,rate_func=linear)
        smoothed=VGroup(*[
            Dot(daily_axes.c2p(i+3.5,np.mean(values[i:i+7])*0.22),radius=0.07,color=amber)
            for i in range(8)
        ])
        avg_path=VMobject(color=amber,stroke_width=3).set_points_as_corners([d.get_center() for d in smoothed])
        self.play(LaggedStart(*[FadeIn(d,scale=0.4) for d in smoothed],lag_ratio=0.08),
                  Create(avg_path),run_time=3.0)
        self.wait(2.8)

        # On the cumulative curve, the same weekly average is a seven-day secant.
        xa,xb=2.0,9.0
        ya, yb=accum[1],accum[8]
        secant=Line(cumulative_axes.c2p(xa,ya),cumulative_axes.c2p(xb,yb),color=amber,stroke_width=4)
        da=Dot(cumulative_axes.c2p(xa,ya),radius=0.09,color=amber)
        db=Dot(cumulative_axes.c2p(xb,yb),radius=0.09,color=amber)
        secant_formula=MathTex(r"\frac{N(t+7)-N(t)}{7}",color=amber,font_size=29).to_corner(UR,buff=0.55).shift(DOWN*1.7)
        week_bracket=DoubleArrow(cumulative_axes.c2p(xa,3),cumulative_axes.c2p(xb,3),color=amber,buff=0)
        seven=MathTex(r"7\ \text{días}",color=amber,font_size=21).next_to(week_bracket,DOWN,buff=0.05)
        self.play(FadeIn(da),FadeIn(db),Create(secant),Write(secant_formula),Create(week_bracket),FadeIn(seven),run_time=1.0)
        self.play(Indicate(secant,color=amber),run_time=1.8)
        self.wait(1.0)

        # Keep the synthetic-data caveat visible through the final thought.
        clarification=Text("La forma enseña el método; no describe una epidemia real.",
                           font_size=17,color=white).to_edge(DOWN,buff=0.22)
        self.play(ReplacementTransform(week_label,clarification),Indicate(synthetic,color=amber),run_time=0.9)
        self.wait(4.6)
        self.play(FadeOut(Group(*self.mobjects)),run_time=0.35)
