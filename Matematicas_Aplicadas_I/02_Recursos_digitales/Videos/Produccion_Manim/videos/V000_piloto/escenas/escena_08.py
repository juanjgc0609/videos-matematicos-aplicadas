"""Cierre visual de V000: secantes, muestreo y optimización aplicada del caudal."""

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

        # Final aplicado: el Laboratorio 2 optimiza el caudal de una bomba dentro de restricciones.
        lab_title = title("LABORATORIO 2 · OPTIMIZAR UN CAUDAL ADMISIBLE")
        panel_box = RoundedRectangle(width=4.0, height=3.8, corner_radius=0.16,
                                     color="#54718B", fill_color=panel, fill_opacity=0.96)
        panel_box.move_to(LEFT * 4.3 + DOWN * 0.35)
        lab_heading = Text("COSTO MODELADO", font_size=16, color=amber, weight=BOLD)
        lab_heading.move_to(panel_box.get_top() + DOWN * 0.43)
        objective = MathTex(r"J(q;a,b)=a q^2+\frac{b}{q}", color=white, font_size=27)
        objective.move_to(panel_box.get_center() + UP * 0.7)
        derivative = MathTex(r"J'(q)=2aq-\frac{b}{q^2}", color=cyan, font_size=25)
        derivative.move_to(panel_box.get_center() + DOWN * 0.05)
        analytic = MathTex(r"q_*=(b/2a)^{1/3}", color=amber, font_size=23)
        analytic.move_to(panel_box.get_center() + DOWN * 0.85)
        note = Text("contrastar con búsqueda acotada", font_size=14, color=white)
        note.move_to(panel_box.get_center() + DOWN * 1.45)

        q_min, q_max = 1.0, 10.0
        a_value, b_value = 0.4, 50.0
        cost = lambda q: a_value * q**2 + b_value / q
        q_star = (b_value / (2 * a_value)) ** (1 / 3)
        axes3 = Axes(x_range=[q_min, q_max, 1], y_range=[0, 42, 10], x_length=6.35, y_length=3.0,
                     axis_config={"color": "#54718B", "include_ticks": True, "font_size": 13}, tips=False)
        axes3.move_to(RIGHT * 2.25 + DOWN * 0.25)
        curve = axes3.plot(cost, x_range=[q_min, q_max], color=cyan, stroke_width=3.5)
        qdot = Dot(axes3.c2p(q_star, cost(q_star)), radius=0.095, color=amber)
        min_line = DashedLine(axes3.c2p(q_star, 0), axes3.c2p(q_star, cost(q_star)),
                              color=amber, stroke_width=2.5)
        admissible = Line(axes3.c2p(q_min, 0), axes3.c2p(q_max, 0), color=red, stroke_width=8)
        admissible_label = Text("intervalo de operación admisible", font_size=13, color=red)
        admissible_label.next_to(axes3, DOWN, buff=0.12)
        min_label = MathTex(r"q_*\approx3.97", color=amber, font_size=20)
        min_label.next_to(qdot, UP, buff=0.12)
        axes_label = Text("caudal q", font_size=14, color=muted).next_to(axes3.x_axis, DOWN, buff=0.28)
        search_dots = VGroup(*[
            Dot(axes3.c2p(float(q), cost(float(q))), radius=0.045, color=white)
            for q in np.linspace(q_min, q_max, 21)
        ])
        q_range = VGroup(
            Text("a = 0.4", font_size=14, color=white),
            Text("b = 50", font_size=14, color=white),
            Text("al cambiar los parámetros, cambia la decisión", font_size=13, color=muted),
        ).arrange(DOWN, buff=0.13).move_to(RIGHT * 2.2 + DOWN * 2.65)
        lab_group = VGroup(lab_title, panel_box, lab_heading, objective, derivative, analytic, note,
                           axes3, curve, qdot, min_line, admissible, admissible_label, min_label, axes_label,
                           search_dots, q_range)
        remaining = enter(3, lab_title, tradeoff_group, FadeIn(panel_box), FadeIn(lab_heading),
                          Write(objective), Write(derivative), Write(analytic), FadeIn(note),
                          Create(axes3), Create(curve), Create(admissible), FadeIn(admissible_label),
                          Create(min_line), FadeIn(qdot), FadeIn(min_label), FadeIn(axes_label))
        self.play(LaggedStart(*[FadeIn(dot, scale=0.55) for dot in search_dots], lag_ratio=0.025),
                  run_time=max(0.6, remaining * 0.3))
        self.play(FadeIn(q_range), Indicate(qdot, color=amber), Indicate(admissible, color=red),
                  run_time=max(0.6, remaining * 0.3))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.35)
