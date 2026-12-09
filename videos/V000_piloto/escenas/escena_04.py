"""Montaje continuo de seis aplicaciones de la rapidez de cambio."""

from pathlib import Path

import numpy as np
from manim import *


class SeisAplicaciones(Scene):
    def construct(self):
        self.camera.background_color = "#08111F"
        root = Path(__file__).resolve().parents[3]
        self.add_sound(str(root / "media" / "audio" / "V000_Alex" / "escena_04.wav"))
        cyan, amber, red = "#54D6E8", "#FFC857", "#FF5A68"
        muted = "#8EA3B7"

        heading = Text("SEIS SISTEMAS · UNA MISMA PREGUNTA", font_size=22, color=muted)
        heading.to_edge(UP, buff=0.35)
        self.play(FadeIn(heading, shift=0.12 * DOWN), run_time=0.55)

        # A small amber particle carries the viewer's eye from one field to the next.
        token = Dot(LEFT * 5.9 + DOWN * 2.7, radius=0.075, color=amber)
        track = Line(LEFT * 5.9 + DOWN * 2.7, RIGHT * 5.9 + DOWN * 2.7,
                     color="#31536B", stroke_width=2)
        self.add(track, token)

        # 1. Energy meter: stored energy rises, while its derivative appears as power.
        label = Text("RED ELÉCTRICA", font_size=19, color=cyan, weight=BOLD).to_edge(LEFT, buff=0.65).shift(UP * 1.35)
        meter = RoundedRectangle(width=2.0, height=2.6, corner_radius=0.15,
                                 color="#54718B", fill_color="#102537", fill_opacity=1).shift(LEFT * 3.8)
        fill = Rectangle(width=1.35, height=0.12, color=cyan, fill_color=cyan,
                         fill_opacity=0.8, stroke_width=0).align_to(meter, DOWN).shift(UP * 0.22)
        energy = MathTex(r"E(t)", color=WHITE, font_size=35).move_to(meter.get_center() + UP * 0.5)
        power = MathTex(r"P=\frac{dE}{dt}", color=amber, font_size=34).next_to(meter, RIGHT, buff=0.65)
        self.play(FadeIn(label), FadeIn(meter), FadeIn(energy), GrowFromEdge(fill, DOWN),
                  Write(power), run_time=0.85)
        self.play(fill.animate.stretch_to_fit_height(1.55).align_to(meter, DOWN).shift(UP * 0.22),
                  token.animate.move_to(LEFT * 3.8 + DOWN * 2.7), run_time=3.2, rate_func=smooth)
        self.play(Indicate(power, color=amber), run_time=0.6)
        first = VGroup(label, meter, fill, energy, power)

        # 2. Capacitor: particles move as charge accumulates on the plates.
        label2 = Text("CIRCUITO", font_size=19, color=cyan, weight=BOLD).to_edge(LEFT, buff=0.65).shift(UP * 1.35)
        left_plate = Line(LEFT * 1.05 + UP * 1.2, LEFT * 1.05 + DOWN * 1.2, color=WHITE, stroke_width=7)
        right_plate = Line(RIGHT * 0.15 + UP * 1.2, RIGHT * 0.15 + DOWN * 1.2, color=WHITE, stroke_width=7)
        wire = VMobject(color="#54718B", stroke_width=4).set_points_as_corners([
            LEFT * 3.0 + UP * 1.9, LEFT * 1.05 + UP * 1.9, LEFT * 1.05 + UP * 1.2,
            RIGHT * 0.15 + UP * 1.2, RIGHT * 0.15 + UP * 1.9, RIGHT * 3.0 + UP * 1.9,
            RIGHT * 3.0 + DOWN * 1.9, LEFT * 3.0 + DOWN * 1.9, LEFT * 3.0 + UP * 1.9,
        ])
        battery = VGroup(Line(LEFT * 3.0 + UP * 0.25, LEFT * 3.0 + DOWN * 0.25,
                              color=amber, stroke_width=5),
                         Line(LEFT * 3.0 + UP * 0.58, LEFT * 3.0 + DOWN * 0.58,
                              color=amber, stroke_width=2))
        current = MathTex(r"i=\frac{dq}{dt}", color=amber, font_size=36).to_edge(RIGHT, buff=0.7)
        charge_dots = VGroup(*[
            Dot(LEFT * 1.05 + UP * y, radius=0.07, color=cyan)
            for y in [-0.8, -0.25, 0.3, 0.85]
        ])
        self.play(FadeOut(first), FadeIn(label2), Create(wire), Create(left_plate), Create(right_plate),
                  FadeIn(battery), Write(current), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in charge_dots], lag_ratio=0.18),
                  token.animate.move_to(LEFT * 1.0 + DOWN * 2.7), run_time=2.8)
        self.play(Indicate(current, color=cyan), run_time=0.65)
        second = VGroup(label2, wire, left_plate, right_plate, battery, current, charge_dots)

        # 3. Control: the drone corrects its path as a measured error changes.
        label3 = Text("CONTROL", font_size=19, color=cyan, weight=BOLD).to_edge(LEFT, buff=0.65).shift(UP * 1.35)
        route = VMobject(color=muted, stroke_width=2).set_points_as_corners([
            LEFT * 4.8 + DOWN * 0.4, LEFT * 1.7 + DOWN * 0.4, RIGHT * 1.3 + UP * 0.3,
            RIGHT * 4.7 + UP * 0.3,
        ]).set_opacity(0.6)
        drone = VGroup(
            RoundedRectangle(width=0.9, height=0.3, corner_radius=0.1,
                             color=WHITE, fill_color="#183149", fill_opacity=1),
            Line(LEFT * 0.75 + UP * 0.2, LEFT * 0.75 + DOWN * 0.2, color=amber, stroke_width=4),
            Line(RIGHT * 0.75 + UP * 0.2, RIGHT * 0.75 + DOWN * 0.2, color=amber, stroke_width=4),
            Dot(ORIGIN, radius=0.07, color=cyan),
        ).move_to(LEFT * 4.8 + DOWN * 0.4)
        error_arrow = always_redraw(lambda: Arrow(
            drone.get_center(), drone.get_center() + RIGHT * 0.0 + UP * 0.7,
            color=red, buff=0.15, stroke_width=3, max_tip_length_to_length_ratio=0.2,
        ))
        control_eq = MathTex(r"\text{corrección}\sim\frac{d(\text{error})}{dt}",
                             color=amber, font_size=28).to_edge(DOWN, buff=0.85)
        self.play(FadeOut(second), FadeIn(label3), Create(route), FadeIn(drone), Write(control_eq), run_time=0.8)
        self.add(error_arrow)
        self.play(drone.animate.move_to(LEFT * 1.7 + DOWN * 0.4 + UP * 0.45),
                  token.animate.move_to(RIGHT * 1.0 + DOWN * 2.7), run_time=1.9, rate_func=smooth)
        self.play(drone.animate.move_to(RIGHT * 1.3 + UP * 0.3), run_time=1.5, rate_func=smooth)
        self.play(Indicate(control_eq, color=amber), run_time=0.65)
        third = VGroup(label3, route, drone, error_arrow, control_eq)

        # 4. Mechanics: position ghosts become a velocity arrow and then acceleration.
        label4 = Text("MECÁNICA", font_size=19, color=cyan, weight=BOLD).to_edge(LEFT, buff=0.65).shift(UP * 1.35)
        floor = Line(LEFT * 5.1 + DOWN * 1.4, RIGHT * 4.8 + DOWN * 1.4,
                    color="#54718B", stroke_width=3)
        ball = Dot(LEFT * 4.5 + DOWN * 1.1, radius=0.23, color=amber)
        ghosts = VGroup(*[
            Dot(LEFT * x + DOWN * 1.1, radius=0.10, color=cyan).set_opacity(0.55)
            for x in [3.7, 2.8, 1.7]
        ])
        positions = VGroup(*[
            DashedLine(LEFT * x + DOWN * 1.0, LEFT * x + UP * 0.8,
                       dash_length=0.08, color=muted, stroke_width=2)
            for x in [4.5, 3.7, 2.8, 1.7]
        ])
        velocity = Arrow(ball.get_center(), ball.get_center() + RIGHT * 1.25,
                         color=cyan, buff=0.24, stroke_width=4)
        mech_eq = MathTex(r"x(t)\ \xrightarrow{d/dt}\ v(t)\ \xrightarrow{d/dt}\ a(t)",
                          color=WHITE, font_size=30).to_edge(UP, buff=1.0)
        self.play(FadeOut(third), FadeIn(label4), Create(floor), FadeIn(ball),
                  FadeIn(ghosts), Create(positions), Write(mech_eq), run_time=0.85)
        self.play(ball.animate.move_to(RIGHT * 2.2 + DOWN * 1.1),
                  ghosts.animate.shift(RIGHT * 1.0), token.animate.move_to(RIGHT * 3.0 + DOWN * 2.7),
                  run_time=2.8, rate_func=linear)
        self.play(GrowArrow(velocity), Indicate(mech_eq), run_time=0.7)
        fourth = VGroup(label4, floor, ball, ghosts, positions, mech_eq, velocity)

        # 5. Chemistry: particles react while concentration falls.
        label5 = Text("QUÍMICA", font_size=19, color=cyan, weight=BOLD).to_edge(LEFT, buff=0.65).shift(UP * 1.35)
        vessel = VGroup(
            Line(LEFT * 2.8 + UP * 1.8, LEFT * 2.8 + DOWN * 1.8, color=WHITE, stroke_width=4),
            Line(RIGHT * 0.2 + UP * 1.8, RIGHT * 0.2 + DOWN * 1.8, color=WHITE, stroke_width=4),
            ArcBetweenPoints(LEFT * 2.8 + DOWN * 1.8, RIGHT * 0.2 + DOWN * 1.8,
                             angle=-PI, color=WHITE, stroke_width=4),
        )
        fluid = Rectangle(width=2.25, height=2.0, color=cyan, fill_color=cyan,
                          fill_opacity=0.12, stroke_width=0).move_to(LEFT * 1.3 + DOWN * 0.65)
        particles = VGroup(*[
            Dot([x, y, 0], radius=0.09, color=amber if i % 2 == 0 else cyan)
            for i, (x, y) in enumerate([
                (-2.4, 0.5), (-1.7, 0.9), (-0.9, 0.2), (-2.2, -0.2),
                (-1.1, -0.7), (-0.5, 0.7), (-1.8, -1.1), (-0.7, -0.9),
            ])
        ])
        conc_label = MathTex(r"-\frac{dC}{dt}", color=amber, font_size=37).to_edge(RIGHT, buff=0.9)
        concentration = Rectangle(width=0.55, height=2.7, color="#54718B", fill_color="#102537",
                                  fill_opacity=1).next_to(conc_label, DOWN, buff=0.35)
        conc_fill = Rectangle(width=0.35, height=2.35, color=amber, fill_color=amber,
                              fill_opacity=0.85, stroke_width=0).align_to(concentration, DOWN).shift(UP * 0.18)
        self.play(FadeOut(fourth), FadeIn(label5), Create(vessel), FadeIn(fluid), FadeIn(particles),
                  Write(conc_label), FadeIn(concentration), GrowFromEdge(conc_fill, DOWN), run_time=0.9)
        self.play(LaggedStart(*[FadeOut(p, scale=0.2) for p in particles[::2]], lag_ratio=0.15),
                  conc_fill.animate.stretch_to_fit_height(1.15).align_to(concentration, DOWN).shift(UP * 0.18),
                  token.animate.move_to(RIGHT * 4.6 + DOWN * 2.7), run_time=3.0)
        self.play(Indicate(conc_label, color=amber), run_time=0.65)
        fifth = VGroup(label5, vessel, fluid, particles, conc_label, concentration, conc_fill)

        # 6. Machine learning: a parameter follows the downhill direction of loss.
        label6 = Text("APRENDIZAJE AUTOMÁTICO", font_size=19, color=cyan, weight=BOLD).to_edge(LEFT, buff=0.65).shift(UP * 1.35)
        hill = Surface(
            lambda u, v: np.array([u, v, 0.45 * (u**2 + v**2)]),
            u_range=[-2.1, 2.1], v_range=[-1.35, 1.35],
            resolution=(16, 12), checkerboard_colors=["#15506B", "#103448"],
            fill_opacity=0.9, stroke_color="#54D6E8", stroke_width=0.35,
        ).scale(0.9).rotate(PI / 3.2, axis=RIGHT).shift(DOWN * 0.7)
        # The surface is a stylized relief; labels make the modeled quantity explicit.
        loss_label = MathTex(r"L(\theta)", color=WHITE, font_size=38).to_corner(UR, buff=0.75)
        ball2 = Dot3D(point=np.array([-1.6, -0.6, 1.6]), radius=0.14, color=amber)
        descent = Arrow3D(start=np.array([-1.3, -0.45, 1.45]), end=np.array([-0.25, -0.05, 0.45]),
                          color=amber, thickness=0.025, height=0.14, base_radius=0.03)
        grad = MathTex(r"-\nabla L", color=amber, font_size=35).next_to(loss_label, DOWN, buff=0.3)
        self.play(FadeOut(fifth), FadeIn(label6), FadeIn(hill), FadeIn(ball2), Write(loss_label), run_time=0.9)
        self.play(MoveAlongPath(token, Line(token.get_center(), RIGHT * 5.7 + DOWN * 2.7)),
                  FadeIn(descent), ball2.animate.move_to(np.array([-0.25, -0.05, 0.65])),
                  run_time=2.6, rate_func=smooth)
        self.play(Write(grad), run_time=0.6)
        self.wait(1.3)

        summary = Text("Distintos sistemas. La misma pregunta: ¿cuánto cambia?",
                       font_size=24, color=WHITE).to_edge(DOWN, buff=0.42)
        self.play(FadeIn(summary, shift=0.12 * UP), run_time=0.55)
        self.play(Indicate(summary, color=cyan, scale_factor=1.04), run_time=1.4)
        self.wait(4.5)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.35)
