"""Reconstrucción esquemática de la red británica y sus protecciones."""

import json
from pathlib import Path

import numpy as np
from manim import *


class CasoRedBritanica(Scene):
    def construct(self):
        self.camera.background_color = "#08111F"
        root = Path(__file__).resolve().parents[3]
        audio_root = root / "media" / "audio" / "V000_Andres"
        self.add_sound(str(audio_root / "escena_05.wav"))
        timing = json.loads((audio_root / "timing.json").read_text(encoding="utf-8"))
        scene_timing = next(s for s in timing["escenas"] if int(s["escena"]) == 5)
        parts = scene_timing["partes"]
        cyan, amber, red = "#54D6E8", "#FFC857", "#FF5A68"
        white, muted, panel = "#EAF2F8", "#8EA3B7", "#102537"

        def span(i):
            return float(parts[i]["duracion_s"]) + 0.30

        def heading(text):
            return Text(text, font_size=22, color=white, weight=BOLD).move_to(UP * 3.36)

        def enter(i, new_heading, old_group=None, *create):
            total = span(i)
            intro = min(0.85, total * 0.25)
            animations = []
            if old_group is not None:
                animations.append(FadeOut(old_group))
            animations.extend([FadeIn(new_heading, shift=0.1 * DOWN), *create])
            self.play(*animations, run_time=intro)
            return max(0.1, total - intro)

        # 0. El rayo, la línea que se abre y dos fuentes que dejan de aportar.
        h0 = heading("GRAN BRETAÑA · 9 DE AGOSTO DE 2019")
        points = {
            "a": LEFT * 5.4 + UP * 0.35, "b": LEFT * 3.5 + UP * 1.55,
            "c": LEFT * 1.4 + UP * 0.85, "d": RIGHT * 0.55 + UP * 1.5,
            "e": RIGHT * 2.7 + UP * 0.45, "f": RIGHT * 4.8 + UP * 1.2,
            "g": LEFT * 0.1 + DOWN * 1.0, "j": RIGHT * 2.0 + DOWN * 1.0,
        }
        pairs = [("a", "b"), ("b", "c"), ("c", "d"), ("d", "e"), ("e", "f"),
                 ("c", "g"), ("g", "j"), ("j", "e")]
        network = VGroup(*[
            Line(points[a], points[b], color="#31536B", stroke_width=4) for a, b in pairs
        ])
        nodes = VGroup(*[Dot(p, radius=0.10, color=cyan) for p in points.values()])
        wind = VGroup(
            Circle(radius=0.35, color=amber, stroke_width=3).move_to(points["a"] + UP * 0.42),
            Line(points["a"] + UP * 0.42, points["a"] + UP * 0.9, color=amber, stroke_width=3),
            Line(points["a"] + UP * 0.42, points["a"] + LEFT * 0.4 + DOWN * 0.1, color=amber, stroke_width=3),
            Line(points["a"] + UP * 0.42, points["a"] + RIGHT * 0.4 + DOWN * 0.1, color=amber, stroke_width=3),
        )
        plant = VGroup(
            RoundedRectangle(width=0.95, height=0.76, corner_radius=0.08,
                             color=amber, fill_color=panel, fill_opacity=1).move_to(points["f"] + UP * 0.45),
            Line(points["f"] + UP * 0.85, points["f"] + UP * 1.15, color=amber, stroke_width=3),
            Line(points["f"] + UP * 1.15, points["f"] + LEFT * 0.15 + UP * 1.0, color=amber, stroke_width=3),
            Line(points["f"] + UP * 1.15, points["f"] + RIGHT * 0.15 + UP * 1.0, color=amber, stroke_width=3),
        )
        lightning = VMobject(color=amber, stroke_width=7).set_points_as_corners([
            points["b"] + UP * 0.9, points["b"] + RIGHT * 0.2 + UP * 0.2,
            points["b"] + LEFT * 0.05 + UP * 0.2, points["b"] + RIGHT * 0.28 + DOWN * 0.58,
            points["b"] + RIGHT * 0.07 + DOWN * 0.1,
        ])
        pulse_path = VMobject().set_points_as_corners(
            [points["a"], points["b"], points["c"], points["g"], points["j"], points["e"]]
        )
        pulse = Dot(points["a"], radius=0.12, color=amber)
        event_note = Text("una línea se despeja; la red pierde generación", font_size=17, color=amber)
        event_note.to_edge(DOWN, buff=0.42)
        network_group = VGroup(h0, network, nodes, wind, plant, pulse, event_note)
        remaining = enter(0, h0, None, Create(network), FadeIn(nodes), FadeIn(wind), FadeIn(plant))
        self.play(ShowPassingFlash(lightning, time_width=0.7),
                  Indicate(network[1], color=amber), run_time=min(1.0, remaining * 0.16))
        remaining -= min(1.0, remaining * 0.16)
        self.play(FadeOut(wind), FadeOut(plant), FadeIn(event_note), Create(pulse),
                  MoveAlongPath(pulse, pulse_path), run_time=remaining, rate_func=linear)

        # 1. RoCoF se representa como una lectura que cae y una pendiente medida entre instantes.
        h1 = heading("ROCOF · RAPIDEZ DE CAMBIO DE FRECUENCIA")
        freq_axes = Axes(x_range=[0, 10, 2], y_range=[48.4, 50.2, 0.4],
                         x_length=6.6, y_length=3.05,
                         axis_config={"color": "#54718B", "include_ticks": False}, tips=False)
        freq_axes.move_to(RIGHT * 1.75 + DOWN * 0.3)
        freq = lambda t: 50 - 0.10 * t - 0.002 * t * t
        freq_curve = freq_axes.plot(freq, x_range=[0, 10], color=cyan, stroke_width=5)
        freq_label = MathTex(r"f(t)\;[\mathrm{Hz}]", color=muted, font_size=23)
        freq_label.move_to(freq_axes.get_left() + RIGHT * 0.65 + UP * 1.58)
        clock = ValueTracker(0)
        freq_dot = always_redraw(lambda: Dot(freq_axes.c2p(clock.get_value(), freq(clock.get_value())),
                                             radius=0.12, color=white))
        freq_trail = TracedPath(lambda: freq_dot.get_center(), stroke_color=amber, stroke_width=2.5)
        meter_frame = RoundedRectangle(width=2.0, height=1.15, corner_radius=0.12,
                                       color="#54718B", fill_color=panel, fill_opacity=1)
        meter_frame.move_to(LEFT * 4.2 + UP * 0.9)
        meter_name = Text("RELÉ", font_size=15, color=muted, weight=BOLD).next_to(meter_frame, UP, buff=0.1)
        meter_value = DecimalNumber(50.0, num_decimal_places=1, color=cyan, font_size=30)
        meter_value.add_updater(lambda m: m.set_value(freq(clock.get_value())))
        meter_value.move_to(meter_frame.get_center() + UP * 0.03)
        meter_unit = Text("Hz", font_size=18, color=muted).next_to(meter_value, RIGHT, buff=0.08)
        rocof_formula = MathTex(r"\mathrm{RoCoF}\approx\frac{\Delta f}{\Delta t}",
                                color=amber, font_size=30).move_to(DOWN * 2.62 + RIGHT * 0.8)
        rocof_group = VGroup(h1, freq_axes, freq_curve, freq_label, freq_dot, freq_trail,
                             meter_frame, meter_name, meter_value, meter_unit, rocof_formula)
        remaining = enter(1, h1, network_group, Create(freq_axes), Create(freq_curve), FadeIn(freq_label),
                          FadeIn(meter_frame), FadeIn(meter_name), FadeIn(meter_value), FadeIn(meter_unit),
                          Write(rocof_formula), FadeIn(freq_dot))
        self.add(freq_trail)
        self.play(clock.animate.set_value(5.0), Indicate(rocof_formula, color=amber),
                  run_time=remaining, rate_func=linear)

        # 2. Solo cuando se menciona el cálculo del informe, la cifra de 350 MW se hace visible.
        h2 = heading("GENERACIÓN DISTRIBUIDA DESCONECTADA")
        turbine_marks = VGroup(*[
            VGroup(Circle(radius=0.17, color=amber, stroke_width=2),
                   Line(ORIGIN, UP * 0.3, color=amber, stroke_width=2),
                   Line(ORIGIN, LEFT * 0.24 + DOWN * 0.12, color=amber, stroke_width=2),
                   Line(ORIGIN, RIGHT * 0.24 + DOWN * 0.12, color=amber, stroke_width=2)).move_to(
                       LEFT * (4.65 - 0.85 * i) + DOWN * 0.6
                   ) for i in range(3)
        ])
        estimate = VGroup(
            Text("ESTIMACIÓN DEL INFORME", font_size=14, color=muted, weight=BOLD),
            Text("≈ 350 MW", font_size=31, color=amber, weight=BOLD),
            Text("salieron por protección RoCoF", font_size=14, color=white),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to(LEFT * 4.0 + DOWN * 1.45)
        disconnected_marks = VGroup(*[
            Text("×", font_size=23, color=red, weight=BOLD).move_to(mark.get_center() + UP * 0.38)
            for mark in turbine_marks
        ])
        self.play(FadeOut(h1), FadeIn(h2, shift=0.1 * DOWN), FadeIn(turbine_marks),
                  FadeIn(disconnected_marks), run_time=min(0.8, span(2) * 0.18))
        remaining = span(2) - min(0.8, span(2) * 0.18)
        self.play(turbine_marks.animate.shift(LEFT * 0.45), FadeIn(estimate, shift=0.15 * UP),
                  Indicate(freq_dot, color=amber), run_time=remaining, rate_func=smooth)

        # 3. Primero aparece el umbral de frecuencia; después el deslastre de 931 MW.
        h3 = heading("LFDD · DESLASTRE AUTOMÁTICO DE DEMANDA")
        threshold = DashedLine(freq_axes.c2p(0, 48.8), freq_axes.c2p(10, 48.8),
                               color=red, dash_length=0.1, stroke_width=3)
        threshold_label = Text("48.8 Hz", font_size=17, color=red, weight=BOLD)
        threshold_label.next_to(freq_axes.c2p(8.8, 48.8), UP, buff=0.08)
        load_card = VGroup(
            Text("DEMANDA DESCONECTADA", font_size=14, color=muted, weight=BOLD),
            Text("931 MW", font_size=33, color=red, weight=BOLD),
            Text("reporte del operador · LFDD", font_size=14, color=white),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to(LEFT * 4.0 + DOWN * 1.45)
        threshold_phase = span(3) * 0.50
        # Cambia el título en una transición corta para evitar que se lean dos
        # encabezados a la vez durante varios segundos.
        self.play(FadeOut(h2), FadeOut(turbine_marks), FadeOut(disconnected_marks),
                  FadeIn(h3, shift=0.1 * DOWN), run_time=0.40)
        self.play(Create(threshold), clock.animate.set_value(10.0),
                  run_time=threshold_phase - 0.40, rate_func=linear)
        self.play(FadeIn(threshold_label), Indicate(threshold_label, color=red),
                  run_time=span(3) * 0.15)
        # Cambia la cifra sin fundir ambos rótulos entre sí: durante la
        # revisión se superponían 350 MW y 931 MW justo al nombrar el segundo.
        card_transition = span(3) * 0.35
        self.play(FadeOut(estimate, shift=0.08 * UP), run_time=0.25)
        self.play(FadeIn(load_card, shift=0.12 * UP), run_time=0.40)
        self.play(Indicate(load_card[1], color=red, scale_factor=1.08), run_time=0.70)
        self.wait(max(0.1, card_transition - 1.35))
        event_group = VGroup(h3, freq_axes, freq_curve, freq_label, freq_dot, freq_trail,
                             rocof_formula,
                             meter_frame, meter_name, meter_value, meter_unit, threshold,
                             threshold_label, load_card, turbine_marks, disconnected_marks)

        # 4. La secante se dibuja larga, gruesa y con sus muestras ancladas a la curva.
        h4 = heading("EL RELÉ COMPARA DOS MUESTRAS")
        sample_axes = Axes(x_range=[0, 8, 1], y_range=[-1.4, 1.4, 1],
                           x_length=8.9, y_length=3.15,
                           axis_config={"color": "#54718B", "include_ticks": False}, tips=False).shift(DOWN * 0.5)
        signal = lambda x: 0.4 * np.sin(0.72 * x) - 0.05 * x
        signal_curve = sample_axes.plot(signal, x_range=[0, 8], color=cyan, stroke_width=4)
        x0, h = 2.3, ValueTracker(2.7)
        point0 = sample_axes.c2p(x0, signal(x0))
        def point1():
            return sample_axes.c2p(x0 + h.get_value(), signal(x0 + h.get_value()))
        dot0 = Dot(point0, radius=0.11, color=amber)
        dot1 = always_redraw(lambda: Dot(point1(), radius=0.11, color=amber))
        def long_secant(interval, color=amber, width=5, opacity=1):
            slope = (signal(x0 + interval) - signal(x0)) / interval
            left_x, right_x = 0.2, 7.7
            return Line(sample_axes.c2p(left_x, signal(x0) + slope * (left_x - x0)),
                        sample_axes.c2p(right_x, signal(x0) + slope * (right_x - x0)),
                        color=color, stroke_width=width, stroke_opacity=opacity)
        secant = always_redraw(lambda: long_secant(h.get_value()))
        delta_t = always_redraw(lambda: DoubleArrow(sample_axes.c2p(x0, -1.23),
                              sample_axes.c2p(x0 + h.get_value(), -1.23),
                              color=amber, buff=0, stroke_width=2))
        delta_label = always_redraw(lambda: MathTex(r"\Delta t", color=amber, font_size=21)
                                    .next_to(delta_t, DOWN, buff=0.03))
        secant_formula = MathTex(r"\frac{f_k-f_{k-1}}{\Delta t}",
                                 color=white, font_size=31).move_to(UP * 2.35)
        secant_group = VGroup(h4, sample_axes, signal_curve, dot0, dot1, secant,
                              delta_t, delta_label, secant_formula)
        remaining = enter(4, h4, event_group, Create(sample_axes), Create(signal_curve),
                          FadeIn(dot0), FadeIn(dot1), Create(secant), Create(delta_t),
                          FadeIn(delta_label), Write(secant_formula))
        trail = VGroup()
        for next_h in [2.1, 1.55, 1.05, 0.68, 0.42]:
            trail.add(long_secant(h.get_value(), width=2.3, opacity=0.24))
            secant_group.add(trail[-1])
            self.add(trail[-1])
            self.play(h.animate.set_value(next_h), run_time=remaining / 5, rate_func=smooth)
        self.bring_to_front(secant, dot0, dot1, delta_t, delta_label)

        # 5–6. Una ventana corta responde rápido y amplifica ruido; una larga suaviza y retrasa.
        h5 = heading("VENTANA CORTA · RESPUESTA RÁPIDA, MÁS RUIDO")
        noisy = sample_axes.plot(lambda x: signal(x) + 0.13 * np.sin(8.5 * x),
                                 x_range=[0, 8], color=red, stroke_width=2.5)
        short_window = RoundedRectangle(width=1.25, height=2.25, corner_radius=0.1,
                                        color=amber, stroke_width=4).move_to(sample_axes.c2p(3.5, 0))
        short_signal_group = VGroup(h5, sample_axes, signal_curve, noisy, short_window)
        remaining = enter(5, h5, secant_group, Create(sample_axes), Create(signal_curve), Create(noisy),
                          Create(short_window))
        self.play(Indicate(short_window, color=amber), run_time=remaining)

        h6 = heading("VENTANA LARGA · MÁS SUAVE, PERO TARDA")
        long_window = RoundedRectangle(width=4.5, height=2.55, corner_radius=0.1,
                                       color=cyan, stroke_width=4).move_to(sample_axes.c2p(3.5, 0))
        self.play(FadeOut(h5), FadeIn(h6, shift=0.1 * DOWN),
                  ReplacementTransform(short_window, long_window),
                  Indicate(signal_curve, color=cyan), run_time=span(6))
        window_group = VGroup(h6, sample_axes, signal_curve, noisy, long_window)

        # 7. Dos protecciones distintas: pendiente de frecuencia y salto del ángulo de fase.
        h7 = heading("ROCOF NO ES VECTOR SHIFT")
        divider = Line(ORIGIN + UP * 2.25, ORIGIN + DOWN * 2.2, color="#31536B", stroke_width=2)
        left_title = Text("RoCoF", font_size=23, color=cyan, weight=BOLD).move_to(LEFT * 3.4 + UP * 2.25)
        right_title = Text("VECTOR SHIFT", font_size=23, color=amber, weight=BOLD).move_to(RIGHT * 3.3 + UP * 2.25)
        left_axes = Axes(x_range=[0, 4, 1], y_range=[0, 4, 1], x_length=4.7, y_length=2.2,
                         axis_config={"color": "#54718B", "include_ticks": False}, tips=False)
        left_axes.move_to(LEFT * 3.4 + DOWN * 0.2)
        left_curve = left_axes.plot(lambda x: 3.3 - 0.65 * x, x_range=[0, 4], color=cyan, stroke_width=4)
        left_formula = MathTex(r"\frac{\Delta f}{\Delta t}", color=cyan, font_size=28)
        left_formula.move_to(LEFT * 3.4 + DOWN * 1.95)
        origin = RIGHT * 3.25 + DOWN * 0.3
        center_dot = Dot(origin, radius=0.09, color=white)
        base_ray = Arrow(origin, origin + RIGHT * 1.65, color=muted, buff=0, stroke_width=3)
        angle = ValueTracker(0)
        phase_ray = always_redraw(lambda: Arrow(
            origin, origin + 1.65 * np.array([np.cos(angle.get_value()), np.sin(angle.get_value()), 0]),
            color=amber, buff=0, stroke_width=5, max_tip_length_to_length_ratio=0.12,
        ))
        arc6 = Arc(radius=0.66, start_angle=0, angle=6 * DEGREES, color=amber, stroke_width=5)
        arc6.move_arc_center_to(origin)
        six = Text("6°", font_size=28, color=amber, weight=BOLD).move_to(origin + RIGHT * 0.9 + UP * 0.24)
        vector_note = Text("umbral histórico en ciertos equipos", font_size=14, color=muted)
        vector_note.move_to(RIGHT * 3.35 + DOWN * 1.65)
        vector_group = VGroup(h7, divider, left_title, right_title, left_axes, left_curve,
                              left_formula, center_dot, base_ray, phase_ray, arc6, six, vector_note)
        remaining = enter(7, h7, window_group, Create(divider), FadeIn(left_title), FadeIn(right_title),
                          Create(left_axes), Create(left_curve), Write(left_formula),
                          FadeIn(center_dot), GrowArrow(base_ray))
        self.add(phase_ray)
        self.play(angle.animate.set_value(6 * DEGREES), Create(arc6),
                  run_time=remaining * 0.64, rate_func=smooth)
        self.play(FadeIn(six), FadeIn(vector_note), Indicate(left_formula, color=cyan),
                  run_time=remaining * 0.36)

        # 8. Los 20° quedan en otro panel y otro contexto, sin superponerse con los 6°.
        h8 = heading("DOS CIFRAS · DOS CONTEXTOS")
        left_card = VGroup(
            RoundedRectangle(width=4.9, height=3.75, corner_radius=0.16,
                             color="#54718B", fill_color=panel, fill_opacity=0.55),
            Text("VECTOR SHIFT", font_size=17, color=amber, weight=BOLD),
            Text("umbral histórico citado", font_size=14, color=muted),
            Text("6°", font_size=34, color=amber, weight=BOLD),
        )
        left_card[1].move_to(left_card[0].get_top() + DOWN * 0.45)
        left_card[2].move_to(left_card[0].get_center() + UP * 0.35)
        left_card[3].move_to(left_card[0].get_center() + DOWN * 0.4)
        right_card = VGroup(
            RoundedRectangle(width=4.9, height=3.75, corner_radius=0.16,
                             color="#54718B", fill_color=panel, fill_opacity=0.55),
            Text("IEEE 1547-2018", font_size=17, color=red, weight=BOLD),
            Text("ride-through · otro contexto", font_size=14, color=muted),
            Text("20°", font_size=34, color=red, weight=BOLD),
        )
        right_card[0].move_to(RIGHT * 2.8 + DOWN * 0.25)
        right_card[1].move_to(right_card[0].get_top() + DOWN * 0.45)
        right_card[2].move_to(right_card[0].get_center() + UP * 0.35)
        right_card[3].move_to(right_card[0].get_center() + DOWN * 0.4)
        left_card[0].move_to(LEFT * 2.8 + DOWN * 0.25)
        left_card[1].move_to(left_card[0].get_top() + DOWN * 0.45)
        left_card[2].move_to(left_card[0].get_center() + UP * 0.35)
        left_card[3].move_to(left_card[0].get_center() + DOWN * 0.4)
        context_note = Text("20° no es una configuración RoCoF recomendada para Gran Bretaña.",
                            font_size=16, color=white).to_edge(DOWN, buff=0.32)
        context_group = VGroup(h8, left_card, right_card, context_note)
        remaining = enter(8, h8, vector_group, FadeIn(left_card), FadeIn(right_card))
        self.play(Indicate(left_card[3], color=amber), Indicate(right_card[3], color=red),
                  run_time=remaining * 0.62)
        self.play(FadeIn(context_note), run_time=remaining * 0.38)

        # 9. La ventana útil queda entre ruido y demora; no hay una regla universal.
        h9 = heading("ELEGIR LA VENTANA ES UNA DECISIÓN DE INGENIERÍA")
        rail = Line(LEFT * 4.8, RIGHT * 4.8, color="#54718B", stroke_width=6).shift(DOWN * 0.35)
        knob = Dot(LEFT * 4.65 + DOWN * 0.35, radius=0.22, color=amber)
        short = Text("muy corta", font_size=18, color=red).next_to(rail, DOWN, buff=0.3).to_edge(LEFT, buff=1.3)
        long = Text("muy larga", font_size=18, color=cyan).next_to(rail, DOWN, buff=0.3).to_edge(RIGHT, buff=1.3)
        noise_note = Text("ruido amplificado", font_size=15, color=red).move_to(LEFT * 4.0 + UP * 0.6)
        delay_note = Text("reacción tardía", font_size=15, color=cyan).move_to(RIGHT * 3.9 + UP * 0.6)
        center_note = Text("ventana adecuada al sistema y al sensor", font_size=18, color=white, weight=BOLD)
        center_note.move_to(DOWN * 1.55)
        close_group = VGroup(h9, rail, knob, short, long, noise_note, delay_note, center_note)
        remaining = enter(9, h9, context_group, Create(rail), FadeIn(knob), FadeIn(short),
                          FadeIn(long), FadeIn(noise_note), FadeIn(delay_note))
        self.play(knob.animate.move_to(RIGHT * 4.4 + DOWN * 0.35),
                  run_time=remaining * 0.42, rate_func=smooth)
        self.play(knob.animate.move_to(ORIGIN + DOWN * 0.35), FadeIn(center_note),
                  run_time=remaining * 0.58, rate_func=smooth)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.35)
