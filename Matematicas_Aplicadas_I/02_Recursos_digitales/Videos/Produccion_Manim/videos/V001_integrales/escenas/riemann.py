"""Escenas narrativas para V001: sumas de Riemann e integral definida."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import soundfile as sf
from manim import *


ROOT = Path(__file__).resolve().parents[3]
AUDIO = ROOT / "media" / "audio" / "V001_Andres"
BG = "#08111F"
PANEL = "#102537"
CYAN = "#54D6E8"
AMBER = "#FFC857"
MINT = "#60E1B2"
RED = "#FF6577"
MUTED = "#9BAFC3"


def label(text: str, size: int = 24, color: str = WHITE, **kwargs) -> Text:
    return Text(text, font_size=size, color=color, **kwargs)


def curve_power(t: float) -> float:
    """Curva sintética de la unidad: 40 a 70 kW y 354.6 kWh en seis horas."""
    return 40 + 5 * t + (41 / 60) * t * (6 - t)


def rectangles(axes: Axes, f, a: float, b: float, n: int, side: str,
               color: str, opacity: float = 0.48, stroke: float = 1.0) -> VGroup:
    dx = (b - a) / n
    boxes = VGroup()
    for i in range(n):
        x0, x1 = a + i * dx, a + (i + 1) * dx
        sample = x0 if side == "left" else x1
        y = f(sample)
        poly = Polygon(
            axes.c2p(x0, 0), axes.c2p(x1, 0),
            axes.c2p(x1, y), axes.c2p(x0, y),
            stroke_color=color, stroke_width=stroke,
            fill_color=color, fill_opacity=opacity,
        )
        boxes.add(poly)
    return boxes


class NarratedScene(Scene):
    scene_number = 0
    pre_roll = 0.0

    def start_voice(self):
        self.camera.background_color = BG
        audio = AUDIO / f"escena_{self.scene_number:02}.wav"
        if audio.exists():
            self.add_sound(str(audio), time_offset=self.pre_roll)
            return sf.info(audio).duration + self.pre_roll
        return 0.0

    def end_on_voice(self, duration: float):
        # Las animaciones marcan el ritmo visual; la pausa final conserva la frase completa.
        elapsed = self.time
        remaining = duration + 0.18 - elapsed
        if remaining > 0.02:
            self.wait(remaining)


class HookMedidor(NarratedScene):
    scene_number = 1

    def construct(self):
        voice_duration = self.start_voice()
        heading = label("AHORA", 21, MUTED, weight=SEMIBOLD).to_edge(UP, buff=0.45)
        meter = Circle(radius=1.06, color="#54718B", stroke_width=5).shift(LEFT * 3.65 + DOWN * 0.05)
        center = Dot(meter.get_center(), color=WHITE, radius=0.08)
        arc = Arc(radius=0.78, start_angle=PI * 0.85, angle=PI * 1.3, color="#29475C", stroke_width=7)
        arc.move_to(meter)
        needle = Line(meter.get_center(), meter.get_center() + UP * 0.74, color=AMBER, stroke_width=5)
        power = label("P(t)", 28, CYAN, weight=BOLD).next_to(meter, DOWN, buff=0.28)
        unit = label("kW", 20, MUTED).next_to(power, RIGHT, buff=0.18)
        self.play(FadeIn(heading), Create(arc), FadeIn(meter), FadeIn(center), Create(needle),
                  FadeIn(power), FadeIn(unit), run_time=1.4)

        house = VGroup(
            Polygon(LEFT * 0.82 + DOWN * 0.18, UP * 0.0 + UP * 0.78,
                    RIGHT * 0.82 + DOWN * 0.18, color=CYAN, stroke_width=4),
            Rectangle(width=1.35, height=1.12, color=CYAN, stroke_width=4),
            Rectangle(width=0.30, height=0.55, color=AMBER, fill_color=AMBER, fill_opacity=0.85)
                .move_to(DOWN * 0.30),
            Square(side_length=0.25, color=AMBER, fill_color=AMBER, fill_opacity=0.75)
                .move_to(LEFT * 0.43 + UP * 0.20),
            Square(side_length=0.25, color=AMBER, fill_color=AMBER, fill_opacity=0.75)
                .move_to(RIGHT * 0.43 + UP * 0.20),
        ).move_to(LEFT * 0.20 + DOWN * 0.20)
        wire = CubicBezier(meter.get_right(), LEFT * 1.1 + UP * 0.25,
                           RIGHT * 0.5 + UP * 0.25, house.get_left(), color=CYAN, stroke_width=3)
        self.play(Create(wire), FadeIn(house, shift=0.18 * RIGHT), run_time=1.0)
        self.play(Rotate(needle, angle=-0.67, about_point=meter.get_center()),
                  Flash(house, color=AMBER, flash_radius=0.95), run_time=1.15)

        # Cada pulso representa una lectura integrada durante un intervalo.
        counter = RoundedRectangle(width=2.75, height=1.35, corner_radius=0.14,
                                   color="#54718B", fill_color=PANEL, fill_opacity=1)
        counter.shift(RIGHT * 3.70 + UP * 0.10)
        counter_label = label("ENERGÍA", 18, MUTED, weight=SEMIBOLD).next_to(counter, UP, buff=0.16)
        digits = label("0.0", 40, WHITE, weight=BOLD).move_to(counter.get_center() + LEFT * 0.2)
        kwh = label("kWh", 18, CYAN).next_to(digits, RIGHT, buff=0.14)
        self.play(FadeIn(counter, shift=0.15 * LEFT), FadeIn(counter_label), Write(digits), FadeIn(kwh), run_time=0.8)

        pulse_path = Line(meter.get_right(), counter.get_left(), color=AMBER)
        pulses = VGroup(*[Dot(color=AMBER, radius=0.075).move_to(pulse_path.point_from_proportion(0.0))
                          for _ in range(4)])
        self.add(pulses)
        self.play(LaggedStart(*[
            MoveAlongPath(p, pulse_path.copy()) for p in pulses
        ], lag_ratio=0.23), run_time=2.3, rate_func=linear)
        self.play(Transform(digits, label("18.4", 40, WHITE, weight=BOLD).move_to(digits)),
                  Indicate(counter, color=CYAN, scale_factor=1.04), run_time=0.8)

        # El contador se convierte en una pregunta visual sobre tasas y tiempo.
        axes = Axes(x_range=[0, 6, 1], y_range=[0, 8, 2], x_length=4.25, y_length=2.15,
                    axis_config={"color": "#54718B", "stroke_width": 2, "include_tip": True})
        axes.shift(DOWN * 1.42 + RIGHT * 0.45)
        sample = lambda t: 3.2 + 0.45 * t + 0.11 * t * (6 - t)
        graph = axes.plot(sample, x_range=[0, 6], color=CYAN, stroke_width=4)
        initial_bars = rectangles(axes, sample, 0, 6, 6, "left", AMBER, 0.32, 1.4)
        graph_label = label("POTENCIA EN EL TIEMPO", 16, MUTED).next_to(axes, UP, buff=0.10)
        self.play(FadeOut(wire), FadeOut(house), FadeOut(power), FadeOut(unit), FadeOut(meter),
                  FadeOut(arc), FadeOut(center), FadeOut(needle), FadeOut(counter), FadeOut(counter_label),
                  FadeOut(digits), FadeOut(kwh), FadeOut(pulses),
                  Create(axes), Create(graph), FadeIn(initial_bars), FadeIn(graph_label), run_time=1.25)
        self.play(Indicate(initial_bars, color=AMBER, scale_factor=1.02), run_time=0.75)
        density = label("6 lecturas", 20, AMBER, weight=SEMIBOLD).move_to(RIGHT * 4.5 + UP * 0.75)
        fine12 = rectangles(axes, sample, 0, 6, 12, "left", MINT, 0.30, 0.75)
        fine26 = rectangles(axes, sample, 0, 6, 26, "left", MINT, 0.15, 0.45)
        self.play(FadeIn(density), run_time=0.3)
        self.play(initial_bars.animate.set_opacity(0.14), FadeIn(fine12, lag_ratio=0.04),
                  Transform(density, label("12 lecturas", 20, AMBER, weight=SEMIBOLD).move_to(density)),
                  run_time=1.8)
        self.play(FadeIn(fine26, lag_ratio=0.025),
                  Transform(density, label("26 lecturas", 20, AMBER, weight=SEMIBOLD).move_to(density)),
                  run_time=1.8)
        area_caption = label("el área aproxima la energía", 18, MUTED).to_edge(DOWN, buff=0.24)
        self.play(FadeIn(area_caption, shift=0.1 * UP), run_time=0.55)
        self.end_on_voice(voice_duration)


class IdentidadCurso(NarratedScene):
    scene_number = 2
    pre_roll = 1.9

    def construct(self):
        voice_duration = self.start_voice()
        # Cortinilla original reutilizada para mantener la identidad sonora del curso.
        stinger = ROOT / "media" / "audio" / "V000_Andres" / "cortinilla_original.wav"
        if stinger.exists():
            self.add_sound(str(stinger), time_offset=0)
        brand = label("UNIDAD 3", 20, AMBER, weight=BOLD).to_edge(UP, buff=0.55)
        course = label("Matemáticas Aplicadas", 34, WHITE, weight=BOLD).next_to(brand, DOWN, buff=0.13)
        self.play(FadeIn(brand, shift=0.12 * UP), FadeIn(course, shift=0.12 * UP), run_time=0.7)

        axes = Axes(x_range=[0, 6, 1], y_range=[0, 8, 2], x_length=7.2, y_length=3.25,
                    axis_config={"color": "#54718B", "stroke_width": 2, "include_tip": True})
        axes.shift(DOWN * 0.65)
        rate = lambda t: 2.3 + 0.34 * t + 0.12 * t * (6 - t)
        graph = axes.plot(rate, x_range=[0, 6], color=CYAN, stroke_width=4.4)
        self.play(Transform(course, label("De la tasa al total", 33, WHITE, weight=BOLD).move_to(course)),
                  Create(axes), Create(graph), run_time=1.35)

        dx = 1.0
        bars = rectangles(axes, rate, 0, 6, 6, "left", AMBER, 0.5, 1.5)
        width = DoubleArrow(axes.c2p(1, 0.2), axes.c2p(2, 0.2), color=AMBER, buff=0,
                            stroke_width=2, tip_length=0.12)
        width_text = Text("Δt", color=AMBER, font_size=27).next_to(width, DOWN, buff=0.08)
        self.play(FadeIn(bars, lag_ratio=0.12), run_time=1.2)
        self.play(Create(width), FadeIn(width_text), run_time=0.55)
        density = label("n = 6", 20, AMBER, weight=SEMIBOLD).move_to(RIGHT * 4.8 + DOWN * 0.2)
        more12 = rectangles(axes, rate, 0, 6, 12, "left", MINT, 0.30, 0.75)
        more26 = rectangles(axes, rate, 0, 6, 26, "left", MINT, 0.13, 0.45)
        self.play(FadeIn(density), run_time=0.3)
        self.play(bars.animate.set_opacity(0.14), FadeIn(more12, lag_ratio=0.035),
                  Transform(density, label("n = 12", 20, AMBER, weight=SEMIBOLD).move_to(density)),
                  run_time=1.8)
        self.play(FadeIn(more26, lag_ratio=0.025),
                  Transform(density, label("n = 26", 20, AMBER, weight=SEMIBOLD).move_to(density)),
                  run_time=1.8)
        sum_formula = Text("Σ r(t) Δt  →  ∫ r(t) dt", color=WHITE, font_size=31)
        sum_formula.to_edge(DOWN, buff=0.28)
        self.play(Write(sum_formula), run_time=1.3)
        self.play(FadeOut(brand), FadeOut(course), run_time=0.5)
        self.end_on_voice(voice_duration)


class TasaAIntegral(NarratedScene):
    scene_number = 3

    def construct(self):
        voice_duration = self.start_voice()
        title = label("POTENCIA MEDIDA  →  ENERGÍA ACUMULADA", 21, MUTED, weight=SEMIBOLD)
        title.to_edge(UP, buff=0.38)
        axes = Axes(x_range=[0, 6, 1], y_range=[0, 80, 20], x_length=8.9, y_length=4.55,
                    axis_config={"color": "#54718B", "stroke_width": 2, "include_tip": True},
                    tips=True)
        axes.shift(LEFT * 0.55 + DOWN * 0.22)
        x_label = label("tiempo  t  (h)", 17, MUTED).next_to(axes.x_axis, DOWN, buff=0.22)
        y_label = label("P(t)  (kW)", 17, MUTED).rotate(PI / 2).next_to(axes.y_axis, LEFT, buff=0.22)
        graph = axes.plot(curve_power, x_range=[0, 6], color=CYAN, stroke_width=4.6)
        self.play(FadeIn(title), Create(axes), FadeIn(x_label), FadeIn(y_label), Create(graph), run_time=1.65)

        left = rectangles(axes, curve_power, 0, 6, 6, "left", AMBER, 0.48, 1.45)
        left_sum = label("IZQUIERDA  338.9 kWh", 20, AMBER, weight=SEMIBOLD)
        exact = label("INTEGRAL  354.6 kWh", 20, WHITE, weight=SEMIBOLD).to_edge(DOWN, buff=0.26)
        right = rectangles(axes, curve_power, 0, 6, 6, "right", RED, 0.24, 1.25)
        right_sum = label("DERECHA  368.9 kWh", 20, RED, weight=SEMIBOLD)
        results = VGroup(left_sum, exact, right_sum).arrange(RIGHT, buff=0.42).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(left, lag_ratio=0.10), run_time=1.35)
        self.play(FadeIn(left_sum), Indicate(left, color=AMBER, scale_factor=1.02), run_time=0.8)

        self.play(FadeIn(right, lag_ratio=0.10), FadeIn(right_sum), FadeIn(exact), run_time=1.2)

        formula = Text("E = lim (n→∞) Σ P(t_i) Δt = ∫ 0→6 P(t) dt", color=WHITE, font_size=28)
        formula.to_edge(UP, buff=0.78)
        formula.shift(DOWN * 0.17)
        self.play(FadeIn(formula, shift=0.12 * DOWN), run_time=0.65)

        # Se acumulan rastros de aproximaciones sucesivamente más finas.
        trail = VGroup()
        for n, opacity in [(12, 0.17), (24, 0.11), (26, 0.07)]:
            fine = rectangles(axes, curve_power, 0, 6, n, "left", MINT, opacity, 0.55)
            fine_right = rectangles(axes, curve_power, 0, 6, n, "right", RED, opacity * 0.65, 0.45)
            self.play(FadeIn(fine, lag_ratio=0.012), FadeIn(fine_right, lag_ratio=0.012), run_time=1.15)
            trail.add(fine)
            trail.add(fine_right)
        self.play(Indicate(graph, color=WHITE, scale_factor=1.01), run_time=0.6)
        self.end_on_voice(voice_duration)


class CondicionInicial(NarratedScene):
    scene_number = 4

    def construct(self):
        voice_duration = self.start_voice()
        headline = label("EL CAMBIO SE SUMA A LO QUE YA HABÍA", 22, MUTED, weight=SEMIBOLD)
        headline.to_edge(UP, buff=0.4)
        self.play(FadeIn(headline), run_time=0.55)
        positions = [-3.65, 0, 3.65]
        starts = [0.50, 1.05, 1.60]
        tanks = VGroup()
        water = VGroup()
        initial_lines = VGroup()
        final_lines = VGroup()
        labels = VGroup()
        for i, (x, h0) in enumerate(zip(positions, starts)):
            shell = RoundedRectangle(width=1.82, height=3.55, corner_radius=0.12,
                                     color="#6B91A8", stroke_width=3, fill_color="#0C1B2B", fill_opacity=0.35)
            shell.move_to([x, -0.12, 0])
            inner_bottom = shell.get_bottom()[1] + 0.16
            usable = 3.20
            fill = Rectangle(width=1.48, height=max(0.08, usable * h0 / 3.2),
                             stroke_width=0, fill_color=CYAN, fill_opacity=0.64)
            fill.move_to([x, inner_bottom + fill.height / 2, 0])
            line0 = Line([x - 0.68, inner_bottom + fill.height, 0],
                         [x + 0.68, inner_bottom + fill.height, 0], color=AMBER, stroke_width=2.2)
            line1 = Line([x - 0.68, inner_bottom + fill.height + 0.72, 0],
                         [x + 0.68, inner_bottom + fill.height + 0.72, 0], color=MINT, stroke_width=2.2)
            caption = label(f"V₀ = {int(h0 * 100)}", 16, AMBER).next_to(shell, DOWN, buff=0.15)
            tanks.add(shell); water.add(fill); initial_lines.add(line0); final_lines.add(line1); labels.add(caption)
        self.play(LaggedStart(*[Create(t) for t in tanks], lag_ratio=0.12), run_time=0.9)
        self.play(LaggedStart(*[FadeIn(w) for w in water], lag_ratio=0.12),
                  LaggedStart(*[Create(l) for l in initial_lines], lag_ratio=0.12),
                  FadeIn(labels), run_time=0.9)

        for i, fill in enumerate(water):
            new_height = fill.height + 0.72
            shell = tanks[i]
            bottom = shell.get_bottom()[1] + 0.16
            final_fill = Rectangle(width=1.48, height=new_height, stroke_width=0,
                                   fill_color=CYAN, fill_opacity=0.68)
            final_fill.move_to([shell.get_center()[0], bottom + new_height / 2, 0])
            self.play(Transform(fill, final_fill), Create(final_lines[i]), run_time=1.35)

        for x in positions:
            stream = VGroup(*[
                Dot(color=AMBER, radius=0.06).move_to([x + np.sin(j) * 0.12, 1.96, 0])
                for j in [0, 1.2, 2.4]
            ])
            self.play(LaggedStart(*[MoveAlongPath(d, Line(d.get_center(), [x, 1.35, 0]))
                                    for d in stream], lag_ratio=0.12), run_time=0.65)

        formula = Text("Vfinal = V0 + ∫ q(t) dt", color=WHITE, font_size=34)
        formula.to_edge(DOWN, buff=0.32)
        self.play(Write(formula), run_time=0.75)
        self.play(Indicate(water[1], color=CYAN, scale_factor=1.03), run_time=0.6)
        self.end_on_voice(voice_duration)


class Aplicaciones(NarratedScene):
    scene_number = 5

    def construct(self):
        voice_duration = self.start_voice()
        heading = label("TRES SISTEMAS, LA MISMA OPERACIÓN", 21, MUTED, weight=SEMIBOLD)
        heading.to_edge(UP, buff=0.38)
        self.play(FadeIn(heading), run_time=0.5)

        # Vehículo: velocidad acumulada y marca de desplazamiento.
        road = Line(LEFT * 5.6 + UP * 1.55, RIGHT * 5.6 + UP * 1.55,
                    color="#54718B", stroke_width=3)
        lane_marks = VGroup(*[Line([x, 1.55, 0], [x + 0.42, 1.55, 0], color=WHITE, stroke_width=2)
                              for x in np.arange(-5.2, 5.1, 1.5)])
        car = VGroup(
            RoundedRectangle(width=1.25, height=0.38, corner_radius=0.12,
                             color=CYAN, fill_color="#16435A", fill_opacity=1),
            Polygon(LEFT * 0.32 + UP * 0.19, LEFT * 0.12 + UP * 0.48,
                    RIGHT * 0.33 + UP * 0.48, RIGHT * 0.52 + UP * 0.19,
                    color=CYAN, fill_color="#16435A", fill_opacity=1),
            Circle(radius=0.14, color=BG, fill_color=BG, fill_opacity=1).shift(LEFT * 0.36 + DOWN * 0.18),
            Circle(radius=0.14, color=BG, fill_color=BG, fill_opacity=1).shift(RIGHT * 0.38 + DOWN * 0.18),
        ).move_to(LEFT * 4.85 + UP * 1.9)
        speed_axes = Axes(x_range=[0, 6, 2], y_range=[0, 8, 4], x_length=4.3, y_length=1.8,
                          axis_config={"color": "#54718B", "stroke_width": 1.5, "include_tip": True})
        speed_axes.shift(LEFT * 2.65 + DOWN * 0.65)
        speed = lambda t: 1.2 + 0.55 * t
        speed_graph = speed_axes.plot(speed, x_range=[0, 6], color=CYAN, stroke_width=3.5)
        speed_area = rectangles(speed_axes, speed, 0, 6, 6, "left", AMBER, 0.42, 0.8)
        speed_label = label("v(t)  →  recorrido", 16, WHITE).next_to(speed_axes, UP, buff=0.07)
        odometer = label("0 m", 22, AMBER, weight=BOLD).move_to(RIGHT * 4.2 + DOWN * 0.72)
        self.play(Create(road), FadeIn(lane_marks), FadeIn(car), Create(speed_axes), Create(speed_graph),
                  FadeIn(speed_area), FadeIn(speed_label), FadeIn(odometer), run_time=1.2)
        odometer_track = Line(speed_axes.c2p(0, speed(0)), speed_axes.c2p(6, speed(6)))
        speed_marker = Dot(color=AMBER, radius=0.075).move_to(odometer_track.get_start())
        self.add(speed_marker)
        self.play(car.animate.shift(RIGHT * 8.2), MoveAlongPath(speed_marker, odometer_track),
                  Transform(odometer, label("desplazamiento", 19, AMBER, weight=BOLD).move_to(odometer)),
                  run_time=3.0, rate_func=smooth)

        # Infusión: gotas discretas se vuelven dosis acumulada.
        self.play(FadeOut(road), FadeOut(lane_marks), FadeOut(car), FadeOut(speed_axes), FadeOut(speed_graph),
                  FadeOut(speed_area), FadeOut(speed_label), FadeOut(odometer), run_time=0.55)
        bag = VGroup(
            RoundedRectangle(width=1.15, height=1.42, corner_radius=0.13,
                             color=CYAN, stroke_width=3, fill_color="#10364A", fill_opacity=0.72),
            Line(LEFT * 0.22 + UP * 0.24, RIGHT * 0.22 + UP * 0.24, color=WHITE, stroke_width=3),
            Line(LEFT * 0.10 + UP * 0.70, RIGHT * 0.10 + UP * 0.70, color=AMBER, stroke_width=3),
        ).move_to(LEFT * 3.3 + UP * 0.4)
        tube = Line(bag.get_bottom(), bag.get_bottom() + DOWN * 1.35, color=CYAN, stroke_width=3)
        droplet = Dot(color=AMBER, radius=0.085).move_to(tube.get_top())
        patient = VGroup(
            Circle(radius=0.42, color="#D9E7F2", fill_color="#D9E7F2", fill_opacity=1),
            RoundedRectangle(width=2.7, height=0.65, corner_radius=0.22,
                             color="#54718B", fill_color="#183146", fill_opacity=1).shift(DOWN * 0.62),
        ).move_to(RIGHT * 2.0 + DOWN * 0.4)
        cumulative = Rectangle(width=2.65, height=0.28, color="#54718B", fill_color=PANEL,
                               fill_opacity=1).move_to(RIGHT * 2.8 + DOWN * 1.45)
        dose = Rectangle(width=0.06, height=0.20, stroke_width=0,
                         fill_color=MINT, fill_opacity=1).align_to(cumulative, LEFT).shift(RIGHT * 0.04)
        dose_text = label("dosis acumulada", 16, MUTED).next_to(cumulative, DOWN, buff=0.10)
        self.play(FadeIn(bag), Create(tube), FadeIn(patient), FadeIn(cumulative), FadeIn(dose), FadeIn(dose_text),
                  run_time=0.8)
        for _ in range(4):
            d = Dot(color=AMBER, radius=0.08).move_to(tube.get_top())
            self.add(d)
            self.play(MoveAlongPath(d, Line(tube.get_top(), tube.get_bottom())),
                      dose.animate.stretch_to_fit_width(dose.width + 0.42).align_to(cumulative, LEFT)
                          .shift(RIGHT * 0.04), run_time=0.45, rate_func=linear)
            self.remove(d)
        self.play(Transform(dose_text, label("r(t) → dosis", 16, MUTED).move_to(dose_text)), run_time=0.3)

        # Población: eventos opuestos alteran la cuenta neta.
        self.play(FadeOut(bag), FadeOut(tube), FadeOut(patient), FadeOut(cumulative), FadeOut(dose),
                  FadeOut(dose_text), run_time=0.5)
        community = VGroup()
        for x, y in [(-1.1, 0.1), (-0.5, 0.35), (0.1, 0.05), (0.7, 0.4), (1.3, 0.1)]:
            head = Circle(radius=0.17, color=CYAN, fill_color=CYAN, fill_opacity=0.9)
            body = Arc(radius=0.28, start_angle=0, angle=PI, color=CYAN, stroke_width=4)
            body.next_to(head, DOWN, buff=0.02)
            community.add(VGroup(head, body).move_to([x, y, 0]))
        people_count = label("N₀", 34, WHITE, weight=BOLD).move_to(DOWN * 1.35)
        births = label("+ nacimientos", 18, MINT).move_to(LEFT * 3.1 + UP * 1.1)
        deaths = label("− muertes", 18, RED).move_to(RIGHT * 3.1 + UP * 1.1)
        self.play(FadeIn(community, lag_ratio=0.1), FadeIn(people_count), FadeIn(births), FadeIn(deaths), run_time=0.8)
        newborn = community[0].copy().scale(0.55).move_to(LEFT * 3.05 + UP * 0.20)
        departing = community[-1]
        self.play(FadeIn(newborn, shift=0.2 * DOWN), FadeOut(departing, shift=0.35 * RIGHT),
                  Transform(people_count, label("N₀ + ΔN", 34, MINT, weight=BOLD).move_to(people_count)),
                  run_time=1.25)
        self.end_on_voice(voice_duration)


class EjemploColab12(NarratedScene):
    scene_number = 6

    def construct(self):
        voice_duration = self.start_voice()
        axes = Axes(x_range=[-1, 2, 1], y_range=[0, 6, 1], x_length=9.4, y_length=4.9,
                    axis_config={"color": "#54718B", "stroke_width": 2, "include_tip": True}, tips=True)
        axes.shift(DOWN * 0.28 + LEFT * 0.25)
        f = lambda x: x * x + 1
        graph = axes.plot(f, x_range=[-1, 2], color=CYAN, stroke_width=4.5)
        self.play(Create(axes), Create(graph), run_time=1.25)
        title = Text("f(x) = x² + 1,   [−1, 2]", color=WHITE, font_size=30)
        title.to_edge(UP, buff=0.35)
        self.play(Write(title), run_time=0.55)

        dx = 0.5
        left_rects = rectangles(axes, f, -1, 2, 6, "left", AMBER, 0.48, 1.55)
        left_samples = VGroup(*[
            Dot(axes.c2p(-1 + i * dx, f(-1 + i * dx)), color=AMBER, radius=0.075)
            for i in range(6)
        ])
        delta = DoubleArrow(axes.c2p(-1, 0.2), axes.c2p(-0.5, 0.2), color=AMBER, buff=0,
                            stroke_width=2, tip_length=0.11)
        delta_text = Text("Δx = 0.5", color=AMBER, font_size=25).next_to(delta, DOWN, buff=0.07)
        self.play(LaggedStart(*[FadeIn(r) for r in left_rects], lag_ratio=0.14), run_time=1.1)
        self.play(LaggedStart(*[GrowFromCenter(dot) for dot in left_samples], lag_ratio=0.18), run_time=1.25)
        self.play(Create(delta), FadeIn(delta_text), run_time=0.55)
        left_value = Text("L₆ = 5.375", color=AMBER, font_size=34)
        left_value.to_edge(LEFT, buff=0.45).shift(UP * 2.20)
        self.play(Write(left_value), run_time=0.55)

        right_rects = rectangles(axes, f, -1, 2, 6, "right", RED, 0.42, 1.4)
        self.play(FadeOut(left_rects), FadeOut(left_samples), FadeIn(right_rects, lag_ratio=0.14), run_time=1.05)
        right_samples = VGroup(*[
            Dot(axes.c2p(-1 + i * dx, f(-1 + i * dx)), color=RED, radius=0.075)
            for i in range(1, 7)
        ])
        self.play(LaggedStart(*[GrowFromCenter(dot) for dot in right_samples], lag_ratio=0.18), run_time=1.25)
        right_value = Text("R₆ = 6.875", color=RED, font_size=34)
        right_value.to_edge(RIGHT, buff=0.45).shift(UP * 2.20)
        self.play(Write(right_value), run_time=0.55)

        exact = Text("∫ de −1 a 2 (x² + 1) dx = 6", color=WHITE, font_size=31)
        exact.to_edge(DOWN, buff=0.30)
        self.play(Write(exact), run_time=0.75)

        # Mostrar simultáneamente los dos métodos sin confundir sus alturas.
        left_ghost = rectangles(axes, f, -1, 2, 6, "left", AMBER, 0.16, 1.0)
        right_ghost = rectangles(axes, f, -1, 2, 6, "right", RED, 0.14, 0.9)
        self.play(FadeIn(left_ghost), FadeIn(right_ghost), run_time=0.8)
        self.play(Indicate(exact, color=CYAN, scale_factor=1.07), run_time=0.6)
        self.end_on_voice(voice_duration)


class Precision(NarratedScene):
    scene_number = 7

    def construct(self):
        voice_duration = self.start_voice()
        title = label("¿CUÁNTOS INTERVALOS BASTAN?", 23, MUTED, weight=SEMIBOLD)
        title.to_edge(UP, buff=0.4)
        self.play(FadeIn(title), run_time=0.45)
        axes = Axes(x_range=[0, 6, 1], y_range=[0, 80, 20], x_length=7.2, y_length=3.9,
                    axis_config={"color": "#54718B", "stroke_width": 1.8, "include_tip": True}, tips=True)
        axes.shift(LEFT * 2.25 + DOWN * 0.35)
        graph = axes.plot(curve_power, x_range=[0, 6], color=CYAN, stroke_width=4)
        self.play(Create(axes), Create(graph), run_time=1.0)
        exact = label("EXACTA   354.6 kWh", 19, WHITE, weight=SEMIBOLD)
        exact.move_to(RIGHT * 4.35 + UP * 2.05)
        left_num = label("338.9", 19, AMBER, weight=BOLD).move_to(RIGHT * 3.15 + UP * 0.75)
        right_num = label("368.9", 19, RED, weight=BOLD).move_to(RIGHT * 5.2 + UP * 0.75)
        self.play(FadeIn(exact), FadeIn(left_num), FadeIn(right_num), run_time=0.6)

        left_marks, right_marks = VGroup(), VGroup()
        prev_fine = VGroup()
        for n in [6, 12, 24, 26]:
            fine = rectangles(axes, curve_power, 0, 6, n, "left", AMBER, 0.18, 0.7)
            right_fine = rectangles(axes, curve_power, 0, 6, n, "right", RED, 0.13, 0.65)
            self.play(FadeOut(prev_fine), FadeIn(fine, lag_ratio=0.015), FadeIn(right_fine, lag_ratio=0.015),
                      run_time=0.75)
            prev_fine = VGroup(fine, right_fine)
            dx = 6 / n
            lv = dx * sum(curve_power(i * dx) for i in range(n))
            rv = dx * sum(curve_power((i + 1) * dx) for i in range(n))
            left_num_new = label(f"{lv:.1f}", 19, AMBER, weight=BOLD).move_to(left_num)
            right_num_new = label(f"{rv:.1f}", 19, RED, weight=BOLD).move_to(right_num)
            self.play(Transform(left_num, left_num_new), Transform(right_num, right_num_new), run_time=0.45)

        accuracy = Text("n = 26  ⇒  error relativo < 1%", color=MINT, font_size=27)
        accuracy.move_to(RIGHT * 3.65 + DOWN * 0.72)
        cost = label("más lecturas  ↔  más cálculo", 17, MUTED).next_to(accuracy, DOWN, buff=0.20)
        self.play(Write(accuracy), FadeIn(cost), run_time=0.8)
        self.play(Indicate(accuracy, color=MINT, scale_factor=1.05), run_time=0.6)
        self.end_on_voice(voice_duration)


class CierreLaboratorio(NarratedScene):
    scene_number = 8

    def construct(self):
        voice_duration = self.start_voice()
        title = label("TRES IDEAS PARA EL LABORATORIO", 22, MUTED, weight=SEMIBOLD)
        title.to_edge(UP, buff=0.4)
        self.play(FadeIn(title), run_time=0.5)

        # Cierre como montaje: vuelven los objetos y sus transformaciones, no una lámina de resumen.
        meter = Circle(radius=0.52, color=CYAN, stroke_width=4).move_to(LEFT * 4.6 + UP * 0.75)
        meter_center = Dot(meter.get_center(), color=WHITE, radius=0.05)
        needle = Line(meter.get_center(), meter.get_center() + UP * 0.37, color=AMBER, stroke_width=3)
        energy = Rectangle(width=0.9, height=1.5, color="#54718B", fill_color=PANEL, fill_opacity=1)
        energy.move_to(LEFT * 3.3 + UP * 0.60)
        energy_fill = Rectangle(width=0.67, height=0.8, stroke_width=0,
                                fill_color=MINT, fill_opacity=0.8).move_to(energy.get_center() + DOWN * 0.25)
        rate_to_total = Arrow(meter.get_right(), energy.get_left(), color=CYAN, stroke_width=3, buff=0.1)
        idea1 = label("la integral acumula una tasa", 22, WHITE).move_to(RIGHT * 1.25 + UP * 0.74)
        self.play(Create(meter), FadeIn(meter_center), Create(needle), FadeIn(energy), FadeIn(energy_fill),
                  GrowArrow(rate_to_total), FadeIn(idea1), run_time=1.0)
        self.play(Rotate(needle, angle=0.7, about_point=meter.get_center()),
                  energy_fill.animate.stretch_to_fit_height(1.0).move_to(energy.get_center() + DOWN * 0.15),
                  run_time=0.8)

        tank = RoundedRectangle(width=1.05, height=1.75, corner_radius=0.1, color="#6B91A8",
                                fill_color="#0C1B2B", fill_opacity=0.4).move_to(LEFT * 4.0 + DOWN * 1.50)
        tank_water = Rectangle(width=0.78, height=0.48, stroke_width=0,
                               fill_color=CYAN, fill_opacity=0.7).move_to(tank.get_center() + DOWN * 0.46)
        initial = label("V₀", 18, AMBER, weight=BOLD).next_to(tank, LEFT, buff=0.12)
        idea2 = label("el punto de partida también cuenta", 22, WHITE).move_to(RIGHT * 1.25 + DOWN * 1.35)
        self.play(FadeOut(meter), FadeOut(meter_center), FadeOut(needle), FadeOut(energy), FadeOut(energy_fill),
                  FadeOut(rate_to_total), FadeOut(idea1), FadeIn(tank), FadeIn(tank_water), FadeIn(initial),
                  FadeIn(idea2), run_time=0.9)
        self.play(tank_water.animate.stretch_to_fit_height(1.00).move_to(tank.get_center() + DOWN * 0.20),
                  run_time=0.8)

        axes = Axes(x_range=[0, 6, 1], y_range=[0, 8, 2], x_length=5.0, y_length=2.4,
                    axis_config={"color": "#54718B", "stroke_width": 1.6, "include_tip": True})
        axes.shift(RIGHT * 0.45 + UP * 0.12)
        f = lambda x: 2.2 + 0.26 * x + 0.10 * x * (6 - x)
        graph = axes.plot(f, x_range=[0, 6], color=CYAN, stroke_width=3.4)
        six = rectangles(axes, f, 0, 6, 6, "left", AMBER, 0.38, 0.8)
        more = rectangles(axes, f, 0, 6, 24, "left", MINT, 0.12, 0.5)
        idea3 = label("n decide la aproximación", 20, WHITE).next_to(axes, DOWN, buff=0.18)
        self.play(FadeOut(tank), FadeOut(tank_water), FadeOut(initial), FadeOut(idea2),
                  Create(axes), Create(graph), FadeIn(six, lag_ratio=0.08), FadeIn(idea3), run_time=1.05)
        density = label("n = 6", 19, AMBER, weight=SEMIBOLD).move_to(RIGHT * 4.6 + UP * 1.48)
        self.play(FadeIn(density), run_time=0.35)
        self.play(FadeIn(more, lag_ratio=0.02),
                  Transform(density, label("n = 26", 19, AMBER, weight=SEMIBOLD).move_to(density)),
                  run_time=1.25)
        prompt = label("Prueba el simulador · después verifica en Colab 12", 20, AMBER, weight=SEMIBOLD)
        prompt.to_edge(DOWN, buff=0.32)
        self.play(FadeIn(prompt, shift=0.12 * UP), run_time=0.65)
        marker = Dot(color=WHITE, radius=0.07).move_to(graph.get_start())
        self.add(marker)
        self.play(MoveAlongPath(marker, graph.copy()), run_time=1.35, rate_func=linear)
        self.end_on_voice(voice_duration)
