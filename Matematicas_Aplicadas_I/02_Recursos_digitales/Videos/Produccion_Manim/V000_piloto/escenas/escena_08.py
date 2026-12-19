"""Cierre visual de V000: tres ideas, un laboratorio y un mosaico de aplicaciones."""

import json
from pathlib import Path

import numpy as np
from manim import *


class CierreYLaboratorio(Scene):
    def construct(self):
        self.camera.background_color = "#08111F"
        root = Path(__file__).resolve().parents[3]
        audio_root = root / "media" / "audio" / "V000_Andres"
        self.add_sound(str(audio_root / "escena_08.wav"))
        timing = json.loads((audio_root / "timing.json").read_text(encoding="utf-8"))
        scene_timing = next(s for s in timing["escenas"] if int(s["escena"]) == 8)
        parts = scene_timing["partes"]
        cyan, amber, red = "#54D6E8", "#FFC857", "#FF5A68"
        white, muted, panel = "#EAF2F8", "#8EA3B7", "#102537"

        def span(i):
            return float(parts[i]["duracion_s"]) + 0.30

        def title(text):
            return Text(text, font_size=22, color=white, weight=BOLD).move_to(UP * 3.36)

        def enter(i, new_title, previous=None, *create):
            total = span(i)
            intro = min(0.75, total * 0.27)
            animations = []
            if previous is not None:
                animations.append(FadeOut(previous))
            animations.extend([FadeIn(new_title, shift=0.1 * DOWN), *create])
            self.play(*animations, run_time=intro)
            return max(0.1, total - intro)

        # La frase de entrada marca tres pulsos, sin tarjeta de texto tipo diapositiva.
        opening_title = title("TRES IDEAS PARA LLEVARSE")
        pulse_line = Line(LEFT * 3.5, RIGHT * 3.5, color="#31536B", stroke_width=3)
        pulse_line.shift(DOWN * 0.35)
        pulses = VGroup(*[
            VGroup(Circle(radius=0.48, color="#54718B", stroke_width=2),
                   Dot(ORIGIN, radius=0.13, color=amber)).move_to(RIGHT * x + DOWN * 0.35)
            for x in [-2.5, 0, 2.5]
        ])
        opening_group = VGroup(opening_title, pulse_line, pulses)
        remaining = enter(0, opening_title, None, Create(pulse_line), LaggedStart(
            *[FadeIn(p, scale=0.5) for p in pulses], lag_ratio=0.16))
        self.play(LaggedStart(*[Indicate(p[1], color=cyan, scale_factor=1.8) for p in pulses],
                              lag_ratio=0.2), run_time=remaining)

        # Idea 1: la secante larga se desplaza y deja todas sus posiciones convergiendo.
        h1_title = title("1 · UNA DERIVADA SE ESTIMA CON SECANTES")
        axes1 = Axes(x_range=[0, 10, 2], y_range=[-1.5, 1.5, 1], x_length=8.7, y_length=2.75,
                     axis_config={"color": "#54718B", "include_ticks": False}, tips=False).shift(DOWN * 0.65)
        f = lambda x: 0.40 * np.sin(0.7 * x) + 0.035 * x
        curve1 = axes1.plot(f, x_range=[0, 10], color=cyan, stroke_width=4)
        x0, h = 4.2, ValueTracker(2.8)
        p0 = axes1.c2p(x0, f(x0))
        def point1():
            return axes1.c2p(x0 + h.get_value(), f(x0 + h.get_value()))
        def secant_line(interval, color=amber, width=4.5, opacity=1):
            slope = (f(x0 + interval) - f(x0)) / interval
            return Line(
                axes1.c2p(0.8, f(x0) + slope * (0.8 - x0)),
                axes1.c2p(9.2, f(x0) + slope * (9.2 - x0)),
                color=color, stroke_width=width, stroke_opacity=opacity,
            )
        dot0 = Dot(p0, radius=0.10, color=amber)
        dot1 = always_redraw(lambda: Dot(point1(), radius=0.10, color=amber))
        live_secant = always_redraw(lambda: secant_line(h.get_value()))
        tangent_slope = 0.40 * 0.7 * np.cos(0.7 * x0) + 0.035
        tangent = axes1.plot(lambda x: f(x0) + tangent_slope * (x - x0),
                             x_range=[0.8, 9.2], color=white, stroke_width=4)
        formula = MathTex(r"\frac{f(t+h)-f(t)}{h}", color=amber, font_size=30)
        formula.move_to(UP * 2.25)
        convergence_group = VGroup(h1_title, axes1, curve1, dot0, dot1, live_secant, tangent, formula)
        remaining = enter(1, h1_title, opening_group, Create(axes1), Create(curve1),
                          FadeIn(dot0), FadeIn(dot1), Create(live_secant), Write(formula))
        trails = VGroup()
        trail_time = max(0.1, remaining - 0.7)
        for next_h in [2.35, 1.85, 1.35, 0.92, 0.58, 0.34]:
            frozen = secant_line(h.get_value(), width=2.4, opacity=0.28)
            trails.add(frozen)
            convergence_group.add(frozen)
            self.add(frozen)
            self.play(h.animate.set_value(next_h), run_time=trail_time / 6, rate_func=smooth)
        self.bring_to_front(live_secant, dot0, dot1)
        self.play(Create(tangent), Indicate(formula, color=white), run_time=0.7)

        # Idea 2: la ventana de medida se desliza sobre la señal y hace visible el compromiso.
        h2_title = title("2 · EL INTERVALO CAMBIA LO QUE VEMOS")
        axes2 = Axes(x_range=[0, 10, 2], y_range=[-1.5, 1.5, 1], x_length=7.2, y_length=2.4,
                     axis_config={"color": "#54718B", "include_ticks": False}, tips=False).shift(LEFT * 0.55 + DOWN * 0.65)
        clean = lambda x: 0.42 * np.sin(0.75 * x)
        noisy = axes2.plot(lambda x: clean(x) + 0.11 * np.sin(8.8 * x),
                           x_range=[0, 10], color=red, stroke_width=2.5)
        smooth_curve = axes2.plot(clean, x_range=[0, 10], color=cyan, stroke_width=4)
        window_value = ValueTracker(2.0)
        window = always_redraw(lambda: RoundedRectangle(
            width=2.0 + 0.8 * window_value.get_value(), height=2.25, corner_radius=0.1,
            color=amber if window_value.get_value() < 2.2 else cyan, stroke_width=4,
        ).move_to(axes2.c2p(4.7, 0)))
        rail = Line(LEFT * 3.5 + UP * 2.35, RIGHT * 3.5 + UP * 2.35,
                    color="#54718B", stroke_width=4)
        knob = always_redraw(lambda: Dot(
            rail.get_start() + (rail.get_end() - rail.get_start()) *
            ((window_value.get_value() - 0.5) / 3.0), radius=0.14, color=amber,
        ))
        short_reading = VGroup(Circle(radius=0.23, color=red, stroke_width=3),
                               Dot(ORIGIN, radius=0.09, color=red)).move_to(LEFT * 3.9 + DOWN * 2.35)
        long_reading = VGroup(Circle(radius=0.23, color=cyan, stroke_width=3),
                              Dot(ORIGIN, radius=0.09, color=cyan)).move_to(RIGHT * 3.9 + DOWN * 2.35)
        tags = VGroup(Text("ruido", font_size=15, color=red).next_to(short_reading, RIGHT, buff=0.15),
                      Text("demora", font_size=15, color=cyan).next_to(long_reading, RIGHT, buff=0.15))
        balance = Text("el instrumento importa", font_size=16, color=white).move_to(DOWN * 3.2)
        tradeoff_group = VGroup(h2_title, axes2, noisy, smooth_curve, window, rail, knob,
                                short_reading, long_reading, tags, balance)
        remaining = enter(2, h2_title, convergence_group, Create(axes2), Create(noisy), Create(smooth_curve),
                          Create(rail), FadeIn(knob), FadeIn(short_reading), FadeIn(long_reading), FadeIn(tags))
        self.play(window_value.animate.set_value(0.55), FadeIn(window), Indicate(short_reading, color=red),
                  run_time=remaining * 0.47, rate_func=smooth)
        self.play(window_value.animate.set_value(3.2), Indicate(long_reading, color=cyan),
                  FadeIn(balance), run_time=remaining * 0.53, rate_func=smooth)

        # Idea 3: un panel de laboratorio conserva las secantes mientras h se ajusta.
        lab_title = title("3 · EL LABORATORIO TE DEJA COMPROBARLO")
        panel_box = RoundedRectangle(width=3.65, height=3.8, corner_radius=0.16,
                                     color="#54718B", fill_color=panel, fill_opacity=0.96)
        panel_box.move_to(LEFT * 4.75 + DOWN * 0.35)
        lab_heading = Text("LABORATORIO 1", font_size=17, color=amber, weight=BOLD)
        lab_heading.move_to(panel_box.get_top() + DOWN * 0.42)
        code_lines = VGroup(
            Text("elige h", font_size=16, color=cyan),
            Text("calcula m(h)", font_size=16, color=white),
            Text("comprueba el error", font_size=16, color=white),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.30)
        code_lines.move_to(panel_box.get_center() + UP * 0.32)
        epsilon = MathTex(r"|m_n-L|<\varepsilon", color=amber, font_size=25)
        epsilon.move_to(panel_box.get_center() + DOWN * 1.25)

        axes3 = Axes(x_range=[0, 10, 2], y_range=[-1.5, 1.5, 1], x_length=5.9, y_length=2.45,
                     axis_config={"color": "#54718B", "include_ticks": False}, tips=False)
        axes3.move_to(RIGHT * 2.25 + DOWN * 0.2)
        curve3 = axes3.plot(f, x_range=[0, 10], color=cyan, stroke_width=3.5)
        h_lab = ValueTracker(2.8)
        x_lab = 4.2
        q0 = axes3.c2p(x_lab, f(x_lab))
        def q1():
            return axes3.c2p(x_lab + h_lab.get_value(), f(x_lab + h_lab.get_value()))
        lab_dot0 = Dot(q0, radius=0.08, color=amber)
        lab_dot1 = always_redraw(lambda: Dot(q1(), radius=0.08, color=amber))
        def lab_secant_line(interval, color=amber, width=4, opacity=1):
            slope = (f(x_lab + interval) - f(x_lab)) / interval
            return Line(axes3.c2p(0.7, f(x_lab) + slope * (0.7 - x_lab)),
                        axes3.c2p(9.3, f(x_lab) + slope * (9.3 - x_lab)),
                        color=color, stroke_width=width, stroke_opacity=opacity)
        lab_secant = always_redraw(lambda: lab_secant_line(h_lab.get_value()))
        lab_tangent = axes3.plot(lambda x: f(x_lab) + tangent_slope * (x - x_lab),
                                 x_range=[0.7, 9.3], color=white, stroke_width=3)
        trails3 = VGroup(*[
            lab_secant_line(hh, width=2.1, opacity=0.26)
            for hh in [2.8, 2.25, 1.75, 1.25, 0.88, 0.55, 0.35]
        ])
        slider = Line(RIGHT * 0.0 + DOWN * 2.55, RIGHT * 5.25 + DOWN * 2.55,
                      color="#54718B", stroke_width=4)
        slider_dot = always_redraw(lambda: Dot(
            slider.get_start() + (slider.get_end() - slider.get_start()) *
            ((h_lab.get_value() - 0.35) / 2.45), radius=0.14, color=amber,
        ))
        lab_group = VGroup(lab_title, panel_box, lab_heading, code_lines, epsilon,
                           axes3, curve3, lab_dot0, lab_dot1, lab_secant, lab_tangent, trails3, slider, slider_dot)
        remaining = enter(3, lab_title, tradeoff_group, FadeIn(panel_box), FadeIn(lab_heading),
                          FadeIn(code_lines), Write(epsilon), Create(axes3), Create(curve3),
                          FadeIn(lab_dot0), FadeIn(lab_dot1), FadeIn(trails3), Create(lab_secant),
                          Create(lab_tangent), Create(slider), FadeIn(slider_dot))
        for next_h in [2.25, 1.75, 1.25, 0.88, 0.55, 0.35]:
            self.play(h_lab.animate.set_value(next_h), run_time=remaining / 6, rate_func=smooth)
        self.bring_to_front(lab_secant, lab_dot0, lab_dot1, slider_dot)

        # El simulador deja paso a un mosaico de sistemas, no a otra gráfica de cierre.
        montage_title = title("ANTES DE PROGRAMAR, CAMBIA EL INTERVALO")
        centers = [
            LEFT * 4.7 + UP * 1.45, ORIGIN + UP * 1.45, RIGHT * 4.7 + UP * 1.45,
            LEFT * 4.7 + DOWN * 1.15, DOWN * 1.15, RIGHT * 4.7 + DOWN * 1.15,
        ]
        names = ["RED", "CIRCUITO", "CONTROL", "MECÁNICA", "REACCIÓN", "MODELO"]
        tiles = VGroup()
        for c, name in zip(centers, names):
            shell = RoundedRectangle(width=2.65, height=1.72, corner_radius=0.13,
                                     color="#31536B", fill_color=panel, fill_opacity=0.72).move_to(c)
            label = Text(name, font_size=13, color=muted, weight=BOLD).next_to(shell, DOWN, buff=0.05)
            tiles.add(VGroup(shell, label))
        # Distinct, compact symbols avoid repeating a single graph animation.
        symbols = VGroup(
            VGroup(Line(centers[0] + LEFT * 0.4 + DOWN * 0.15, centers[0] + RIGHT * 0.35 + UP * 0.22,
                       color=cyan, stroke_width=3), Dot(centers[0] + RIGHT * 0.35 + UP * 0.22, color=amber)),
            VGroup(Line(centers[1] + LEFT * 0.5 + UP * 0.2, centers[1] + LEFT * 0.1 + UP * 0.2,
                       color=cyan, stroke_width=4), Line(centers[1] + RIGHT * 0.1 + UP * 0.2,
                       centers[1] + RIGHT * 0.5 + UP * 0.2, color=cyan, stroke_width=4),
                  VGroup(*[Dot(centers[1] + [0, y, 0], radius=0.06, color=amber) for y in [-0.2, 0.0, 0.2]])),
            VGroup(Arrow(centers[2] + LEFT * 0.45, centers[2] + RIGHT * 0.45, color=amber, buff=0,
                         stroke_width=3), Circle(radius=0.15, color=cyan).move_to(centers[2])),
            VGroup(Line(centers[3] + LEFT * 0.55 + DOWN * 0.25, centers[3] + RIGHT * 0.5 + DOWN * 0.25,
                       color=muted, stroke_width=3), Dot(centers[3] + RIGHT * 0.25 + DOWN * 0.25,
                                                        radius=0.16, color=amber)),
            VGroup(Arc(radius=0.48, angle=PI, color=cyan, stroke_width=3).move_arc_center_to(centers[4] + DOWN * 0.2),
                  *[Dot(centers[4] + [x, y, 0], radius=0.07, color=amber if i % 2 == 0 else cyan)
                    for i, (x, y) in enumerate([(-0.3, 0.0), (0, 0.2), (0.3, -0.1)])]),
            VGroup(*[Dot(centers[5] + [x, y, 0], radius=0.07, color=cyan)
                    for x, y in [(-0.5, -0.15), (-0.15, 0.15), (0.15, -0.05), (0.48, 0.28)]],
                  Line(centers[5] + LEFT * 0.6 + DOWN * 0.3, centers[5] + RIGHT * 0.6 + UP * 0.3,
                       color=amber, stroke_width=2.5)),
        )
        question = Text("¿QUÉ TAN CERCA BASTA?", font_size=30, color=white, weight=BOLD)
        question.move_to(DOWN * 3.25)
        montage_group = VGroup(montage_title, tiles, symbols, question)
        remaining = enter(4, montage_title, lab_group, FadeIn(tiles), FadeIn(symbols), FadeIn(question))
        self.play(LaggedStart(*[Indicate(symbol, color=amber, scale_factor=1.12) for symbol in symbols],
                              lag_ratio=0.12), run_time=remaining * 0.66)
        self.play(Indicate(question, color=cyan), run_time=remaining * 0.34)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.35)
