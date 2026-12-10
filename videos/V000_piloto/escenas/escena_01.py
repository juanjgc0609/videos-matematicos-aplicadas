from manim import *
import numpy as np
from pathlib import Path


class HookRedBritanica(Scene):
    """Hook narrativo esquemático del evento eléctrico británico de 2019."""

    def construct(self):
        self.camera.background_color = "#08111F"
        project_root = Path(__file__).resolve().parents[3]
        narration = project_root / "media" / "audio" / "V000_Andres" / "escena_01.wav"
        self.add_sound(str(narration))
        cyan = "#54D6E8"
        amber = "#FFC857"
        red = "#FF5A68"
        muted = "#8EA3B7"

        heading = Text(
            "GRAN BRETAÑA  ·  9 AGOSTO 2019",
            font_size=25,
            color=WHITE,
            weight=MEDIUM,
        ).to_edge(UP, buff=0.38)
        subheading = Text(
            "esquema visual; no representa la cronología a escala",
            font_size=15,
            color=muted,
        ).next_to(heading, DOWN, buff=0.1)
        self.play(FadeIn(heading, shift=0.15 * DOWN), FadeIn(subheading), run_time=0.8)

        # Topología abstracta: no es un mapa geográfico ni una reconstrucción de red.
        points = {
            "west": LEFT * 5.5 + DOWN * 0.05,
            "north": LEFT * 2.7 + UP * 1.55,
            "center": ORIGIN + UP * 0.15,
            "east": RIGHT * 2.65 + UP * 0.95,
            "south": RIGHT * 4.8 + DOWN * 0.9,
            "coast": RIGHT * 5.6 + UP * 0.5,
            "hub": LEFT * 0.35 + DOWN * 0.7,
            "load": RIGHT * 2.1 + DOWN * 1.55,
        }
        edges = [
            ("west", "north"), ("north", "center"), ("center", "east"),
            ("east", "coast"), ("center", "hub"), ("hub", "south"),
            ("south", "east"), ("hub", "load"), ("load", "south"),
        ]
        lines = VGroup(*[
            Line(points[a], points[b], color="#28445B", stroke_width=5)
            for a, b in edges
        ])
        self.play(Create(lines), run_time=1.25)

        nodes = VGroup(*[
            Circle(radius=0.12, color=cyan, stroke_width=3, fill_color="#102A3D", fill_opacity=1)
            .move_to(points[name])
            for name in points
        ])
        self.play(LaggedStart(*[FadeIn(n, scale=0.5) for n in nodes], lag_ratio=0.07), run_time=0.7)
        self.wait(1.3)

        # Tres turbinas pequeñas para representar generación eólica conectada.
        wind_group = VGroup()
        for x in [-5.15, -4.45, -3.75]:
            base = np.array([x, 1.0, 0.0])
            hub = base + UP * 0.82
            wind_group.add(Line(base, hub, color=WHITE, stroke_width=3))
            wind_group.add(Dot(hub, radius=0.055, color=amber))
            for angle in [PI / 2, PI / 2 + 2 * PI / 3, PI / 2 + 4 * PI / 3]:
                tip = hub + 0.34 * np.array([np.cos(angle), np.sin(angle), 0.0])
                wind_group.add(Line(hub, tip, color=amber, stroke_width=3))
        wind_label = Text("HORNSEA · EÓLICA", font_size=15, color=muted).next_to(
            wind_group, DOWN, buff=0.08
        )
        self.play(FadeIn(wind_group), FadeIn(wind_label), run_time=0.65)
        self.wait(0.65)

        station = VGroup(
            Polygon(
                RIGHT * 0.0 + DOWN * 0.0,
                RIGHT * 0.65 + DOWN * 0.0,
                RIGHT * 0.52 + UP * 0.6,
                RIGHT * 0.13 + UP * 0.6,
                color="#C6D2DF",
                fill_color="#172B3B",
                fill_opacity=1,
                stroke_width=2,
            ),
            Rectangle(width=0.11, height=0.48, color=red, fill_color=red, fill_opacity=0.8)
                .move_to(RIGHT * 0.22 + UP * 0.83),
            Rectangle(width=0.11, height=0.58, color=red, fill_color=red, fill_opacity=0.8)
                .move_to(RIGHT * 0.45 + UP * 0.88),
        ).move_to(points["east"] + RIGHT * 0.3 + UP * 0.55)
        station_label = Text("LITTLE BARFORD · GAS", font_size=13, color=muted).next_to(station, DOWN, buff=0.08)
        self.play(FadeIn(station, shift=0.15 * UP), FadeIn(station_label), run_time=0.55)

        # Pulsos luminosos recorren las líneas para sugerir transferencia de energía.
        pulse_path = VMobject().set_points_as_corners([
            points["north"], points["center"], points["east"], points["south"]
        ])
        pulse = Dot(points["north"], radius=0.085, color=amber)
        self.add(pulse)
        self.play(MoveAlongPath(pulse, pulse_path), run_time=1.55, rate_func=linear)
        self.wait(1.85)

        # Destello del rayo y perturbación de la línea: la secuencia es narrativa, no a escala.
        strike = points["north"] + RIGHT * 1.25 + UP * 0.3
        bolt = VMobject(color=amber, stroke_width=7).set_points_as_corners([
            strike + UP * 0.6,
            strike + RIGHT * 0.24 + UP * 0.18,
            strike + RIGHT * 0.02 + UP * 0.18,
            strike + RIGHT * 0.34 + DOWN * 0.38,
            strike + RIGHT * 0.08 + DOWN * 0.1,
            strike + RIGHT * 0.12 + DOWN * 0.1,
        ])
        bolt_glow = bolt.copy().set_stroke(color=amber, width=18, opacity=0.16)
        self.play(FadeIn(bolt_glow), ShowPassingFlash(bolt.copy(), time_width=0.65), run_time=0.75)
        self.play(Indicate(lines[1], color=red, scale_factor=1.04), run_time=0.45)
        self.wait(0.5)

        # Medidor digital: los valores narran el descenso, sin fingir una escala temporal exacta.
        meter = RoundedRectangle(
            width=2.55, height=1.05, corner_radius=0.14,
            stroke_color="#54718B", fill_color="#0D1B2B", fill_opacity=1,
        ).to_corner(UR, buff=0.55).shift(DOWN * 0.65)
        meter_title = Text("FRECUENCIA", font_size=15, color=muted).next_to(meter, UP, buff=0.08)
        readout = Text("50.0 Hz", font_size=31, color=cyan, weight=BOLD).move_to(meter)
        self.play(FadeIn(meter), FadeIn(meter_title), Write(readout), run_time=0.65)
        self.wait(1.2)

        relay = RoundedRectangle(
            width=2.9, height=1.25, corner_radius=0.12,
            stroke_color=cyan, fill_color="#102537", fill_opacity=1,
        ).to_corner(DR, buff=0.55).shift(UP * 0.55)
        relay_name = Text("RELÉ RoCoF", font_size=21, color=WHITE, weight=BOLD).move_to(
            relay.get_top() + DOWN * 0.31
        )
        relay_math = MathTex(r"\frac{\Delta f}{\Delta t}", color=cyan, font_size=28).move_to(
            relay.get_center() + DOWN * 0.12
        )
        self.play(FadeIn(relay, scale=0.92), Write(relay_name), Write(relay_math), run_time=0.7)

        # La lectura discreta en pantalla conecta la historia con la idea matemática.
        sample_a = Dot(points["center"] + DOWN * 1.25 + LEFT * 0.55, color=cyan, radius=0.075)
        sample_b = Dot(points["center"] + DOWN * 1.65 + RIGHT * 0.65, color=red, radius=0.075)
        sample_line = Line(sample_a, sample_b, color=WHITE, stroke_width=3)
        sample_label = MathTex(r"\frac{f_k-f_{k-1}}{\Delta t}", color=WHITE, font_size=27)
        sample_label.move_to(points["center"] + DOWN * 2.1)
        self.play(Transform(readout, Text("49.1 Hz", font_size=31, color=amber, weight=BOLD).move_to(meter)), run_time=0.5)
        self.wait(1.0)
        self.play(FadeIn(sample_a, scale=0.5), FadeIn(sample_b, scale=0.5), Create(sample_line), Write(sample_label), run_time=0.7)
        self.play(Indicate(relay, color=red, scale_factor=1.05), run_time=0.45)
        self.wait(1.55)

        # Las fuentes de transmisión que se perdieron y la generación distribuida
        # se muestran como elementos distintos para no mezclar las dos magnitudes.
        homes = VGroup()
        for x in [-5.15, -4.35, -3.55]:
            y = -1.35
            body = Rectangle(
                width=0.48, height=0.38, color="#C6D2DF",
                fill_color="#173044", fill_opacity=1, stroke_width=2,
            ).move_to([x, y, 0])
            roof = Polygon(
                [x - 0.31, y + 0.14, 0], [x, y + 0.42, 0], [x + 0.31, y + 0.14, 0],
                color=amber, fill_color="#26394A", fill_opacity=1, stroke_width=2,
            )
            panel = Rectangle(
                width=0.19, height=0.09, color=cyan,
                fill_color=cyan, fill_opacity=0.55, stroke_width=1,
            ).move_to([x + 0.045, y + 0.215, 0])
            homes.add(VGroup(body, roof, panel))
        homes_label = Text("GENERACIÓN DISTRIBUIDA", font_size=13, color=muted).next_to(
            homes, DOWN, buff=0.08
        )
        self.play(
            FadeOut(wind_group), FadeOut(wind_label), FadeOut(station), FadeOut(station_label),
            run_time=0.55,
        )
        self.play(FadeIn(homes, shift=0.12 * UP), FadeIn(homes_label), run_time=0.55)

        # Etiqueta de estimación, separada del dato de demanda desconectada.
        embedded_label = VGroup(
            Text("GENERACIÓN DISTRIBUIDA", font_size=13, color=muted),
            Text("≈ 350 MW · estimación RoCoF", font_size=18, color=red, weight=BOLD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.07).next_to(homes_label, DOWN, buff=0.12).align_to(homes_label, LEFT)
        self.play(FadeOut(pulse), FadeOut(homes), FadeOut(homes_label), run_time=0.45)
        self.play(FadeIn(embedded_label, shift=0.12 * UP), run_time=0.55)
        self.play(Transform(readout, Text("48.8 Hz", font_size=31, color=red, weight=BOLD).move_to(meter)), run_time=0.5)
        self.wait(1.2)

        question = Text("¿Qué mide realmente el relé?", font_size=33, color=WHITE, weight=MEDIUM)
        question.to_edge(DOWN, buff=0.35)
        self.play(FadeIn(question, shift=0.15 * UP), run_time=0.7)
        self.wait(5.7)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.35)
