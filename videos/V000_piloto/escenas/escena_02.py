"""Identidad del curso: la red se transforma en una señal y una pendiente."""

from pathlib import Path

import numpy as np
from manim import *


class IdentidadCurso(Scene):
    def construct(self):
        self.camera.background_color = "#08111F"
        root = Path(__file__).resolve().parents[3]
        audio_dir = root / "media" / "audio" / "V000_Andres"
        self.add_sound(str(audio_dir / "cortinilla_original.wav"))
        self.add_sound(str(audio_dir / "escena_02.wav"), time_offset=2.0)

        cyan = "#54D6E8"
        amber = "#FFC857"
        muted = "#8EA3B7"

        # La red eléctrica del hook se abstrae hasta convertirse en una señal.
        network = VGroup()
        nodes = [
            LEFT * 5 + UP * 1.1, LEFT * 3.7 + DOWN * 0.2,
            LEFT * 2.5 + UP * 0.75, LEFT * 1.1 + DOWN * 0.6,
        ]
        for a, b in zip(nodes, nodes[1:]):
            network.add(Line(a, b, color="#31536B", stroke_width=5))
        for point in nodes:
            network.add(Dot(point, radius=0.09, color=cyan))
        self.play(Create(network), run_time=0.8)

        # Curva suave que emerge de la línea de transmisión.
        graph_axes = Axes(
            x_range=[-3.7, 3.7, 1], y_range=[-1.4, 1.4, 1],
            x_length=7.5, y_length=2.8,
            axis_config={"color": "#54718B", "stroke_width": 2, "include_ticks": False},
        ).shift(DOWN * 0.15 + RIGHT * 0.2)
        signal = graph_axes.plot(lambda x: 0.62 * np.sin(0.72 * x) + 0.08 * x,
                                 x_range=[-3.6, 3.6], color=cyan, stroke_width=4)
        self.play(Transform(network, signal), run_time=1.0)

        # Título y unidad aparecen como parte del movimiento, no en una placa fija.
        unit = Text("UNIDAD 1", font_size=25, color=amber, weight=BOLD)
        course = Text("Matemáticas Aplicadas", font_size=39, color=WHITE, weight=MEDIUM)
        title = VGroup(unit, course).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        title.to_corner(UL, buff=0.7)
        self.play(FadeIn(unit, shift=0.15 * UP), run_time=0.4)
        self.play(Write(course), run_time=0.9)

        # Dos muestras generan una secante móvil; al acercarse, converge a la tangente.
        axes = graph_axes
        f = lambda x: 0.62 * np.sin(0.72 * x) + 0.08 * x
        x0 = 0.15
        h = ValueTracker(2.7)
        left_dot = always_redraw(lambda: Dot(
            axes.c2p(x0, f(x0)), radius=0.075, color=amber
        ))
        right_dot = always_redraw(lambda: Dot(
            axes.c2p(x0 + h.get_value(), f(x0 + h.get_value())), radius=0.075, color=amber
        ))
        secant = always_redraw(lambda: Line(
            axes.c2p(x0, f(x0)),
            axes.c2p(x0 + h.get_value(), f(x0 + h.get_value())),
            color=amber, stroke_width=3,
        ))
        tangent = axes.plot(
            lambda x: f(x0) + (0.62 * 0.72 * np.cos(0.72 * x0) + 0.08) * (x - x0),
            x_range=[-1.2, 1.6], color=WHITE, stroke_width=2.5,
        )
        self.add(left_dot, right_dot, secant)
        slope_label = MathTex(r"\text{cambio}\,/\,\text{tiempo}", color=amber, font_size=28)
        slope_label.to_edge(DOWN, buff=0.55)
        self.play(FadeIn(slope_label, shift=0.1 * UP), run_time=0.45)
        self.play(h.animate.set_value(0.55), run_time=1.7, rate_func=smooth)
        self.play(Transform(secant, tangent.copy()), run_time=0.65)
        self.wait(1.0)

        # El título se integra brevemente con la señal y deja puente hacia la explicación.
        prompt = Text("Una idea del cálculo. Decisiones reales.", font_size=26, color=muted)
        prompt.to_edge(DOWN, buff=0.5)
        self.play(ReplacementTransform(slope_label, prompt), run_time=0.55)
        self.wait(5.1)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.35)
