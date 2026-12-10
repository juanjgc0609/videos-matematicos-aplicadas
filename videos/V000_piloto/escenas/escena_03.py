"""Explica visualmente cómo una secante aproxima la rapidez de cambio."""

from pathlib import Path

import numpy as np
from manim import *


class SecanteAlaDecision(Scene):
    def construct(self):
        self.camera.background_color = "#08111F"
        root = Path(__file__).resolve().parents[3]
        self.add_sound(str(root / "media" / "audio" / "V000_Andres" / "escena_03.wav"))

        cyan, amber, red = "#54D6E8", "#FFC857", "#FF5A68"
        muted, panel = "#8EA3B7", "#102537"
        title = Text("UNA SEÑAL SE MIDE EN INSTANTES", font_size=23, color=muted)
        title.to_edge(UP, buff=0.34)
        self.play(FadeIn(title, shift=0.12 * DOWN), run_time=0.55)

        axes = Axes(
            x_range=[0, 10, 2], y_range=[-1.5, 1.5, 1],
            x_length=8.5, y_length=3.7,
            axis_config={"color": "#54718B", "stroke_width": 2, "include_ticks": False},
            tips=False,
        ).shift(LEFT * 0.45 + DOWN * 0.45)
        x_label = Text("tiempo", font_size=17, color=muted).next_to(axes.x_axis, RIGHT, buff=0.12)
        f_label = Text("frecuencia", font_size=16, color=muted).next_to(axes.y_axis, UP, buff=0.12)
        f = lambda x: 0.42 * np.sin(0.8 * x) - 0.035 * x
        curve = axes.plot(f, x_range=[0, 10], color=cyan, stroke_width=4)
        self.play(Create(axes), FadeIn(x_label), FadeIn(f_label), run_time=0.8)
        self.play(Create(curve), run_time=1.5, rate_func=linear)

        # El sensor recorre la señal; sus destellos dejan claro que solo lee algunos puntos.
        sample_xs = [1.0, 2.2, 3.4, 4.6, 5.8, 7.0, 8.2, 9.4]
        sample_dots = VGroup(*[
            Dot(axes.c2p(x, f(x)), radius=0.065, color=amber)
            for x in sample_xs
        ])
        scanner = Dot(axes.c2p(0, f(0)), radius=0.095, color=WHITE)
        self.add(scanner)
        self.play(MoveAlongPath(scanner, curve.copy(), rate_func=linear), run_time=2.25)
        self.play(LaggedStart(*[FadeIn(dot, scale=0.4) for dot in sample_dots], lag_ratio=0.08), run_time=0.8)

        x0 = 3.4
        h = ValueTracker(3.0)
        p0 = axes.c2p(x0, f(x0))
        def p1():
            x = x0 + h.get_value()
            return axes.c2p(x, f(x))

        dot0 = Dot(p0, radius=0.09, color=amber)
        dot1 = always_redraw(lambda: Dot(p1(), radius=0.09, color=amber))
        def secant_line(interval, color=amber, width=4.5, opacity=1):
            slope = (f(x0 + interval) - f(x0)) / interval
            left_x, right_x = x0 - 2.8, x0 + 2.8
            left_y = f(x0) + slope * (left_x - x0)
            right_y = f(x0) + slope * (right_x - x0)
            return Line(axes.c2p(left_x, left_y), axes.c2p(right_x, right_y),
                        color=color, stroke_width=width, stroke_opacity=opacity)

        secant = always_redraw(lambda: secant_line(h.get_value()))
        self.play(FadeIn(dot0, scale=0.5), FadeIn(dot1, scale=0.5), Create(secant), run_time=0.65)

        delta_t = always_redraw(lambda: DoubleArrow(
            axes.c2p(x0, -1.12), axes.c2p(x0 + h.get_value(), -1.12),
            color=amber, buff=0, stroke_width=2, tip_length=0.12,
        ))
        delta_label = always_redraw(lambda: MathTex(r"\Delta t", color=amber, font_size=26)
                                    .next_to(delta_t, DOWN, buff=0.04))
        delta_f = always_redraw(lambda: DoubleArrow(
            axes.c2p(x0 + h.get_value(), f(x0)), p1(), color=WHITE, buff=0,
            stroke_width=2, tip_length=0.11,
        ))
        delta_f_label = always_redraw(lambda: MathTex(r"\Delta f", color=WHITE, font_size=22)
                                      .next_to(delta_f, RIGHT, buff=0.05))
        guide0 = DashedLine(axes.c2p(x0, -1.30), p0, color=amber, dash_length=0.07, stroke_width=1.5)
        guide1 = always_redraw(lambda: DashedLine(
            axes.c2p(x0 + h.get_value(), -1.30), p1(), color=amber,
            dash_length=0.07, stroke_width=1.5,
        ))
        formula = MathTex(r"\text{pendiente} = \frac{\Delta f}{\Delta t}", color=WHITE, font_size=34)
        formula.move_to(UP * 2.15 + LEFT * 0.4)
        self.play(Create(delta_t), FadeIn(delta_label), Create(delta_f), FadeIn(delta_f_label),
                  Create(guide0), Create(guide1), Write(formula), run_time=0.8)
        self.wait(2.0)
        self.play(LaggedStart(*[Indicate(dot, color=WHITE) for dot in sample_dots],
                              lag_ratio=0.08), run_time=3.5)

        # Al disminuir el intervalo, la recta secante converge a la tangente local.
        convergence_steps = [2.5, 2.0, 1.5, 1.0, 0.68, 0.38]
        for next_h in convergence_steps:
            previous = secant_line(h.get_value(), width=2.5, opacity=0.27)
            self.add(previous)
            self.play(h.animate.set_value(next_h), run_time=5.5 / len(convergence_steps),
                      rate_func=smooth)
        self.bring_to_front(secant, dot0, dot1, delta_f, delta_f_label)
        derivative = MathTex(r"\lim_{\Delta t\to 0}\frac{\Delta f}{\Delta t}",
                             color=cyan, font_size=34).move_to(formula)
        self.play(TransformMatchingTex(formula, derivative), run_time=0.9)
        slope = 0.42 * 0.8 * np.cos(0.8 * x0) - 0.035
        tangent = axes.plot(lambda x: f(x0) + slope * (x - x0),
                            x_range=[x0 - 2.8, x0 + 2.8], color=WHITE, stroke_width=4.5)
        self.play(Create(tangent), run_time=0.85)
        self.wait(1.6)
        self.play(Indicate(tangent, color=cyan, scale_factor=1.04), run_time=3.0)

        # El límite ideal se convierte en un relé que recibe muestras reales.
        relay = VGroup(
            RoundedRectangle(width=3.35, height=2.45, corner_radius=0.14,
                             color="#54718B", fill_color=panel, fill_opacity=1),
            Text("RELÉ DE MEDICIÓN", font_size=17, color=muted, weight=BOLD),
        )
        relay[1].move_to(relay[0].get_top() + DOWN * 0.32)
        relay.to_corner(UR, buff=0.45).shift(DOWN * 1.0)
        readout1 = Text("49.7 Hz", font_size=25, color=amber, weight=BOLD)
        readout2 = Text("49.2 Hz", font_size=25, color=cyan, weight=BOLD)
        readout1.move_to(relay[0].get_center() + UP * 0.25)
        readout2.move_to(relay[0].get_center() + DOWN * 0.23)
        division = MathTex(r"\frac{-0.5\,\mathrm{Hz}}{0.1\,\mathrm{s}}",
                           color=WHITE, font_size=29).move_to(relay[0].get_bottom() + UP * 0.35)
        formula_discrete = MathTex(r"\frac{f_k-f_{k-1}}{\Delta t}", color=cyan, font_size=33)
        formula_discrete.to_corner(UL, buff=0.55).shift(DOWN * 0.85)
        self.play(FadeOut(formula), FadeOut(derivative), FadeOut(delta_t), FadeOut(delta_label),
                  FadeOut(delta_f), FadeOut(delta_f_label), FadeOut(guide0), FadeOut(guide1),
                  FadeIn(relay, shift=0.15 * LEFT), run_time=0.9)
        self.play(FadeIn(readout1, shift=0.1 * UP), FadeIn(readout2, shift=0.1 * DOWN),
                  Write(division), Write(formula_discrete), run_time=1.0)
        self.wait(1.8)
        self.play(Indicate(division, color=amber, scale_factor=1.1), run_time=3.0)

        period = VGroup(
            Text("PERIODO DE MUESTREO", font_size=19, color=amber, weight=BOLD),
            Text("¿rápido para reaccionar?", font_size=18, color=WHITE),
            Text("¿estable frente al ruido?", font_size=18, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14).to_edge(DOWN, buff=0.42)
        self.play(FadeIn(period, shift=0.15 * UP), run_time=0.7)

        # Dos ventanas dejan ver el intercambio entre velocidad de respuesta y estabilidad.
        fast = VGroup(*[
            Dot(axes.c2p(x, f(x) + 0.10 * np.sin(9 * x)), radius=0.045, color=red)
            for x in np.linspace(1, 9, 18)
        ])
        slow = VGroup(*[
            Dot(axes.c2p(x, f(x)), radius=0.06, color=cyan)
            for x in np.linspace(1, 9, 5)
        ])
        fast_label = Text("muchas lecturas", font_size=15, color=red).next_to(axes, DOWN, buff=0.08).shift(LEFT * 2.0)
        slow_label = Text("lecturas espaciadas", font_size=15, color=cyan).next_to(axes, DOWN, buff=0.08).shift(RIGHT * 2.0)
        self.play(FadeIn(fast), FadeIn(fast_label), run_time=0.7)
        self.play(Indicate(fast, color=red, scale_factor=1.08), run_time=0.75)
        self.play(FadeOut(fast), FadeOut(fast_label), FadeIn(slow), FadeIn(slow_label), run_time=0.7)
        self.play(Indicate(slow, color=cyan, scale_factor=1.08), run_time=0.75)
        self.wait(7.9)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.35)
