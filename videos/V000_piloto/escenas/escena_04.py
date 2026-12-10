"""Seis demostraciones animadas de rapidez de cambio, sincronizadas por frase."""

import json
from pathlib import Path

import numpy as np
from manim import *


class SeisAplicaciones(Scene):
    def construct(self):
        self.camera.background_color = "#08111F"
        root = Path(__file__).resolve().parents[3]
        audio_root = root / "media" / "audio" / "V000_Andres"
        self.add_sound(str(audio_root / "escena_04.wav"))
        timing = json.loads((audio_root / "timing.json").read_text(encoding="utf-8"))
        scene_timing = next(s for s in timing["escenas"] if int(s["escena"]) == 4)
        parts = scene_timing["partes"]
        amber, cyan, red = "#FFC857", "#54D6E8", "#FF5A68"
        white, muted, panel = "#EAF2F8", "#8EA3B7", "#102537"

        def span(i):
            return float(parts[i]["duracion_s"]) + 0.30

        def title(text, number=None):
            prefix = f"{number:02d}  ·  " if number is not None else ""
            return Text(prefix + text, font_size=22, color=white, weight=BOLD).move_to(UP * 3.35)

        def begin(i, new_title, previous=None, *create):
            total = span(i)
            total_intro = min(0.8, total * 0.28)
            intro = total_intro
            if previous is not None:
                # Despeja primero la escena anterior: los dos títulos comparten
                # la misma franja superior y un fundido simultáneo los mezclaba.
                clear_time = min(0.24, intro * 0.30)
                self.play(FadeOut(previous, shift=0.08 * UP), run_time=clear_time)
                intro -= clear_time
            self.play(FadeIn(new_title, shift=0.1 * DOWN), *create, run_time=intro)
            return max(0.1, total - total_intro)

        # La frase de apertura revela que la misma operación vive en sistemas distintos.
        opening = title("SEIS SISTEMAS · UNA MISMA PREGUNTA")
        labels = ["energía", "carga", "error", "posición", "concentración", "pérdida"]
        symbols = [r"E(t)", r"q(t)", r"e(t)", r"x(t)", r"C(t)", r"L(\theta)"]
        xs = np.linspace(-5.3, 5.3, 6)
        rail = Line(LEFT * 5.3, RIGHT * 5.3, color="#31536B", stroke_width=3).shift(DOWN * 0.25)
        nodes = VGroup()
        for x, label, symbol in zip(xs, labels, symbols):
            ring = Circle(radius=0.39, color="#54718B", stroke_width=2).move_to([x, -0.25, 0])
            dot = Dot([x, -0.25, 0], radius=0.09, color=cyan)
            eq = MathTex(symbol, font_size=19, color=white).next_to(ring, UP, buff=0.12)
            name = Text(label, font_size=14, color=muted).next_to(ring, DOWN, buff=0.14)
            nodes.add(VGroup(ring, dot, eq, name))
        cursor = Dot(nodes[0][0].get_center(), radius=0.14, color=amber)
        opening_group = VGroup(opening, rail, nodes, cursor)
        remaining = begin(0, opening, None, Create(rail), LaggedStart(*[FadeIn(n) for n in nodes], lag_ratio=0.12))
        self.play(MoveAlongPath(cursor, Line(nodes[0][0].get_center(), nodes[-1][0].get_center())),
                  LaggedStart(*[Indicate(node[1], color=amber) for node in nodes], lag_ratio=0.12),
                  run_time=remaining, rate_func=linear)

        # 1. La energía acumulada sube; la inclinación de su traza da la potencia.
        power_title = title("RED ELÉCTRICA", 1)
        meter = RoundedRectangle(width=1.2, height=2.35, corner_radius=0.14,
                                 color="#54718B", fill_color=panel, fill_opacity=1).move_to(LEFT * 4.6 + DOWN * 0.25)
        meter_fill_value = ValueTracker(0.08)
        meter_fill = always_redraw(lambda: Rectangle(
            width=0.76, height=1.75 * meter_fill_value.get_value(), color=cyan,
            fill_color=cyan, fill_opacity=0.9, stroke_width=0,
        ).align_to(meter, DOWN).shift(UP * 0.16))
        meter_text = Text("kWh", font_size=16, color=muted).next_to(meter, DOWN, buff=0.13)
        energy_axes = Axes(x_range=[0, 5, 1], y_range=[0, 4, 1], x_length=4.8, y_length=2.7,
                           axis_config={"color": "#54718B", "include_ticks": False}, tips=False)
        energy_axes.move_to(RIGHT * 1.55 + DOWN * 0.35)
        energy_curve = energy_axes.plot(lambda t: 0.14 * t * t, x_range=[0, 5], color=cyan, stroke_width=4)
        energy_label = Text("energía acumulada  E(t)", font_size=16, color=muted).next_to(energy_axes, UP, buff=0.12)
        power_formula = MathTex(r"P=\frac{dE}{dt}", color=amber, font_size=31).move_to(UP * 1.82 + RIGHT * 1.55)
        t0, t1 = 2.0, ValueTracker(2.7)
        secant = always_redraw(lambda: Line(
            energy_axes.c2p(t0, 0.14 * t0 * t0),
            energy_axes.c2p(t1.get_value(), 0.14 * t1.get_value() ** 2),
            color=amber, stroke_width=5,
        ))
        energy_dot = always_redraw(lambda: Dot(
            energy_axes.c2p(t1.get_value(), 0.14 * t1.get_value() ** 2), radius=0.09, color=amber
        ))
        power_group = VGroup(power_title, meter, meter_fill, meter_text, energy_axes, energy_curve,
                             energy_label, power_formula, secant, energy_dot)
        remaining = begin(1, power_title, opening_group, Create(meter), FadeIn(meter_fill),
                          FadeIn(meter_text), Create(energy_axes), Create(energy_curve), FadeIn(energy_label),
                          Write(power_formula), Create(secant), FadeIn(energy_dot))
        self.play(meter_fill_value.animate.set_value(0.96), t1.animate.set_value(4.1),
                  Indicate(power_formula, color=amber), run_time=remaining, rate_func=smooth)

        # 2. La carga se acumula en el condensador mientras fluye corriente por el circuito.
        circuit_title = title("CIRCUITO · CARGA EN UN CONDENSADOR", 2)
        circuit = VMobject(color="#54718B", stroke_width=4).set_points_as_corners([
            LEFT * 4.4 + UP * 1.3, LEFT * 2.7 + UP * 1.3, LEFT * 2.7 + DOWN * 1.5,
            RIGHT * 2.7 + DOWN * 1.5, RIGHT * 2.7 + UP * 1.3, RIGHT * 0.45 + UP * 1.3,
        ])
        battery = VGroup(
            Line(LEFT * 4.4 + UP * 0.15, LEFT * 4.4 + DOWN * 0.15, color=amber, stroke_width=5),
            Line(LEFT * 4.4 + UP * 0.48, LEFT * 4.4 + DOWN * 0.48, color=amber, stroke_width=2),
        )
        plate1 = Line(LEFT * 0.15 + UP * 1.9, LEFT * 0.15 + DOWN * 1.9, color=white, stroke_width=8)
        plate2 = Line(RIGHT * 0.45 + UP * 1.9, RIGHT * 0.45 + DOWN * 1.9, color=white, stroke_width=8)
        charge_dots = VGroup(*[
            Dot([(-0.42 if i % 2 == 0 else 0.72), -1.35 + (i // 2) * 0.53, 0], radius=0.075,
                color=amber if i % 2 == 0 else cyan) for i in range(8)
        ])
        capacitor_label = Text("condensador", font_size=16, color=muted).next_to(plate2, RIGHT, buff=0.18)
        current_formula = MathTex(r"i=\frac{dq}{dt}", font_size=35, color=amber).move_to(DOWN * 2.65)
        electron = Dot(circuit.get_start(), radius=0.10, color=cyan)
        current_arrow = Arrow(LEFT * 3.7 + UP * 0.95, LEFT * 2.6 + UP * 0.95,
                              color=cyan, buff=0, stroke_width=4)
        circuit_group = VGroup(circuit_title, circuit, battery, plate1, plate2, charge_dots,
                               capacitor_label, current_formula, electron, current_arrow)
        remaining = begin(2, circuit_title, power_group, Create(circuit), FadeIn(battery),
                          Create(plate1), Create(plate2), FadeIn(capacitor_label), Write(current_formula),
                          GrowArrow(current_arrow))
        self.play(MoveAlongPath(electron, circuit.copy()), LaggedStart(*[FadeIn(d, scale=0.3) for d in charge_dots],
                                                                      lag_ratio=0.12),
                  Indicate(current_formula, color=amber), run_time=remaining, rate_func=linear)

        # 3. Una señal de error mueve el control y corrige la trayectoria del dron.
        control_title = title("CONTROL · CORREGIR EL RUMBO", 3)
        target_route = Line(LEFT * 5.0 + UP * 0.4, RIGHT * 5.0 + UP * 0.4,
                            color=muted, stroke_width=2).set_opacity(0.45)
        route = VMobject(color=cyan, stroke_width=4).set_points_smoothly([
            LEFT * 5.0 + DOWN * 0.8, LEFT * 2.8 + DOWN * 0.65,
            ORIGIN + UP * 0.15, RIGHT * 2.5 + UP * 0.25, RIGHT * 5.0 + UP * 0.4,
        ])
        drone = VGroup(
            Triangle(color=white, fill_color=panel, fill_opacity=1).scale(0.28).rotate(-PI / 2),
            Line(LEFT * 0.65, RIGHT * 0.65, color=amber, stroke_width=3),
            Line(LEFT * 0.4 + UP * 0.16, LEFT * 0.4 + DOWN * 0.16, color=amber, stroke_width=3),
            Line(RIGHT * 0.4 + UP * 0.16, RIGHT * 0.4 + DOWN * 0.16, color=amber, stroke_width=3),
        ).move_to(LEFT * 5.0 + DOWN * 0.8)
        target = Dot(LEFT * 5.0 + UP * 0.4, radius=0.08, color=white)
        error_arrow = always_redraw(lambda: DoubleArrow(
            target.get_center(), drone.get_center(), color=red, buff=0.12, stroke_width=3,
        ))
        error_axes = Axes(x_range=[0, 5, 1], y_range=[0, 2, 0.5], x_length=5.0, y_length=1.0,
                          axis_config={"color": "#54718B", "include_ticks": False}, tips=False).shift(DOWN * 2.3)
        error_curve = error_axes.plot(lambda t: 1.6 * np.exp(-0.65 * t), x_range=[0, 5],
                                      color=red, stroke_width=4)
        error_label = MathTex(r"e(t)\to0", color=red, font_size=27).next_to(error_axes, RIGHT, buff=0.18)
        control_group = VGroup(control_title, target_route, route, drone, target, error_arrow,
                               error_axes, error_curve, error_label)
        remaining = begin(3, control_title, circuit_group, Create(target_route), Create(route), FadeIn(drone),
                          FadeIn(target), Create(error_axes), Create(error_curve), FadeIn(error_label))
        self.add(error_arrow)
        path = VMobject().set_points_smoothly([
            LEFT * 5.0 + DOWN * 0.8, LEFT * 2.8 + DOWN * 0.65, ORIGIN + UP * 0.15,
            RIGHT * 2.5 + UP * 0.25, RIGHT * 5.0 + UP * 0.4,
        ])
        self.play(MoveAlongPath(drone, path), Indicate(error_curve, color=red),
                  run_time=remaining, rate_func=smooth)

        # 4. Una única aceleración deja trazas simultáneas de posición, velocidad y aceleración.
        mech_title = title("MECÁNICA · DERIVAR DOS VECES", 4)
        floor = Line(LEFT * 5.8 + DOWN * 1.45, LEFT * 0.4 + DOWN * 1.45,
                     color="#54718B", stroke_width=3)
        time = ValueTracker(0)
        ball = always_redraw(lambda: Dot(
            LEFT * 5.3 + RIGHT * (3.7 * (time.get_value() / 4) ** 2) + DOWN * 1.15,
            radius=0.22, color=amber,
        ))
        mech_axes, mech_curves, mech_dots, mech_labels = VGroup(), VGroup(), VGroup(), VGroup()
        funcs = [lambda t: 0.30 * t * t, lambda t: 0.60 * t, lambda t: 0.60]
        labels = ["posición  x(t)", "velocidad  v(t)", "aceleración  a(t)"]
        ymax = [5, 3, 1]
        centers_y = [1.9, 0.2, -1.5]
        for fn, name, top, cy in zip(funcs, labels, ymax, centers_y):
            ax = Axes(x_range=[0, 4, 1], y_range=[0, top, top / 2],
                      x_length=4.45, y_length=0.72,
                      axis_config={"color": "#54718B", "include_ticks": False, "stroke_width": 1.5},
                      tips=False).move_to(RIGHT * 2.15 + UP * cy)
            # La curva no se pre-dibuja: cada derivada aparecerá al mismo tiempo
            # que el punto correspondiente se desplaza por ella.
            curve = VMobject(color=cyan, stroke_width=4)
            dot = always_redraw(lambda ax=ax, fn=fn: Dot(
                ax.c2p(time.get_value(), fn(time.get_value())), radius=0.075, color=amber
            ))
            tag = Text(name, font_size=15, color=white, weight=BOLD).move_to(
                ax.get_left() + RIGHT * 1.02 + UP * 0.20
            )
            mech_axes.add(ax)
            mech_curves.add(curve)
            mech_dots.add(dot)
            mech_labels.add(tag)
        position_trail = TracedPath(lambda: mech_dots[0].get_center(), stroke_color=amber, stroke_width=3)
        velocity_trail = TracedPath(lambda: mech_dots[1].get_center(), stroke_color=amber, stroke_width=3)
        acceleration_trail = TracedPath(lambda: mech_dots[2].get_center(), stroke_color=amber, stroke_width=3)
        mech_group = VGroup(mech_title, floor, ball, mech_axes, mech_curves, mech_dots, mech_labels,
                            position_trail, velocity_trail, acceleration_trail)
        remaining = begin(4, mech_title, control_group, Create(floor), FadeIn(ball),
                          LaggedStart(*[Create(ax) for ax in mech_axes], lag_ratio=0.12),
                          FadeIn(mech_labels))
        self.add(*mech_dots, position_trail, velocity_trail, acceleration_trail)
        self.play(time.animate.set_value(4), run_time=remaining, rate_func=linear)

        # 5. En el reactor A y B chocan; aparecen productos mientras cae C_A(t).
        chem_title = title("REACTOR QUÍMICO · LA REACCIÓN CAMBIA", 5)
        vessel = VGroup(
            Line(LEFT * 4.6 + UP * 1.35, LEFT * 4.6 + DOWN * 1.25, color=white, stroke_width=4),
            Line(LEFT * 2.0 + UP * 1.35, LEFT * 2.0 + DOWN * 1.25, color=white, stroke_width=4),
            ArcBetweenPoints(LEFT * 4.6 + DOWN * 1.25, LEFT * 2.0 + DOWN * 1.25,
                             angle=-PI, color=white, stroke_width=4),
            Line(LEFT * 4.6 + UP * 1.35, LEFT * 2.0 + UP * 1.35, color="#54718B", stroke_width=3),
        )
        fill_level = ValueTracker(1.0)
        fluid = always_redraw(lambda: Rectangle(
            width=2.36, height=1.75 * fill_level.get_value(), color=cyan, fill_color=cyan,
            fill_opacity=0.13, stroke_width=0,
        ).move_to(LEFT * 3.3 + DOWN * (1.1 - 0.875 * fill_level.get_value())))
        molecule_a = VGroup(*[Dot([x, y, 0], radius=0.11, color=amber) for x, y in
                              [(-4.25, 0.55), (-3.55, 0.25), (-2.75, 0.65),
                               (-4.05, -0.25), (-3.3, -0.65), (-2.55, -0.35)]])
        molecule_b = VGroup(*[Dot([x, y, 0], radius=0.10, color=cyan) for x, y in
                              [(-3.9, 0.55), (-3.25, 0.25), (-2.45, 0.65),
                               (-3.7, -0.25), (-2.95, -0.65), (-2.2, -0.35)]])
        reaction = MathTex(r"A+B\longrightarrow C", color=white, font_size=27).move_to(LEFT * 3.3 + DOWN * 2.0)
        conc_axes = Axes(x_range=[0, 5, 1], y_range=[0, 4, 1], x_length=4.6, y_length=2.7,
                         axis_config={"color": "#54718B", "include_ticks": False}, tips=False)
        conc_axes.move_to(RIGHT * 2.0 + DOWN * 0.35)
        concentration = conc_axes.plot(lambda t: 3.5 * np.exp(-0.42 * t), x_range=[0, 5],
                                       color=amber, stroke_width=4).set_opacity(0)
        reaction_time = ValueTracker(0)
        conc_marker = always_redraw(lambda: Dot(
            conc_axes.c2p(reaction_time.get_value(), 3.5 * np.exp(-0.42 * reaction_time.get_value())),
            radius=0.11, color=white,
        ))
        conc_trail = TracedPath(lambda: conc_marker.get_center(), stroke_color=amber, stroke_width=4)
        conc_label = MathTex(r"C_A(t)", color=white, font_size=24).move_to(RIGHT * 3.1 + UP * 1.22)
        rate_label = MathTex(r"-\frac{dC_A}{dt}", color=amber, font_size=27).next_to(conc_axes, DOWN, buff=0.18)
        reaction_group = VGroup(chem_title, vessel, fluid, molecule_a, molecule_b, reaction,
                                conc_axes, concentration, conc_label, rate_label, conc_marker, conc_trail)
        remaining = begin(5, chem_title, mech_group, FadeIn(fluid), Create(vessel), FadeIn(molecule_a),
                          FadeIn(molecule_b), Write(reaction), Create(conc_axes),
                          FadeIn(conc_label), Write(rate_label), FadeIn(conc_marker))
        self.add(conc_trail)
        # Repeated collisions turn reactant dots into product dots; the trace falls at the same time.
        products = VGroup(*[Dot(p, radius=0.13, color=white) for p in
                            [LEFT * 3.8 + UP * 0.4, LEFT * 2.8 + UP * 0.15,
                             LEFT * 3.6 + DOWN * 0.5, LEFT * 2.6 + DOWN * 0.35]])
        reaction_group.add(products)
        collision = remaining * 0.35
        self.play(molecule_a.animate.shift(RIGHT * 0.35), molecule_b.animate.shift(LEFT * 0.35),
                  run_time=collision, rate_func=smooth)
        self.play(FadeOut(molecule_a), FadeOut(molecule_b), FadeIn(products, scale=0.4),
                  reaction_time.animate.set_value(5), fill_level.animate.set_value(0.38),
                  run_time=remaining - collision, rate_func=smooth)
        self.play(Indicate(conc_marker, color=amber), run_time=0.45)

        # 6. El gradiente conduce los parámetros cuesta abajo sobre la función de pérdida.
        ml_title = title("APRENDIZAJE · DESCENDER LA PÉRDIDA", 6)
        loss_axes = Axes(x_range=[-3, 3, 1], y_range=[0, 5, 1], x_length=8.8, y_length=3.0,
                         axis_config={"color": "#54718B", "include_ticks": False}, tips=False).shift(DOWN * 0.45)
        loss = loss_axes.plot(lambda x: 0.5 * x * x, x_range=[-3, 3], color=cyan, stroke_width=5)
        theta = ValueTracker(2.5)
        optimizer = always_redraw(lambda: Dot(
            loss_axes.c2p(theta.get_value(), 0.5 * theta.get_value() ** 2),
            radius=0.15, color=amber,
        ))
        descent_trail = TracedPath(lambda: optimizer.get_center(), stroke_color=amber, stroke_width=4)
        grad_arrow = always_redraw(lambda: Arrow(
            loss_axes.c2p(theta.get_value(), 0.5 * theta.get_value() ** 2),
            loss_axes.c2p(max(-2.7, theta.get_value() - 0.75), 0.5 * max(-2.7, theta.get_value() - 0.75) ** 2),
            color=amber, buff=0.13, stroke_width=4,
        ))
        loss_labels = VGroup(
            MathTex(r"L(\theta)", color=white, font_size=28).move_to(UP * 1.75 + RIGHT * 3.8),
            MathTex(r"-\nabla L", color=amber, font_size=28).move_to(UP * 1.05 + RIGHT * 3.8),
            Text("parámetros", font_size=14, color=muted).next_to(loss_axes.x_axis, RIGHT, buff=0.1),
        )
        ml_group = VGroup(ml_title, loss_axes, loss, optimizer, descent_trail, grad_arrow, loss_labels)
        remaining = begin(6, ml_title, reaction_group, Create(loss_axes), Create(loss), FadeIn(optimizer),
                          FadeIn(loss_labels))
        self.add(optimizer, descent_trail, grad_arrow)
        self.play(theta.animate.set_value(0.15), run_time=remaining, rate_func=smooth)

        # Cierre de la secuencia: seis objetos diferentes confluyen en una sola razón de cambio.
        summary_title = title("SEIS SISTEMAS. LA MISMA PREGUNTA.", None)
        centers = [LEFT * 4.15 + UP * 0.9, UP * 0.9, RIGHT * 4.15 + UP * 0.9,
                   LEFT * 4.15 + DOWN * 0.85, DOWN * 0.85, RIGHT * 4.15 + DOWN * 0.85]
        names = ["RED", "CIRCUITO", "CONTROL", "MECÁNICA", "QUÍMICA", "MODELO"]
        icons = VGroup()
        for center, name in zip(centers, names):
            ring = Circle(radius=0.42, color="#54718B", stroke_width=2).move_to(center)
            core = Dot(center, radius=0.11, color=amber)
            label = Text(name, font_size=13, color=muted).next_to(ring, DOWN, buff=0.08)
            icons.add(VGroup(ring, core, label))
        equation = MathTex(r"\frac{\Delta\,\text{cantidad}}{\Delta\,\text{tiempo}}",
                           color=white, font_size=35).move_to(DOWN * 2.35)
        summary_group = VGroup(summary_title, icons, equation)
        remaining = begin(7, summary_title, ml_group, Create(icons), Write(equation))
        self.play(LaggedStart(*[Indicate(icon[1], color=cyan, scale_factor=1.7) for icon in icons],
                              lag_ratio=0.1),
                  Indicate(equation, color=amber), run_time=remaining, rate_func=linear)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.35)
