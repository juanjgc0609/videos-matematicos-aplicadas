"""Caso de Gran Bretaña: RoCoF, LFDD y vector shift como protecciones distintas."""

from pathlib import Path

import numpy as np
from manim import *


class CasoRedBritanica(Scene):
    def construct(self):
        self.camera.background_color = "#08111F"
        root = Path(__file__).resolve().parents[3]
        self.add_sound(str(root / "media" / "audio" / "V000_Alex" / "escena_05.wav"))
        cyan, amber, red = "#54D6E8", "#FFC857", "#FF5A68"
        muted, panel, white = "#8EA3B7", "#102537", "#EAF2F8"

        header = Text("GRAN BRETAÑA · 9 AGOSTO 2019", font_size=23, color=muted)
        header.to_edge(UP, buff=0.32)
        self.play(FadeIn(header, shift=0.12 * DOWN), run_time=0.55)

        # 1) Esquema de red. Las posiciones son diagramáticas, no geográficas.
        pts = {
            "a": LEFT * 5.2 + UP * 0.6, "b": LEFT * 3.5 + UP * 1.7,
            "c": LEFT * 1.5 + UP * 0.9, "d": RIGHT * 0.4 + UP * 1.55,
            "e": RIGHT * 2.5 + UP * 0.55, "f": RIGHT * 4.5 + UP * 1.35,
            "g": LEFT * 0.5 + DOWN * 0.85, "h": RIGHT * 1.6 + DOWN * 1.0,
        }
        links = [("a","b"),("b","c"),("c","d"),("d","e"),("e","f"),
                 ("c","g"),("g","h"),("h","e"),("c","h")]
        grid = VGroup(*[Line(pts[u], pts[v], color="#31536B", stroke_width=4)
                        for u,v in links])
        nodes = VGroup(*[Dot(p, radius=0.09, color=cyan) for p in pts.values()])
        hornsea = VGroup(
            Circle(radius=0.34, color=amber, stroke_width=3).move_to(pts["a"] + UP * 0.4),
            Text("HORNSEA", font_size=14, color=amber).move_to(pts["a"] + UP * 0.9),
            Text("eólica", font_size=13, color=muted).move_to(pts["a"] + UP * 0.15),
        )
        barford = VGroup(
            RoundedRectangle(width=0.8, height=0.7, corner_radius=0.08,
                             color=amber, fill_color=panel, fill_opacity=1).move_to(pts["f"] + UP * 0.4),
            Text("LITTLE BARFORD", font_size=13, color=amber).move_to(pts["f"] + UP * 1.05),
            Text("gas", font_size=13, color=muted).move_to(pts["f"] + UP * 0.4),
        )
        lightning = VMobject(color=amber, stroke_width=7).set_points_as_corners([
            pts["b"] + UP * 1.0, pts["b"] + RIGHT * 0.2 + UP * 0.3,
            pts["b"] + RIGHT * 0.02 + UP * 0.3, pts["b"] + RIGHT * 0.35 + DOWN * 0.45,
            pts["b"] + RIGHT * 0.1 + DOWN * 0.1,
        ])
        self.play(Create(grid), FadeIn(nodes), run_time=1.5)
        self.play(FadeIn(hornsea), FadeIn(barford), run_time=0.8)
        self.wait(1.0)
        self.play(ShowPassingFlash(lightning, time_width=0.7), Indicate(grid[1], color=amber), run_time=0.85)
        self.play(Indicate(grid[1], color=red), run_time=0.65)
        pulse_path = VMobject(color=amber, stroke_width=3).set_points_as_corners(
            [pts["a"], pts["b"], pts["c"], pts["g"], pts["h"], pts["e"]]
        )
        pulse = Dot(pts["a"], radius=0.09, color=amber)
        cleared = Text("la línea se despeja", font_size=17, color=amber).to_edge(DOWN, buff=0.38)
        self.add(pulse)
        self.play(MoveAlongPath(pulse, pulse_path), FadeIn(cleared), run_time=3.6, rate_func=linear)
        self.play(FadeOut(cleared), FadeOut(pulse), run_time=0.35)

        # El esquema abre espacio a un medidor: la secuencia es narrativa, no a escala.
        axes = Axes(x_range=[0, 10, 2], y_range=[48.5, 50.5, 0.5],
                    x_length=5.5, y_length=3.2,
                    axis_config={"color": "#54718B", "include_ticks": False, "stroke_width": 2},
                    tips=False).to_edge(RIGHT, buff=0.5).shift(DOWN * 0.25)
        graph_label = Text("FRECUENCIA", font_size=15, color=muted).next_to(axes, UP, buff=0.08)
        freq = lambda x: 50 - 0.08 * x - 0.004 * x**2
        trace = axes.plot(freq, x_range=[0, 10], color=cyan, stroke_width=4)
        readout = VGroup(
            RoundedRectangle(width=1.8, height=0.72, corner_radius=0.12,
                             color="#54718B", fill_color=panel, fill_opacity=1),
            Text("50.0 Hz", font_size=24, color=cyan, weight=BOLD),
        )
        readout[1].move_to(readout[0].get_center())
        readout.to_corner(UR, buff=0.55).shift(DOWN * 0.75)
        self.play(Create(axes), FadeIn(graph_label), Create(trace), FadeIn(readout), run_time=3.2)
        self.play(FadeOut(hornsea), FadeOut(barford), FadeOut(grid), FadeOut(nodes), run_time=0.65)

        distributed = VGroup(
            Text("GENERACIÓN DISTRIBUIDA", font_size=16, color=muted),
            Text("≈ 350 MW", font_size=28, color=amber, weight=BOLD),
            Text("estimación de generación desconectada por RoCoF",
                 font_size=15, color=white),
        ).arrange(DOWN, buff=0.09, aligned_edge=LEFT).to_edge(LEFT, buff=0.65).shift(UP * 0.1)
        self.play(Transform(readout[1], Text("49.3 Hz", font_size=24, color=amber, weight=BOLD).move_to(readout[0])),
                  FadeIn(distributed, shift=0.12 * UP), run_time=0.75)
        self.wait(4.5)
        self.play(Transform(readout[1], Text("48.8 Hz", font_size=24, color=red, weight=BOLD).move_to(readout[0])),
                  run_time=0.55)
        threshold = DashedLine(axes.c2p(0, 48.8), axes.c2p(10, 48.8), color=red, dash_length=0.09)
        threshold_label = Text("umbral LFDD · 48.8 Hz", font_size=14, color=red).next_to(threshold, DOWN, buff=0.03)
        self.play(Create(threshold), FadeIn(threshold_label), run_time=0.6)
        load = VGroup(
            Text("DEMANDA DESCONECTADA", font_size=16, color=muted),
            Text("931 MW", font_size=31, color=red, weight=BOLD),
            Text("deslastre automático · LFDD", font_size=15, color=white),
        ).arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to(distributed)
        self.play(Transform(distributed, load), run_time=0.75)
        self.wait(5.2)
        note = Text("dos magnitudes distintas", font_size=15, color=amber).next_to(distributed, DOWN, buff=0.24)
        self.play(FadeIn(note), run_time=0.4)
        self.play(Indicate(distributed, color=amber), run_time=1.0)
        self.wait(11.8)

        # 2) Una secante calcula la variación entre muestras del relé.
        self.play(FadeOut(distributed), FadeOut(note), FadeOut(trace), FadeOut(threshold),
                  FadeOut(threshold_label), FadeOut(axes), FadeOut(graph_label), run_time=0.75)
        sample_axes = Axes(x_range=[0, 8, 1], y_range=[-1.4, 1.4, 1],
                           x_length=7.0, y_length=3.3,
                           axis_config={"color": "#54718B", "include_ticks": False},
                           tips=False).shift(LEFT * 0.25 + DOWN * 0.65)
        g = lambda x: 0.35 * np.sin(0.8*x) - 0.07*x
        sample_curve = sample_axes.plot(g, x_range=[0,8], color=cyan, stroke_width=4)
        self.play(Create(sample_axes), Create(sample_curve), run_time=1.0)
        h = ValueTracker(2.4)
        x0 = 2.5
        point_a = sample_axes.c2p(x0, g(x0))
        def point_b():
            x = x0 + h.get_value()
            return sample_axes.c2p(x, g(x))
        dot_a = Dot(point_a, radius=0.09, color=amber)
        dot_b = always_redraw(lambda: Dot(point_b(), radius=0.09, color=amber))
        secant = always_redraw(lambda: Line(point_a, point_b(), color=amber, stroke_width=3))
        self.play(FadeIn(dot_a), FadeIn(dot_b), Create(secant), run_time=0.7)
        fraction = MathTex(r"\frac{f_k-f_{k-1}}{\Delta t}", color=white, font_size=38).to_corner(UR, buff=0.75)
        delta = always_redraw(lambda: DoubleArrow(sample_axes.c2p(x0,-1.13),
                    sample_axes.c2p(x0+h.get_value(),-1.13), color=amber, buff=0, stroke_width=2))
        delta_text = always_redraw(lambda: MathTex(r"\Delta t", color=amber, font_size=25).next_to(delta, DOWN, buff=0.03))
        self.play(Write(fraction), Create(delta), FadeIn(delta_text), run_time=0.85)
        self.wait(3.5)
        self.play(h.animate.set_value(0.55), run_time=2.4, rate_func=smooth)
        self.play(Indicate(secant, color=amber), run_time=0.7)
        self.wait(2.0)

        # 3) Compara dos ventanas: la corta reacciona deprisa y amplifica ruido.
        self.play(FadeOut(fraction), FadeOut(secant), FadeOut(delta), FadeOut(delta_text),
                  FadeOut(dot_a), FadeOut(dot_b), run_time=0.55)
        noisy = sample_axes.plot(lambda x: g(x) + 0.12*np.sin(9*x), x_range=[0,8], color=red, stroke_width=2)
        window_label = Text("VENTANA DE MEDICIÓN", font_size=18, color=white, weight=BOLD).to_edge(UP, buff=0.8)
        short_window = RoundedRectangle(width=1.25, height=1.9, corner_radius=0.08,
                                        color=amber, stroke_width=3).move_to(sample_axes.c2p(3.5, 0))
        short_tag = Text("corta · rápida, sensible al ruido", font_size=15, color=amber).next_to(window_label, DOWN, buff=0.15)
        self.play(Create(noisy), FadeIn(window_label), Create(short_window), FadeIn(short_tag), run_time=0.9)
        self.play(Indicate(short_window, color=amber), run_time=0.8)
        self.wait(1.7)
        long_window = RoundedRectangle(width=4.5, height=2.15, corner_radius=0.08,
                                       color=cyan, stroke_width=3).move_to(sample_axes.c2p(3.5, 0))
        long_tag = Text("larga · suave, responde más tarde", font_size=15, color=cyan).move_to(short_tag)
        self.play(ReplacementTransform(short_window, long_window), ReplacementTransform(short_tag, long_tag), run_time=0.8)
        self.play(Indicate(long_window, color=cyan), run_time=0.8)
        self.wait(3.0)

        # 4) Protección vector shift: salto angular, no derivada de frecuencia.
        self.play(FadeOut(noisy), FadeOut(long_window), FadeOut(window_label), FadeOut(long_tag),
                  FadeOut(sample_axes), FadeOut(sample_curve), run_time=0.7)
        split = Line(ORIGIN + UP * 1.85, ORIGIN + DOWN * 2.0, color="#31536B", stroke_width=2)
        left_title = Text("RoCoF", font_size=25, color=cyan, weight=BOLD).move_to(LEFT * 3.2 + UP * 1.35)
        right_title = Text("VECTOR SHIFT", font_size=25, color=amber, weight=BOLD).move_to(RIGHT * 3.0 + UP * 1.35)
        left_sub = Text("cambio de frecuencia / tiempo", font_size=15, color=muted).next_to(left_title, DOWN, buff=0.1)
        right_sub = Text("salto del ángulo de fase", font_size=15, color=muted).next_to(right_title, DOWN, buff=0.1)
        left_axes = Axes(x_range=[0,5,1], y_range=[0,5,1], x_length=4.2, y_length=2.35,
                         axis_config={"color":"#54718B","include_ticks":False}, tips=False).move_to(LEFT*3.0+DOWN*0.35)
        lf = lambda x: 3.8 - 0.42*x - 0.04*x*x
        left_line = left_axes.plot(lf,x_range=[0,5],color=cyan,stroke_width=4)
        left_rocof = MathTex(r"\frac{\Delta f}{\Delta t}",color=cyan,font_size=30).move_to(LEFT*3.1+DOWN*1.65)
        origin = RIGHT*3.0 + DOWN*0.2
        center_dot = Dot(origin, radius=0.08, color=WHITE)
        base_ray = Arrow(origin, origin+RIGHT*1.55, color=muted, buff=0, stroke_width=3)
        angle = ValueTracker(0)
        phase_ray = always_redraw(lambda: Arrow(
            origin, origin+1.55*np.array([np.cos(angle.get_value()),np.sin(angle.get_value()),0]),
            color=amber,buff=0,stroke_width=4,max_tip_length_to_length_ratio=0.12))
        arc6 = Arc(radius=0.65,start_angle=0,angle=6*DEGREES,color=amber,stroke_width=5).move_arc_center_to(origin)
        arc20 = Arc(radius=0.95,start_angle=0,angle=20*DEGREES,color=red,stroke_width=4).move_arc_center_to(origin)
        self.play(Create(split), FadeIn(left_title), FadeIn(right_title), FadeIn(left_sub), FadeIn(right_sub),
                  Create(left_axes), Create(left_line), Write(left_rocof), FadeIn(center_dot),
                  GrowArrow(base_ray), run_time=1.0)
        self.add(phase_ray)
        self.play(angle.animate.set_value(6*DEGREES), Create(arc6), run_time=2.0)
        six = Text("6°", font_size=25, color=amber, weight=BOLD).move_to(origin+RIGHT*0.9+UP*0.27)
        old = Text("umbral histórico en equipos vectoriales", font_size=14, color=muted).move_to(RIGHT*3.0+DOWN*1.35)
        self.play(FadeIn(six), FadeIn(old), run_time=0.7)
        self.wait(3.6)
        self.play(angle.animate.set_value(20*DEGREES), Create(arc20), run_time=2.0)
        twenty = Text("20°", font_size=25, color=red, weight=BOLD).move_to(origin+RIGHT*1.2+UP*0.55)
        ieee = VGroup(
            Text("IEEE 1547-2018", font_size=16, color=red, weight=BOLD),
            Text("ride-through · otro contexto", font_size=14, color=muted),
        ).arrange(DOWN, buff=0.08).move_to(RIGHT*3.0+DOWN*1.35)
        self.play(FadeIn(twenty), Transform(old, ieee), run_time=0.75)
        self.play(Indicate(left_rocof, color=cyan), run_time=1.0)
        self.play(Indicate(arc20, color=red), run_time=0.8)
        self.wait(7.5)
        distinction = Text("ÁNGULO ≠ PENDIENTE DE FRECUENCIA", font_size=20, color=white, weight=BOLD).to_edge(DOWN,buff=0.28)
        self.play(FadeIn(distinction, shift=0.12*UP), run_time=0.6)
        self.wait(10.0)

        # 5) Una ventana útil se elige según instrumento y sistema.
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.75)
        choice_title = Text("NO SIEMPRE GANA LA VENTANA MÁS CORTA", font_size=23, color=white, weight=BOLD)
        choice_title.to_edge(UP,buff=0.45)
        timeline = Line(LEFT*4.5,RIGHT*4.5,color="#54718B",stroke_width=4).shift(DOWN*0.45)
        knob = Dot(LEFT*4.5+DOWN*0.45,radius=0.18,color=amber)
        short = Text("muy corta",font_size=18,color=red).next_to(timeline,DOWN,buff=0.2).to_edge(LEFT,buff=1.5)
        long = Text("muy larga",font_size=18,color=cyan).next_to(timeline,DOWN,buff=0.2).to_edge(RIGHT,buff=1.5)
        risk = Text("ruido",font_size=17,color=red).next_to(short,DOWN,buff=0.3)
        delay = Text("demora",font_size=17,color=cyan).next_to(long,DOWN,buff=0.3)
        selected = Text("ventana apropiada",font_size=18,color=amber,weight=BOLD).move_to(DOWN*1.45)
        self.play(FadeIn(choice_title),Create(timeline),FadeIn(knob),FadeIn(short),FadeIn(long),FadeIn(risk),FadeIn(delay),run_time=0.8)
        self.play(knob.animate.move_to(RIGHT*3.7+DOWN*0.45),run_time=1.1)
        self.play(knob.animate.move_to(ORIGIN+DOWN*0.45),FadeIn(selected),run_time=1.3,rate_func=smooth)
        self.play(Indicate(selected,color=amber),run_time=0.8)
        self.wait(5.8)
        self.play(FadeOut(Group(*self.mobjects)),run_time=0.4)
