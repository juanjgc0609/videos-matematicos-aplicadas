"""Cut de revisión V001: integrales y aplicaciones de la Unidad 3."""

from __future__ import annotations

import json
import re
from pathlib import Path

import numpy as np
import soundfile as sf
from manim import *


ROOT = Path(__file__).resolve().parents[3]
AUDIO = ROOT / "media" / "audio" / "V001_Andres_revision_ritmo"
VOICE_TEXTS = Path(__file__).resolve().parents[1] / "voz_textos_revision.json"
VOICE_MANIFEST = Path(__file__).resolve().parents[1] / "voz_textos_fish.json"
WORD_TIMESTAMPS = Path(__file__).resolve().parents[1] / "word_timestamps_revision.json"
ESTIMATED_WPM = 155
VOICE_TEMPO = 0.97
# Duración actual de las animaciones, sin voz ni pausas explícitas.
BASE_PLAY_SECONDS = {1: 7.5667, 2: 10.1993, 3: 6.4667, 4: 5.7333, 5: 6.8333,
                     6: 5.7667, 7: 8.6493, 8: 5.1, 9: 6.166}
FIXED_PAUSES = {2: 0.7, 7: 0.55}
# Corrección empírica del tiempo real de animación respecto al presupuesto inicial.
# Se midió con los renders 720p30; evita que las escenas 2, 5, 6 y 7 excedan la voz estimada.
INCLUDE_STINGER = True
BG = "#071321"
PANEL = "#102638"
CYAN = "#56D7E8"
AMBER = "#FFC95C"
MINT = "#68E0B4"
RED = "#FF7181"
MUTED = "#9DB3C8"


def txt(s: str, size: int = 24, color=WHITE, **kw):
    return Text(s, font_size=size, color=color, **kw)


def rects(ax: Axes, f, a: float, b: float, n: int, side="left", color=AMBER,
          opacity=0.42, stroke=1.2) -> VGroup:
    dx = (b - a) / n
    out = VGroup()
    for i in range(n):
        x0, x1 = a + i * dx, a + (i + 1) * dx
        sample = x0 if side == "left" else x1 if side == "right" else (x0 + x1) / 2
        y = f(sample)
        out.add(Polygon(ax.c2p(x0, 0), ax.c2p(x1, 0), ax.c2p(x1, y), ax.c2p(x0, y),
                        stroke_color=color, stroke_width=stroke,
                        fill_color=color, fill_opacity=opacity))
    return out


def graph_frame(title: str, x_label: str, y_label: str, x_range, y_range,
                x_length=7.4, y_length=3.5):
    ax = Axes(x_range=x_range, y_range=y_range, x_length=x_length, y_length=y_length,
              axis_config={"color": "#58758D", "stroke_width": 2, "include_tip": True},
              tips=True)
    ax.shift(DOWN * 0.45)
    heading = txt(title, 21, MUTED, weight=SEMIBOLD).to_edge(UP, buff=0.32)
    xl = txt(x_label, 16, MUTED).next_to(ax.x_axis, DOWN, buff=0.14)
    yl = txt(y_label, 16, MUTED).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.12)
    return ax, VGroup(heading, xl, yl)


def shift_axis_labels(labels: VGroup, shift):
    """Move the axis captions with their plot while keeping the title centered."""
    labels[1].shift(shift)
    labels[2].shift(shift)


def car_icon(color=CYAN):
    body = RoundedRectangle(width=1.15, height=0.35, corner_radius=0.1,
                            stroke_color=color, fill_color="#15465A", fill_opacity=1)
    cabin = Polygon(LEFT * 0.31 + UP * 0.15, LEFT * 0.10 + UP * 0.42,
                    RIGHT * 0.34 + UP * 0.42, RIGHT * 0.52 + UP * 0.15,
                    stroke_color=color, fill_color="#15465A", fill_opacity=1)
    wheels = VGroup(*[Circle(radius=0.12, color=BG, fill_color=BG, fill_opacity=1).move_to(p)
                      for p in [LEFT * 0.36 + DOWN * 0.18, RIGHT * 0.38 + DOWN * 0.18]])
    return VGroup(body, cabin, wheels)


class Narrated(Scene):
    number = 0
    pre_roll = 0.0

    def play(self, *animations, **kwargs):
        kwargs["run_time"] = kwargs.get("run_time", 1.0) * self.animation_scale
        return super().play(*animations, **kwargs)

    def play_cue(self, *animations, **kwargs):
        """Play each action for its authored duration at its phrase cue."""
        return super(Narrated, self).play(*animations, **kwargs)

    def wait_cue(self, duration):
        # Scene.wait delegates to self.play, which applies animation_scale.
        # Use Scene.play directly so audio-relative pauses stay at their authored time.
        return super(Narrated, self).play(Wait(run_time=duration))

    def wait_until(self, scene_time):
        remaining = scene_time - self.time
        if remaining > 0.01:
            self.wait_cue(remaining)

    def start_voice(self):
        self.camera.background_color = BG
        path = AUDIO / f"escena_{self.number:02}.wav"
        rows = json.loads(VOICE_TEXTS.read_text(encoding="utf-8"))
        text = rows[self.number - 1]["texto"]
        estimate_text = re.sub(r"\[PAUSA REAL(?: DE TRES SEGUNDOS)?\]", "", text)
        estimate = len(re.findall(r"[\wáéíóúñ]+", estimate_text, re.IGNORECASE)) * 60 / ESTIMATED_WPM
        speech_seconds = sf.info(path).duration if path.exists() else estimate
        target = speech_seconds + self.pre_roll
        play_seconds = max(0.5, target - FIXED_PAUSES.get(self.number, 0.0))
        self.animation_scale = play_seconds / BASE_PLAY_SECONDS[self.number]
        self._voice_timing = json.loads((AUDIO / "timing.json").read_text(encoding="utf-8"))
        self._voice_manifest = json.loads(VOICE_MANIFEST.read_text(encoding="utf-8"))
        self._word_timestamps = json.loads(WORD_TIMESTAMPS.read_text(encoding="utf-8"))
        if path.exists():
            self.add_sound(str(path), time_offset=self.pre_roll)
            return target
        # Mantiene la duración del animatic visual mientras se revisa sin voz.
        return target

    def finish_voice(self, duration):
        remain = duration + 0.05 - self.time
        if remain > 0.02:
            self.wait_cue(remain)

    @staticmethod
    def _tokens(text: str) -> list[str]:
        import unicodedata
        text = unicodedata.normalize("NFKD", text.casefold())
        text = "".join(c for c in text if not unicodedata.combining(c))
        return re.findall(r"[a-z0-9]+", text)

    def wait_for_phrase(self, phrase: str, fragment: int = 1, after: float = 0.0):
        """Wait for a spoken phrase using word-level alignment from Fish's MP3."""
        scene = self.number
        key = f"escena_{scene:02}_parte_{fragment:02}"
        aligned = self._word_timestamps.get(key, [])
        target_tokens = self._tokens(phrase)
        words = [self._tokens(row["word"])[0] if self._tokens(row["word"]) else "" for row in aligned]
        hit = None
        for i in range(len(words) - len(target_tokens) + 1):
            if words[i:i + len(target_tokens)] == target_tokens:
                hit = aligned[i]["start"]
                break
        if hit is None:
            raise ValueError(f"No encontré la frase {phrase!r} en {key}")
        manifest_scene = self._voice_manifest["escenas"][scene - 1]
        timing_scene = self._voice_timing["escenas"][scene - 1]
        local = self.pre_roll
        for idx in range(fragment - 1):
            frag_key = f"{scene:02}_{idx + 1:02}"
            pause = manifest_scene["pausas_despues_s"][idx]
            local += self._voice_timing["fragmentos"][frag_key] + 0.25 + pause
        target_time = local + hit / VOICE_TEMPO + after
        self.wait_until(target_time)


class ViajeConstante(Narrated):
    number = 1

    def construct(self):
        voice = self.start_voice()
        road = Line(LEFT * 6 + UP * 1.9, RIGHT * 6 + UP * 1.9, color="#47667E", stroke_width=4)
        lane = VGroup(*[Line([x, 1.9, 0], [x + 0.48, 1.9, 0], color=WHITE, stroke_width=2)
                        for x in np.arange(-5.5, 5.3, 1.35)])
        car = car_icon().move_to(LEFT * 4.8 + UP * 2.25)
        meter = Circle(radius=0.55, color="#55758E", stroke_width=3).move_to(LEFT * 4.8 + UP * 0.3)
        needle = Line(meter.get_center(), meter.get_center() + UP * 0.37, color=AMBER, stroke_width=4)
        speed = MathTex(r"40\,\frac{\mathrm{km}}{\mathrm h}", color=CYAN).scale(0.8).next_to(meter, RIGHT, buff=0.25)
        clock = Circle(radius=0.45, color=MUTED).move_to(RIGHT * 4.0 + UP * 0.25)
        clock_hand = Line(clock.get_center(), clock.get_center() + UP * 0.28, color=AMBER, stroke_width=3)
        distance = MathTex(r"2\,\mathrm h", color=WHITE).scale(0.85).next_to(clock, RIGHT, buff=0.25)
        # Clip 01_01 (10.658 s): the car and odometer carry the constant-speed hook.
        # Move to the graph before the narration starts describing area under a line.
        self.play_cue(Create(road), FadeIn(lane), FadeIn(car), Create(meter), Create(needle),
                      Write(speed), Create(clock), Create(clock_hand), Write(distance), run_time=0.8)
        self.play_cue(car.animate.shift(RIGHT * 8.0),
                      Rotate(clock_hand, angle=-TAU, about_point=clock.get_center()),
                      run_time=3.3, rate_func=linear)
        axes = Axes(x_range=[-0.2, 2.3, 0.5], y_range=[0, 50, 10], x_length=8.1, y_length=2.55,
                    axis_config={"color": "#58758D", "stroke_width": 2, "include_numbers": True,
                                 "font_size": 18})
        axes.shift(DOWN * 1.2)
        x_caption = txt("tiempo (h)", 15, MUTED).next_to(axes.x_axis, DOWN, buff=0.10)
        y_caption = txt("velocidad (km/h)", 15, MUTED).rotate(PI / 2).next_to(axes.y_axis, LEFT, buff=0.08)
        flat = lambda t: 40
        graph = axes.plot(flat, x_range=[0, 2], color=CYAN, stroke_width=5)
        area = rects(axes, flat, 0, 2, 1, "left", AMBER, 0.33, 2)
        speed_label = MathTex(r"v(t)=40\,\mathrm{km/h}", color=CYAN).scale(0.56).move_to(axes.c2p(1.15, 46))
        self.play_cue(FadeOut(VGroup(car, road, lane, meter, needle, speed, clock, clock_hand,
                                     distance)),
                      Create(axes), FadeIn(x_caption), FadeIn(y_caption), run_time=0.75)
        self.play_cue(Create(graph), Write(speed_label), run_time=0.45)
        # The line appears with the spoken graph description; its area starts
        # growing only when the narration names the area and the rectangle.
        sweep = ValueTracker(0.01)
        moving_area = always_redraw(lambda: Polygon(
            axes.c2p(0, 0), axes.c2p(max(0.01, sweep.get_value()), 0),
            axes.c2p(max(0.01, sweep.get_value()), 40), axes.c2p(0, 40),
            stroke_color=AMBER, stroke_width=1.3, fill_color=AMBER, fill_opacity=0.33))
        boundary = always_redraw(lambda: DashedLine(
            axes.c2p(sweep.get_value(), 0), axes.c2p(sweep.get_value(), 40),
            color=AMBER, dash_length=0.06, stroke_width=2))
        self.add(moving_area, boundary)
        self.wait_for_phrase("área debajo")
        self.play_cue(sweep.animate.set_value(2), run_time=2.5, rate_func=linear)
        factors = VGroup(
            MathTex(r"40\,\frac{\mathrm{km}}{\mathrm h}", color=WHITE),
            MathTex(r"\times2\,\mathrm h", color=AMBER),
            MathTex(r"=80\,\mathrm{km}", color=MINT),
        ).arrange(RIGHT, buff=0.18).scale(0.68).to_edge(DOWN, buff=0.36)
        self.wait_for_phrase("40 x 2")
        self.play_cue(Write(factors[0]), run_time=0.45)
        self.wait_for_phrase("x 2")
        self.play_cue(Write(factors[1]), run_time=0.4)
        self.wait_for_phrase("80 kilómetros")
        self.play_cue(Write(factors[2]), run_time=0.45)
        self.wait_for_phrase("Fácil")
        self.play_cue(FadeOut(factors), run_time=0.25)
        self.wait_for_phrase("qué pasa")
        question = txt("¿Y SI LA GRÁFICA SE CURVA?", 25, AMBER, weight=BOLD).to_edge(UP, buff=0.28)
        self.play_cue(FadeIn(question), run_time=0.35)
        curve = axes.plot(lambda t: 20 + 5 * t * t, x_range=[0, 2], color=MINT, stroke_width=5)
        self.wait_for_phrase("la gráfica se curva")
        self.play_cue(FadeOut(moving_area), FadeOut(boundary), FadeOut(speed_label), run_time=0.3)
        self.play_cue(Transform(graph, curve), run_time=0.65)
        point = Dot(axes.c2p(0, 20), color=AMBER, radius=0.085)
        self.add(point)
        self.wait_for_phrase("velocidad cambia")
        self.play_cue(MoveAlongPath(point, curve), run_time=1.55, rate_func=linear)
        curved_rect = rects(axes, lambda t: 20 + 5 * t * t, 0, 2, 1, "left", AMBER, 0.3, 1.4)
        self.wait_for_phrase("Un solo rectángulo", fragment=2)
        self.play_cue(FadeIn(curved_rect), run_time=0.6)
        mismatch = txt("UN RECTÁNGULO DEJA HUECOS", 17, AMBER, weight=BOLD).to_edge(DOWN, buff=0.35)
        self.play_cue(FadeIn(mismatch), run_time=0.35)
        full_question = txt("¿CÓMO SUMAMOS LO QUE QUEDA BAJO LA CURVA?", 18, WHITE, weight=BOLD).to_edge(UP, buff=0.28)
        self.wait_for_phrase("Cómo sumamos", fragment=2)
        self.play_cue(FadeOut(mismatch), FadeOut(question), FadeIn(full_question), run_time=0.45)
        self.finish_voice(voice)


class MapaAplicaciones(Narrated):
    number = 2
    pre_roll = 2.0

    def construct(self):
        voice = self.start_voice()
        stinger = ROOT / "media" / "audio" / "V000_Andres" / "cortinilla_original.wav"
        if stinger.exists() and INCLUDE_STINGER:
            self.add_sound(str(stinger), time_offset=0)
        course = VGroup(txt("UNIDAD 3", 20, AMBER, weight=BOLD),
                        txt("Matemáticas Aplicadas", 29, WHITE, weight=BOLD)).arrange(DOWN, buff=0.08)
        course.to_edge(UP, buff=0.22)
        self.play_cue(FadeIn(course, shift=0.12 * UP), run_time=0.65)
        # Keep the course card readable through the two-second musical sting
        # and the line that introduces the question.
        self.wait_until(2.0)
        self.wait_for_phrase("En la red")
        self.play_cue(FadeOut(course), run_time=0.35)

        # Electricity: a live power dial feeds a visibly growing energy counter.
        grid_title = txt("RED ELÉCTRICA", 18, CYAN, weight=SEMIBOLD).to_edge(UP, buff=0.55)
        meter = Circle(radius=0.78, color=CYAN, stroke_width=3).move_to(LEFT * 2.65 + UP * 0.25)
        needle = Line(meter.get_center(), meter.get_center() + UP * 0.50, color=WHITE, stroke_width=4)
        pivot = Dot(meter.get_center(), color=WHITE, radius=0.07)
        p_reading = MathTex(r"P(t)\;[\mathrm{kW}]", color=CYAN).scale(0.68).next_to(meter, DOWN, buff=0.28)
        energy_screen = RoundedRectangle(width=3.0, height=1.12, corner_radius=0.12,
                                         color="#54758B", fill_color=PANEL, fill_opacity=0.9)
        energy_screen.move_to(RIGHT * 2.4 + UP * 0.28)
        e_label = MathTex(r"E(t)\;[\mathrm{kWh}]", color=MINT).scale(0.74).move_to(energy_screen.get_center() + UP * 0.2)
        energy_bar_bg = RoundedRectangle(width=2.35, height=0.22, corner_radius=0.07,
                                         color="#385970", fill_color=BG, fill_opacity=1)
        energy_bar_bg.move_to(energy_screen.get_center() + DOWN * 0.25)
        energy_bar = Rectangle(width=0.08, height=0.12, stroke_width=0,
                               fill_color=MINT, fill_opacity=0.95).align_to(energy_bar_bg, LEFT)
        energy_bar.move_to([energy_bar_bg.get_left()[0] + 0.08 / 2,
                            energy_bar_bg.get_center()[1], 0])
        grid_group = VGroup(grid_title, meter, needle, pivot, p_reading, energy_screen,
                            e_label, energy_bar_bg, energy_bar)
        self.play_cue(FadeIn(grid_title), Create(meter), Create(needle), FadeIn(pivot),
                      Write(p_reading), FadeIn(energy_screen), Write(e_label),
                      Create(energy_bar_bg), FadeIn(energy_bar), run_time=0.9)
        self.play_cue(Rotate(needle, angle=-0.85, about_point=meter.get_center()),
                      energy_bar.animate.stretch_to_fit_width(1.85).align_to(energy_bar_bg, LEFT),
                      run_time=2.4, rate_func=linear)
        self.wait_for_phrase("en un tanque")
        self.play_cue(FadeOut(grid_group), run_time=0.35)

        # Tank: individual drops enter and the liquid level rises more slowly.
        tank_title = txt("TANQUE", 18, MINT, weight=SEMIBOLD).to_edge(UP, buff=0.55)
        shell = RoundedRectangle(width=2.25, height=2.7, corner_radius=0.12,
                                 color="#6D91A7", fill_color=PANEL, fill_opacity=0.2,
                                 stroke_width=3).move_to(DOWN * 0.5)
        water = Rectangle(width=1.9, height=0.62, stroke_width=0,
                          fill_color=CYAN, fill_opacity=0.78)
        water.align_to(shell, DOWN).shift(UP * 0.09)
        pipe = Line(shell.get_top() + UP * 0.8, shell.get_top() + UP * 0.05, color=MINT, stroke_width=5)
        drop = Dot(pipe.get_start(), color=AMBER, radius=0.09)
        q_label = MathTex(r"q(t)\;[\mathrm{m^3/h}]", color=MINT).scale(0.68).move_to(LEFT * 3.0 + UP * 0.45)
        volume_label = MathTex(r"V(t)\uparrow", color=CYAN).scale(0.74).move_to(RIGHT * 3.0 + DOWN * 0.35)
        tank_group = VGroup(tank_title, shell, water, pipe, drop, q_label, volume_label)
        self.play_cue(FadeIn(tank_title), Create(shell), Create(pipe), FadeIn(water),
                      FadeIn(drop), Write(q_label), Write(volume_label), run_time=0.9)
        water_target = Rectangle(width=1.9, height=1.45, stroke_width=0,
                                 fill_color=CYAN, fill_opacity=0.78)
        water_target.align_to(shell, DOWN).shift(UP * 0.09)
        self.play_cue(drop.animate.move_to(shell.get_center() + UP * 0.25),
                      Transform(water, water_target), run_time=2.4, rate_func=linear)
        self.wait_for_phrase("Volvamos al auto")
        self.play_cue(FadeOut(tank_group), run_time=0.35)

        # Vehicle: the car moves while its speed instrument and odometer differ.
        car_title = txt("VEHÍCULO", 18, AMBER, weight=SEMIBOLD).to_edge(UP, buff=0.55)
        road = Line(LEFT * 5.0 + DOWN * 1.35, RIGHT * 5.0 + DOWN * 1.35,
                    color="#607D91", stroke_width=3)
        road_marks = VGroup(*[Line([x, -1.35, 0], [x + 0.34, -1.35, 0],
                                   color=WHITE, stroke_width=2)
                             for x in np.arange(-4.8, 4.5, 0.9)])
        vehicle = car_icon(AMBER).scale(1.15).move_to(LEFT * 3.8 + DOWN * 0.95)
        speedo = Circle(radius=0.55, color=AMBER, stroke_width=3).move_to(LEFT * 2.4 + UP * 0.65)
        speed_needle = Line(speedo.get_center(), speedo.get_center() + UP * 0.34,
                            color=WHITE, stroke_width=3)
        speed_caption = MathTex(r"v(t)\;[\mathrm{km/h}]", color=AMBER).scale(0.64).next_to(speedo, UP, buff=0.15)
        odo = MathTex(r"D(t)=0\,\mathrm{km}", color=MINT).scale(0.72).move_to(RIGHT * 2.6 + UP * 0.62)
        car_group = VGroup(car_title, road, road_marks, vehicle, speedo, speed_needle,
                           speed_caption, odo)
        self.play_cue(FadeIn(car_title), Create(road), FadeIn(road_marks), FadeIn(vehicle),
                      Create(speedo), Create(speed_needle), Write(speed_caption), Write(odo), run_time=0.75)
        self.wait_for_phrase("pasa de 20 a 40")
        self.play_cue(vehicle.animate.shift(RIGHT * 5.2), Rotate(speed_needle, angle=-0.6,
                      about_point=speedo.get_center()), Transform(odo, MathTex(r"D(t)\uparrow",
                      color=MINT).scale(0.72).move_to(odo)), run_time=2.0, rate_func=linear)
        # Return to the graph as the spoken model is named. Axes, curve and
        # equation arrive together; the equation is visible while it is read.
        axes, axis_labels = graph_frame("EL VIAJE AHORA SIGUE UNA CURVA", "tiempo (h)", "velocidad (km/h)",
                                        [0, 2.25, 0.5], [0, 45, 10], 7.4, 3.0)
        axes.shift(LEFT * 0.6 + DOWN * 0.1)
        shift_axis_labels(axis_labels, LEFT * 0.6 + DOWN * 0.1)
        v = lambda t: 20 + 5 * t * t
        graph = axes.plot(v, x_range=[0, 2], color=CYAN, stroke_width=4)
        formula = MathTex(r"v(t)=20+5t^2", r"\quad 0\leq t\leq2", color=WHITE).scale(0.62)
        formula.move_to(UP * 2.2)
        self.wait_for_phrase("según el modelo")
        self.play_cue(FadeOut(car_group), FadeIn(axis_labels), Create(axes), Create(graph),
                      Write(formula), run_time=1.1)
        point = Dot(axes.c2p(0, v(0)), color=AMBER, radius=0.09)
        self.wait_for_phrase("tiempo al cuadrado")
        self.play_cue(FadeIn(point), MoveAlongPath(point, graph), run_time=1.25, rate_func=linear)
        coarse = rects(axes, v, 0, 2, 1, "left", AMBER, 0.36, 1.8)
        samples = rects(axes, v, 0, 2, 1, "right", RED, 0.13, 2)
        low = MathTex(r"20\times2=40\,\mathrm{km}", color=AMBER).scale(0.56)
        high = MathTex(r"40\times2=80\,\mathrm{km}", color=RED).scale(0.56)
        estimates = VGroup(low, high).arrange(RIGHT, buff=0.8).move_to(DOWN * 3.0)
        self.wait_for_phrase("Si mantuviera 20")
        self.play_cue(FadeIn(coarse), run_time=0.85)
        self.wait_for_phrase("recorrería 40")
        self.play_cue(Write(low), run_time=0.65)
        self.play_cue(Indicate(coarse, color=AMBER), Indicate(low, color=AMBER), run_time=0.5)
        self.wait_for_phrase("a 40 a 80")
        self.play_cue(FadeIn(samples), Write(high), run_time=0.85)
        self.play_cue(Indicate(samples, color=RED), Indicate(high, color=RED), run_time=0.5)
        question = txt("¿MÁS CERCA DE 40 O DE 80?", 20, AMBER, weight=BOLD).move_to(UP * 2.2)
        self.wait_for_phrase("El recorrido real", fragment=2)
        self.play_cue(FadeOut(formula), FadeIn(question), run_time=0.55)
        self.finish_voice(voice)


class PartirElTiempo(Narrated):
    number = 3

    def construct(self):
        voice = self.start_voice()
        axes, labels = graph_frame("¿CÓMO APROXIMAMOS EL RECORRIDO?", "tiempo (h)",
                                   "v(t)", [0, 2.25, 0.5], [0, 45, 10], 8.0, 3.25)
        axes.shift(DOWN * 0.12)
        shift_axis_labels(labels, DOWN * 0.12)
        v = lambda t: 20 + 5 * t * t
        graph = axes.plot(v, x_range=[0, 2], color=CYAN, stroke_width=4.4)
        self.play_cue(FadeIn(labels), Create(axes), Create(graph), run_time=1.2)
        self.wait_for_phrase("cuatro tramos")
        cuts = VGroup(*[DashedLine(axes.c2p(x, 0), axes.c2p(x, v(x)), color="#52738C", dash_length=0.05)
                        for x in [0.5, 1.0, 1.5]])
        self.play_cue(LaggedStart(*[Create(c) for c in cuts], lag_ratio=0.16), run_time=0.75)
        self.wait_for_phrase("media hora")
        left = rects(axes, v, 0, 2, 4, "left", AMBER, 0.45, 1.45)
        self.play_cue(LaggedStart(*[FadeIn(r, shift=0.07 * UP) for r in left], lag_ratio=0.13), run_time=0.5)
        first = left[0]
        width = DoubleArrow(axes.c2p(0, -3.2), axes.c2p(0.5, -3.2), buff=0, color=AMBER,
                            stroke_width=2, tip_length=0.13)
        dx = MathTex(r"\Delta t=0.5\,\mathrm h", color=AMBER).scale(0.62).next_to(width, DOWN, buff=0.04)
        generic = MathTex(r"v\,\Delta t", color=WHITE).scale(0.68).to_edge(DOWN, buff=0.38)
        mult = MathTex(r"20\,\frac{\mathrm{km}}{\mathrm h}\times0.5\,\mathrm h=10\,\mathrm{km}",
                       color=WHITE).scale(0.66).to_edge(DOWN, buff=0.38)
        self.wait_for_phrase("media hora cada uno")
        self.play_cue(Create(width), Write(dx), run_time=0.42)
        self.wait_for_phrase("tiempo por velocidad")
        self.play_cue(Write(generic), run_time=0.5)
        self.wait_for_phrase("El primero recorre")
        self.play_cue(Indicate(first, color=WHITE), FadeOut(generic), run_time=0.45)
        self.wait_for_phrase("10 kilómetros")
        self.play_cue(Write(mult), run_time=0.55)
        self.play_cue(LaggedStart(*[Indicate(r, color=AMBER) for r in left[1:]], lag_ratio=0.25), run_time=1.2)
        left_total = MathTex(r"L_4=48.75\,\mathrm{km}", color=AMBER).scale(0.68).move_to(LEFT * 3.1 + UP * 2.0)
        self.wait_for_phrase("del comienzo suman")
        self.play_cue(Write(left_total), run_time=0.6)
        right = rects(axes, v, 0, 2, 4, "right", RED, 0.20, 1.35)
        self.wait_for_phrase("las del final")
        self.play_cue(FadeOut(VGroup(width, dx, mult)), FadeIn(right, lag_ratio=0.12), run_time=0.85)
        right_total = MathTex(r"R_4=58.75\,\mathrm{km}", color=RED).scale(0.68).move_to(RIGHT * 3.1 + UP * 2.0)
        self.wait_for_phrase("58.75")
        self.play_cue(Write(right_total), run_time=0.65)
        self.play_cue(Indicate(left_total, color=AMBER), Indicate(right_total, color=RED), run_time=0.6)
        between = MathTex(r"48.75 < D(2) < 58.75\;\mathrm{km}", color=MINT).scale(0.49)
        # Give the bracket its own centered row between L_4 and R_4; it must not sit under R_4.
        between.move_to(UP * 2.62)
        midpoint_rectangles = rects(axes, v, 0, 2, 4, "mid", MINT, 0.36, 1.55)
        midpoint_dots = VGroup(*[
            Dot(axes.c2p(t, v(t)), color=WHITE, radius=0.075)
            for t in (0.25, 0.75, 1.25, 1.75)
        ])
        midpoint_title = txt("REGLA DEL PUNTO MEDIO", 16, MINT, weight=BOLD).move_to(UP * 2.62)
        midpoint_formula = MathTex(
            r"M_4=0.5\,\mathrm h\,[v(0.25)+v(0.75)+v(1.25)+v(1.75)]", color=MINT
        ).scale(0.44)
        midpoint_formula.move_to(UP * 2.02)
        midpoint_result = MathTex(r"M_4\approx53.125\,\mathrm{km}", color=WHITE).scale(0.61)
        midpoint_result.move_to(UP * 1.40)
        self.wait_for_phrase("Son dos estimaciones", fragment=2)
        self.play_cue(Write(between), run_time=0.65)
        question = txt("¿CÓMO CERRAMOS ESA BRECHA?", 19, AMBER, weight=BOLD).to_edge(DOWN, buff=0.25)
        self.wait_for_phrase("Cómo acercamos", fragment=2)
        self.play_cue(FadeIn(question), run_time=0.55)
        # Answer the spoken question visually: compare left/right with midpoint
        # samples and its numerical estimate, without writing over the voice.
        self.play_cue(FadeOut(question), FadeOut(left_total), FadeOut(right_total), FadeOut(between),
                      FadeOut(right), Transform(left, midpoint_rectangles), FadeIn(midpoint_dots),
                      FadeIn(midpoint_title), Write(midpoint_formula), Write(midpoint_result), run_time=1.1)
        self.finish_voice(voice)


class BrechaSeCierra(Narrated):
    number = 4

    def construct(self):
        voice = self.start_voice()
        axes, labels = graph_frame("¿CUÁNTO CAMBIA LA BRECHA AL PARTIR MÁS?", "tiempo (h)",
                                   "v(t)", [0, 2.25, 0.5], [0, 45, 10], 8.0, 3.25)
        axes.shift(DOWN * 0.12)
        shift_axis_labels(labels, DOWN * 0.12)
        v = lambda t: 20 + 5 * t * t
        graph = axes.plot(v, x_range=[0, 2], color=CYAN, stroke_width=4)
        left = rects(axes, v, 0, 2, 4, "left", AMBER, 0.32, 1.0)
        right = rects(axes, v, 0, 2, 4, "right", RED, 0.21, 1.0)
        numbers = VGroup(txt("n = 4", 22, WHITE, weight=BOLD),
                         MathTex(r"R_4-L_4=10\,\mathrm{km}", color=AMBER).scale(0.78)).arrange(DOWN, buff=0.25)
        numbers.move_to(UP * 2.05)
        self.play_cue(FadeIn(labels), Create(axes), Create(graph), run_time=0.5)
        self.wait_for_phrase("cuatro tramos")
        self.play_cue(FadeIn(left, lag_ratio=0.09), FadeIn(right, lag_ratio=0.09),
                      FadeIn(numbers), run_time=0.9)
        self.wait_for_phrase("dividimos cada tramo")
        for n, gap, phrase in [(8, "5", "de 10 a 5"), (16, "2.5", "luego a 2.5")]:
            l = rects(axes, v, 0, 2, n, "left", AMBER, 0.25, 0.65)
            r = rects(axes, v, 0, 2, n, "right", RED, 0.13, 0.6)
            label = VGroup(txt(f"n = {n}", 21, WHITE, weight=BOLD),
                           MathTex(rf"R_{{{n}}}-L_{{{n}}}={gap}\,\mathrm{{km}}", color=AMBER).scale(0.75))
            label.arrange(DOWN, buff=0.24).move_to(numbers)
            self.wait_for_phrase(phrase)
            self.play_cue(Transform(left, l), Transform(right, r), Transform(numbers, label), run_time=0.85)
        # The next narration warns that monotonicity matters; switch to a rate
        # that rises and then falls before discussing the finer partition.
        hump = lambda t: 20 + 15 * np.sin(np.pi * t / 2)
        hump_graph = axes.plot(hump, x_range=[0, 2], color=MINT, stroke_width=4)
        self.wait_for_phrase("sube y baja")
        self.play_cue(Transform(graph, hump_graph), run_time=0.9)
        nonmono_left = rects(axes, hump, 0, 2, 4, "left", AMBER, 0.28, 0.8)
        nonmono_right = rects(axes, hump, 0, 2, 4, "right", RED, 0.17, 0.8)
        self.play_cue(Transform(left, nonmono_left), Transform(right, nonmono_right), run_time=0.85)
        nonmono_values = VGroup(
            MathTex(r"L_4=R_4\approx58.1\,\mathrm{km}", color=AMBER).scale(0.57),
            MathTex(r"\text{Exacto}\approx59.1\,\mathrm{km}", color=MINT).scale(0.57),
        ).arrange(DOWN, buff=0.08).move_to(UP * 2.0)
        self.play_cue(Transform(numbers, nonmono_values), run_time=0.65)
        self.finish_voice(voice)


class IntegralDefinida(Narrated):
    number = 5

    def construct(self):
        voice = self.start_voice()
        axes, labels = graph_frame("¿QUÉ QUEDA CUANDO LOS TRAMOS SE HACEN PEQUEÑOS?", "tiempo (h)", "v(t)",
                                   [0, 2.25, 0.5], [0, 45, 10], 8.0, 3.25)
        axes.shift(DOWN * 0.12)
        shift_axis_labels(labels, DOWN * 0.12)
        v = lambda t: 20 + 5 * t * t
        graph = axes.plot(v, x_range=[0, 2], color=CYAN, stroke_width=4)
        self.play_cue(FadeIn(labels), Create(axes), Create(graph), run_time=1.15)
        refinement = txt("n=4", 18, AMBER, weight=BOLD).move_to(LEFT * 3.7 + UP * 2.05)
        self.play_cue(FadeIn(refinement), run_time=0.25)
        partition = rects(axes, v, 0, 2, 4, "left", AMBER, 0.16, 0.55)
        self.play_cue(FadeIn(partition, lag_ratio=0.04), run_time=0.6)
        self.wait_for_phrase("se vuelven diminutos", fragment=1)
        self.play_cue(Indicate(partition, color=AMBER), run_time=0.4)
        for n in (8, 16, 32):
            finer = rects(axes, v, 0, 2, n, "left", AMBER, 0.16, 0.55)
            self.play_cue(FadeOut(partition), FadeIn(finer, lag_ratio=0.012),
                          Transform(refinement, txt(f"n={n}", 18, AMBER, weight=BOLD).move_to(refinement)),
                          run_time=0.38)
            partition = finer
        # Al liberar el rótulo n, desplazamos el gráfico hacia arriba para abrir un
        # espacio limpio a la notación y al valor encerrado por las sumas.
        self.play_cue(FadeOut(refinement), VGroup(axes, labels[1], labels[2], graph, partition).animate.shift(UP * 1.15),
                      run_time=0.6)
        sum_tex = MathTex(r"\sum_{i=1}^{n}v(\xi_i)\,\Delta t", color=AMBER).scale(0.58)
        sweep_caption = MathTex(r"D(b)=\int_0^b v(t)\,dt", color=MINT).scale(0.62).move_to(DOWN * 2.05)
        self.wait_for_phrase("mismo valor", fragment=2)
        self.play_cue(Write(sum_tex.move_to(DOWN * 2.05)), run_time=0.65)
        # Transform the sum into the moving-limit expression; do not leave a
        # second integral underneath it while the accumulated area is drawn.
        self.wait_for_phrase("integral definida", fragment=2)
        self.play_cue(Transform(sum_tex, sweep_caption), run_time=0.7)
        # Deslizar b hace visible que la integral acumula desde el inicio hasta cada instante.
        # Start far enough from the origin to keep the moving b label clear of 0.
        b = ValueTracker(0.2)
        def accumulated_region():
            end = max(0.01, b.get_value())
            xs = np.linspace(0, end, max(3, int(35 * end) + 2))
            points = [axes.c2p(0, 0)] + [axes.c2p(x, v(x)) for x in xs] + [axes.c2p(end, 0)]
            return Polygon(*points, stroke_color=MINT, stroke_width=1.2,
                           fill_color=MINT, fill_opacity=0.25)
        sweep_area = always_redraw(accumulated_region)
        cursor = always_redraw(lambda: DashedLine(axes.c2p(b.get_value(), 0),
                                                   axes.c2p(b.get_value(), v(b.get_value())),
                                                   color=MINT, dash_length=0.055, stroke_width=2.3))
        zero_label = MathTex(r"0", color=WHITE).scale(0.48).next_to(axes.c2p(0, 0), DOWN, buff=0.13)
        b_readout = always_redraw(lambda: VGroup(
            MathTex(r"b=", color=MINT).scale(0.48),
            DecimalNumber(b.get_value(), num_decimal_places=1, color=MINT).scale(0.48),
        ).arrange(RIGHT, buff=0.025).next_to(axes.c2p(b.get_value(), 0), DOWN, buff=0.13))
        units = MathTex(r"\frac{\mathrm{km}}{\mathrm h}\cdot\mathrm h=\mathrm{km}", color=AMBER).scale(0.48)
        units.to_edge(DOWN, buff=0.34)
        self.add(sweep_area, cursor, zero_label, b_readout)
        self.wait_for_phrase("Mira avanzar", fragment=2)
        self.play_cue(b.animate.set_value(2), run_time=4.8, rate_func=linear)
        self.wait_for_phrase("kilómetros por hora", fragment=2)
        self.play_cue(Write(units), run_time=0.55)
        final_b = MathTex(r"b=2", color=MINT).scale(0.5).next_to(axes.c2p(2, 0), DOWN, buff=0.13)
        exact = MathTex(r"D(2)=\frac{160}{3}\approx53.33\,\mathrm{km}", color=WHITE).scale(0.68)
        self.wait_for_phrase("Entre 0 y 2 horas", fragment=2)
        self.play_cue(FadeIn(final_b), run_time=0.45)
        self.wait_for_phrase("53", fragment=2)
        self.play_cue(FadeOut(b_readout), Write(exact), run_time=0.75)
        self.play_cue(Indicate(exact, color=MINT), run_time=0.5)
        self.finish_voice(voice)


def power_schematic(t):
    return 40 + 5 * t + (41 / 60) * t * (6 - t)


class DemandaElectrica(Narrated):
    number = 6

    def construct(self):
        voice = self.start_voice()
        axes, labels = graph_frame("CASO 1 · DEMANDA ELÉCTRICA", "hora del día", "potencia (kW)",
                                   [6, 13, 1], [0, 80, 20], 6.3, 3.25)
        axes.shift(LEFT * 2.4 + DOWN * 0.12)
        shift_axis_labels(labels, LEFT * 2.4 + DOWN * 0.12)
        labels[2].shift(LEFT * 0.18)
        p = lambda t: power_schematic(t - 6)
        curve = axes.plot(p, x_range=[6, 12], color=CYAN, stroke_width=4.5)
        self.play_cue(FadeIn(labels), Create(axes), Create(curve), run_time=1.2)
        units = MathTex(r"\mathrm{kW}\times\mathrm h=\mathrm{kWh}", color=AMBER).scale(0.6)
        units.move_to(RIGHT * 3.15 + DOWN * 2.35)
        markers = VGroup(*[Dot(axes.c2p(t, p(t)), radius=0.055, color=WHITE) for t in range(6, 13)])
        schem = txt("MODELO ILUSTRATIVO · no son mediciones reales", 15, MUTED).to_edge(UP, buff=0.75)
        self.wait_for_phrase("pasa de 40 a 70", fragment=1)
        self.play_cue(FadeIn(markers, lag_ratio=0.08), FadeIn(schem), run_time=0.65)
        left = rects(axes, p, 6, 12, 6, "left", AMBER, 0.42, 1.15)
        left_value = MathTex(r"L_6=338.9\,\mathrm{kWh}", color=AMBER).scale(0.53).move_to(RIGHT * 3.0 + UP * 1.2)
        self.wait_for_phrase("Con 6 intervalos", fragment=2)
        self.play_cue(FadeIn(left, lag_ratio=0.12), run_time=0.8)
        self.wait_for_phrase("339", fragment=2)
        self.play_cue(Write(left_value), run_time=0.55)
        self.play_cue(Indicate(left_value, color=AMBER), run_time=0.45)
        right = rects(axes, p, 6, 12, 6, "right", RED, 0.16, 1.0)
        exact = MathTex(r"\Delta E=\int_6^{12}P(t)\,dt=354.6\,\mathrm{kWh}", color=WHITE).scale(0.53).move_to(RIGHT * 3.0 + DOWN * 0.25)
        right_value = MathTex(r"R_6=368.9\,\mathrm{kWh}", color=RED).scale(0.53).move_to(RIGHT * 3.0 + UP * 0.62)
        self.wait_for_phrase("369", fragment=2)
        self.play_cue(FadeIn(right, lag_ratio=0.12), Write(right_value), run_time=0.85)
        self.wait_for_phrase("kilovatios hora", fragment=2)
        self.play_cue(Write(units), run_time=0.5)
        self.wait_for_phrase("355", fragment=2)
        self.play_cue(Write(exact), run_time=0.65)
        n6 = txt("n=6 · Δt=1 h", 17, MUTED).move_to(RIGHT * 3.0 + UP * 1.95)
        self.play_cue(FadeIn(n6), run_time=0.4)
        self.play_cue(Indicate(exact, color=MINT), run_time=0.45)
        fine = rects(axes, p, 6, 12, 26, "left", MINT, 0.18, 0.55)
        n26 = VGroup(
            txt("n=26 intervalos · 27 lecturas", 16, MINT, weight=BOLD),
            txt("error relativo de L y R < 1%", 15, MINT),
        ).arrange(DOWN, buff=0.07).move_to(RIGHT * 3.0 + UP * 1.95)
        # Increase the sampling density when the narration discusses accuracy
        # versus measurement cost, then return to six intervals for comparison.
        self.wait_for_phrase("26 intervalos", fragment=2)
        cost = txt("MÁS MUESTRAS  →  MÁS RECURSOS", 15, AMBER, weight=BOLD).move_to(RIGHT * 3.05 + DOWN * 1.35)
        self.play_cue(FadeOut(left), FadeOut(right), FadeOut(left_value), FadeOut(right_value), FadeOut(n6),
                      FadeIn(fine, lag_ratio=0.018), FadeIn(n26), run_time=1.35)
        self.wait_for_phrase("más lecturas", fragment=2)
        self.play_cue(FadeIn(cost), run_time=0.35)
        # Trapezoidal rule: replace the step tops with straight chords between
        # adjacent measurements. This also works when sample spacing varies.
        def trapezoids_for(nodes):
            return VGroup(*[
                Polygon(axes.c2p(t0, 0), axes.c2p(t1, 0), axes.c2p(t1, p(t1)), axes.c2p(t0, p(t0)),
                        stroke_color=AMBER, stroke_width=1.7, fill_color=AMBER, fill_opacity=0.34)
                for t0, t1 in zip(nodes[:-1], nodes[1:])
            ])

        coarse_nodes = np.linspace(6, 12, 3)  # dos trapecios visibles antes del refinamiento
        coarse_trapezoids = trapezoids_for(coarse_nodes)
        trapezoids = trapezoids_for(np.linspace(6, 12, 5))
        trap_title = txt("REGLA DEL TRAPECIO", 16, AMBER, weight=BOLD).move_to(RIGHT * 3.12 + UP * 1.55)
        trap_caption = txt("cada tramo se aproxima con una recta", 14, WHITE).next_to(trap_title, DOWN, buff=0.16)
        trap_formula = MathTex(r"T=\sum_{i=1}^{n}\frac{t_i-t_{i-1}}{2}(P_{i-1}+P_i)", color=AMBER).scale(0.40).move_to(RIGHT * 3.12 + UP * 0.55)
        trap_result = MathTex(r"\approx348.5\,\mathrm{kWh}", color=AMBER).scale(0.55).next_to(trap_formula, DOWN, buff=0.12)
        trap_resolution = txt("n=2 · tres lecturas", 14, MUTED).next_to(trap_result, DOWN, buff=0.14)
        self.wait_for_phrase("El trapecio conecta", fragment=3)
        self.play_cue(FadeOut(fine), FadeOut(n26), FadeOut(cost), FadeOut(left_value), FadeOut(right_value),
                      FadeOut(exact), FadeOut(n6),
                      FadeIn(coarse_trapezoids, lag_ratio=0.12), FadeIn(trap_title), FadeIn(trap_caption),
                      Write(trap_formula), Write(trap_result), FadeIn(trap_resolution), run_time=0.9)
        self.wait_for_phrase("Si el ancho cambia", fragment=3)
        refined_trap_result = MathTex(r"\approx353.1\,\mathrm{kWh}", color=AMBER).scale(0.55).move_to(trap_result)
        refined_trap_resolution = txt("n=4 · cinco lecturas · menor error", 13, MINT).move_to(trap_resolution)
        self.play_cue(FadeOut(coarse_trapezoids), FadeIn(trapezoids, lag_ratio=0.08),
                      Transform(trap_result, refined_trap_result),
                      Transform(trap_resolution, refined_trap_resolution), run_time=0.85)

        # Simpson's rule fits a parabola through groups of three equally spaced
        # samples. The chosen illustrative signal is itself quadratic, so the
        # fit and area coincide exactly here.
        simpson_title = txt("REGLA DE SIMPSON", 16, MINT, weight=BOLD).move_to(RIGHT * 3.12 + UP * 1.55)
        simpson_caption = txt("parábola por cada tres puntos", 14, WHITE).next_to(simpson_title, DOWN, buff=0.16)
        simpson_formula = MathTex(r"S_2=\frac{\Delta t}{3}(P_0+4P_1+P_2)", color=MINT).scale(0.49)
        simpson_formula.move_to(RIGHT * 3.12 + UP * 0.55)
        simpson_result = MathTex(r"\approx354.6\,\mathrm{kWh}", color=MINT).scale(0.55)
        simpson_result.next_to(simpson_formula, DOWN, buff=0.14)
        simpson_note = txt("Δt = 3 h · n = 2", 14, MUTED).next_to(simpson_result, DOWN, buff=0.16)
        caution = txt("espaciamiento uniforme · número par de intervalos", 13, AMBER)
        caution.move_to(RIGHT * 3.12 + DOWN * 1.55)
        sample_three = VGroup(*[Dot(axes.c2p(t, p(t)), color=WHITE, radius=0.09) for t in (6, 9, 12)])
        fit_curve = axes.plot(p, x_range=[6, 12], color=MINT, stroke_width=6)
        exact_area = axes.get_area(curve, x_range=[6, 12], color=MINT, opacity=0.13)
        simpson_rectangles = rects(axes, p, 6, 12, 2, "left", AMBER, 0.26, 1.25)
        self.wait_for_phrase("Simpson ajusta", fragment=3)
        # Begin with coarse rectangles, then lay the fitted parabola over them
        # in a contrasting stroke so their exact coincidence is visible.
        muted_curve = curve.copy().set_stroke(color="#7890A5", width=2.6)
        self.play_cue(FadeOut(trapezoids), FadeOut(trap_title), FadeOut(trap_caption),
                      FadeOut(trap_formula), FadeOut(trap_result), FadeOut(trap_resolution),
                      FadeIn(simpson_rectangles, lag_ratio=0.12), FadeIn(sample_three),
                      Transform(curve, muted_curve), FadeIn(simpson_title), FadeIn(simpson_caption),
                      Write(simpson_formula), run_time=0.9)
        self.play_cue(Create(fit_curve), run_time=0.65)
        self.wait_for_phrase("curva suave", fragment=3)
        self.play_cue(FadeOut(simpson_rectangles), FadeIn(exact_area),
                      Indicate(fit_curve, color=MINT, scale_factor=1.02),
                      FadeIn(simpson_note), FadeIn(caution), run_time=0.65)
        self.wait_for_phrase("recupera el valor exacto", fragment=3)
        self.play_cue(Write(simpson_result), run_time=0.55)

        # Composite Simpson: six equal subintervals create three overlapping
        # quadratic arcs, each fitted through a group of three samples.
        composite_samples = np.arange(6, 13, 1)
        smooth_points = VGroup(*[
            Dot(axes.c2p(t, p(t)), color=WHITE, radius=0.052) for t in composite_samples
        ])
        smooth_arcs = VGroup()
        for start in (6, 8, 10):
            xs = np.array([start, start + 1, start + 2], dtype=float)
            ys = np.array([p(x) for x in xs])
            coeff = np.polyfit(xs, ys, 2)
            smooth_arcs.add(axes.plot(lambda x, c=coeff: np.polyval(c, x),
                                      x_range=[start, start + 2], color=MINT, stroke_width=5.5))
        composite_label = txt("n=6 · siete lecturas · tres parábolas", 14, MINT, weight=BOLD)
        composite_label.move_to(RIGHT * 3.12 + DOWN * 0.7)
        composite_title = txt("SIMPSON COMPUESTO", 16, MINT, weight=BOLD).move_to(RIGHT * 3.12 + UP * 1.55)
        composite_formula = MathTex(
            r"S_6=\frac{\Delta t}{3}\sum_{k=1}^{3}(P_{2k-2}+4P_{2k-1}+P_{2k})",
            color=MINT).scale(0.43).move_to(RIGHT * 3.12 + UP * 0.08)
        self.wait_for_phrase("Ahora Simpson compuesto", fragment=3)
        self.play_cue(FadeOut(simpson_result), FadeOut(simpson_note),
                      FadeOut(simpson_formula), Transform(simpson_title, composite_title), run_time=0.45)
        self.wait_for_phrase("por cada tres puntos", fragment=3)
        self.play_cue(FadeIn(smooth_arcs, lag_ratio=0.16), Write(composite_formula),
                      FadeIn(composite_label), run_time=1.0)

        # Contrast Simpson on a smooth quadratic with a hypothetical narrow,
        # abrupt peak. A coarse panel misses the peak between its samples;
        # twelve subintervals add samples around it and follow the change.
        spiky = lambda t: p(t) - 5 + 12 * np.exp(-((t - 7.5) / 0.38) ** 2)
        spike_curve = axes.plot(spiky, x_range=[6, 12], color=RED, stroke_width=5.5)
        coarse_fit = axes.plot(lambda t: p(t) - 5, x_range=[6, 12], color=MINT, stroke_width=4.5)
        coarse_points = VGroup(*[
            Dot(axes.c2p(t, spiky(t)), color=WHITE, radius=0.09) for t in (6, 9, 12)
        ])
        missed_label = txt("n=2 · el pico queda entre las muestras", 14, AMBER, weight=BOLD)
        missed_label.move_to(RIGHT * 3.12 + DOWN * 0.7)
        coarse_formula = MathTex(r"S_2=\frac{\Delta t}{3}(P_0+4P_1+P_2)", color=MINT)
        coarse_formula.scale(0.43).move_to(RIGHT * 3.12 + UP * 0.08)
        real_legend = VGroup(
            Line(LEFT * 0.12, RIGHT * 0.12, color=RED, stroke_width=4),
            txt("señal con pico", 11.5, WHITE),
        ).arrange(RIGHT, buff=0.08).move_to(RIGHT * 5.55 + DOWN * 0.10)
        fit_legend = VGroup(
            Line(LEFT * 0.12, RIGHT * 0.12, color=MINT, stroke_width=4),
            txt("ajuste de Simpson", 11.5, WHITE),
        ).arrange(RIGHT, buff=0.08).move_to(RIGHT * 5.55 + DOWN * 0.42)
        self.wait_for_phrase("Cambiamos", fragment=4)
        self.play_cue(FadeOut(composite_formula), FadeOut(composite_label),
                      FadeOut(simpson_result), FadeOut(composite_title), FadeOut(caution), run_time=0.35)
        self.wait_for_phrase("señal con un pico", fragment=4)
        self.play_cue(FadeOut(exact_area), FadeOut(fit_curve), FadeOut(smooth_points), FadeOut(smooth_arcs),
                      Transform(curve, spike_curve), Transform(sample_three, coarse_points), run_time=0.75)
        # Explicitly remove the previous seven-point smooth-curve samples;
        # otherwise their faded transition can read as measurements floating
        # above the new signal in some renderers.
        self.remove(smooth_points, smooth_arcs)
        self.wait_for_phrase("Una parábola", fragment=4)
        self.play_cue(Write(coarse_formula), FadeIn(coarse_fit), FadeIn(real_legend), FadeIn(fit_legend),
                      FadeIn(missed_label), run_time=0.7)

        refined_samples = np.linspace(6, 12, 13)
        refined_points = VGroup(*[
            Dot(axes.c2p(t, spiky(t)), color=WHITE, radius=0.055) for t in refined_samples
        ])
        refined_arcs = VGroup()
        for start in np.arange(6, 12, 1):
            xs = np.array([start, start + 0.5, start + 1], dtype=float)
            ys = np.array([spiky(x) for x in xs])
            coeff = np.polyfit(xs, ys, 2)
            refined_arcs.add(axes.plot(lambda x, c=coeff: np.polyval(c, x),
                                       x_range=[start, start + 1], color=MINT, stroke_width=5.5))
        refined_label = txt("n=12 · más muestras siguen mejor el pico", 14, MINT, weight=BOLD)
        refined_label.move_to(RIGHT * 3.12 + DOWN * 0.7)
        refined_formula = MathTex(
            r"S_{12}=\frac{\Delta t}{3}\sum_{k=1}^{6}(P_{2k-2}+4P_{2k-1}+P_{2k})",
            color=MINT).scale(0.43).move_to(RIGHT * 3.12 + UP * 0.08)
        limitation = txt("con picos o ruido, revisa los datos", 13, AMBER)
        limitation.move_to(RIGHT * 3.12 + DOWN * 1.55)
        self.wait_for_phrase("Al pasar de 6 a 12", fragment=4)
        self.play_cue(FadeOut(coarse_formula), FadeOut(caution), run_time=0.35)
        self.wait_for_phrase("a 12 intervalos", fragment=4)
        self.play_cue(FadeOut(coarse_fit), FadeOut(sample_three), FadeOut(missed_label),
                      FadeIn(refined_points, lag_ratio=0.08), FadeIn(refined_arcs, lag_ratio=0.16),
                      Write(refined_formula), FadeIn(refined_label),
                      run_time=0.9)
        self.wait_for_phrase("picos o ruido", fragment=4)
        self.play_cue(FadeIn(limitation), run_time=0.45)
        self.finish_voice(voice)


class TanqueCondicionInicial(Narrated):
    number = 7

    def construct(self):
        voice = self.start_voice()
        q = lambda t: 14 - (6583 / 3885) * t + (554 / 3885) * t * t - (t ** 4) / 7770
        q_axes, q_labels = graph_frame("CAUDAL POSITIVO · EL NIVEL SUBE CADA VEZ MÁS DESPACIO",
                                       "tiempo t (h)", "caudal q(t) (m³/h)",
                                       [0, 7, 1], [0, 16, 4], 6.8, 3.35)
        q_axes.shift(LEFT * 2.1 + DOWN * 0.05)
        shift_axis_labels(q_labels, LEFT * 2.1 + DOWN * 0.05)
        q_graph = q_axes.plot(q, x_range=[0, 6], color=CYAN, stroke_width=4)
        disclaimer = txt("MODELO ILUSTRATIVO · 0 ≤ t ≤ 6 h", 14, MUTED)
        disclaimer.next_to(q_labels[0], DOWN, buff=0.1).align_to(q_labels[0], LEFT)
        ticks = VGroup(
            txt("0", 16, WHITE).next_to(q_axes.c2p(0, 0), DOWN, buff=0.08),
            txt("6", 16, WHITE).next_to(q_axes.c2p(6, 0), DOWN, buff=0.08),
        )
        mini_shell = RoundedRectangle(width=1.35, height=3.0, corner_radius=0.12,
                                      color="#6990A8", fill_color=PANEL, fill_opacity=0.35,
                                      stroke_width=2.7).move_to(RIGHT * 4.25 + DOWN * 0.35)
        scale = 0.0175
        h0 = 0.75
        mini_water = Rectangle(width=1.02, height=h0, stroke_width=0,
                               fill_color=CYAN, fill_opacity=0.7)
        mini_water.move_to([mini_shell.get_center()[0], mini_shell.get_bottom()[1] + 0.14 + h0 / 2, 0])
        mini_caption = txt("V₀ = 50 m³", 15, AMBER, weight=BOLD).next_to(mini_shell, DOWN, buff=0.12)
        pipe = Line([4.25, 2.25, 0], [4.25, 1.55, 0], color=MINT, stroke_width=4)
        drops = VGroup(*[Dot([4.25 + 0.08 * np.sin(i), 2.15 - i * 0.24, 0], color=AMBER, radius=0.055)
                         for i in range(4)])
        self.play_cue(FadeIn(q_labels), Create(q_axes), Create(q_graph), FadeIn(disclaimer), FadeIn(ticks),
                      Create(mini_shell), FadeIn(mini_water), FadeIn(mini_caption), run_time=1.3)
        self.play_cue(Create(pipe), FadeIn(drops, lag_ratio=0.12), run_time=0.55)
        rate_dot = Dot(q_axes.c2p(0, q(0)), color=AMBER, radius=0.09)
        self.add(rate_dot)
        self.wait_for_phrase("Durante 6 horas")
        self.play_cue(MoveAlongPath(rate_dot, q_graph), run_time=5.3, rate_func=linear)
        # Show the accumulation only when the narration says the incoming water
        # keeps raising the level, more slowly as the inflow falls.
        first_rise = 0.38
        self.wait_for_phrase("el agua aún entra")
        self.play_cue(mini_water.animate.stretch_to_fit_height(h0 + first_rise).move_to(
            mini_water.get_center() + UP * (first_rise / 2)),
            run_time=1.1, rate_func=rate_functions.ease_out_cubic)

        # The shaded area is the volume added; the tank level follows the
        # cumulative inflow while the narration distinguishes it from V_0.
        exact_area = q_axes.get_area(q_graph, x_range=[0, 6], color=MINT, opacity=0.25)
        change_formula = MathTex(r"\Delta V=\int_0^6q(t)\,dt\approx63.6\,\mathrm{m^3}", color=MINT)
        change_formula.scale(0.44).move_to(RIGHT * 1.8 + UP * 2.15)
        self.wait_for_phrase("Este modelo añade")
        self.play_cue(FadeIn(exact_area), Write(change_formula), run_time=0.75)
        remaining_rise = 63.6 * scale - first_rise
        self.wait_for_phrase("64 metros cúbicos")
        self.play_cue(mini_water.animate.stretch_to_fit_height(h0 + 63.6 * scale).move_to(
            mini_water.get_center() + UP * (remaining_rise / 2)), run_time=1.8,
            rate_func=rate_functions.ease_out_cubic)
        # Compare only the two initial volumes named by the narration, in spoken order.
        positions, initial = [-2.25, 2.25], [50, 20]
        tanks, waters, captions = VGroup(), VGroup(), VGroup()
        for x, v0 in zip(positions, initial):
            shell = RoundedRectangle(width=1.7, height=3.25, corner_radius=0.12,
                                     color="#6990A8", fill_color=PANEL, fill_opacity=0.35, stroke_width=3)
            shell.move_to([x, -0.35, 0])
            h = 0.42 + (v0 - 20) * scale
            water = Rectangle(width=1.34, height=h, stroke_width=0,
                               fill_color=CYAN, fill_opacity=0.68)
            water.move_to([x, shell.get_bottom()[1] + 0.16 + h / 2, 0])
            cap = txt(f"V₀ = {v0} m³", 17, AMBER).next_to(shell, DOWN, buff=0.12)
            tanks.add(shell); waters.add(water); captions.add(cap)
        self.wait_for_phrase("Si empezamos con 50")
        self.play_cue(FadeOut(VGroup(q_axes, q_labels, q_graph, disclaimer, ticks, mini_shell, mini_water,
                                     mini_caption, pipe, drops, rate_dot, exact_area, change_formula)), run_time=0.6)
        self.play_cue(LaggedStart(*[Create(t) for t in tanks], lag_ratio=0.12),
                      LaggedStart(*[FadeIn(w) for w in waters], lag_ratio=0.12), FadeIn(captions),
                      run_time=0.9)
        # Each tank receives the same modeled increment, so the final levels differ.
        added_height = 63.6 * scale
        self.wait_for_phrase("termina cerca de 114")
        self.play_cue(waters[0].animate.stretch_to_fit_height(waters[0].height + added_height).move_to(
            [waters[0].get_center()[0], waters[0].get_center()[1] + added_height / 2, 0]),
            run_time=1.0, rate_func=rate_functions.ease_in_out_sine)
        finals = [113.6, 83.6]
        final_labels = VGroup(*[txt(f"V(6) = {v:.1f} m³", 17, MINT, weight=BOLD)
                                .next_to(shell, UP, buff=0.12) for v, shell in zip(finals, tanks)])
        formula = MathTex(r"V(6)=V_0+\int_0^6q(t)\,dt", color=WHITE).scale(0.78).to_edge(UP, buff=0.45)
        self.wait_for_phrase("114")
        self.play_cue(FadeIn(final_labels[0]), run_time=0.5)
        self.wait_for_phrase("cerca de 84")
        self.play_cue(waters[1].animate.stretch_to_fit_height(waters[1].height + added_height).move_to(
            [waters[1].get_center()[0], waters[1].get_center()[1] + added_height / 2, 0]),
            run_time=1.0, rate_func=rate_functions.ease_in_out_sine)
        self.play_cue(FadeIn(final_labels[1]), run_time=0.5)
        same_change = MathTex(r"\Delta V=63.6\,\mathrm{m^3}\quad\text{en ambos tanques}", color=AMBER).scale(0.48)
        same_change.to_edge(DOWN, buff=0.35)
        self.wait_for_phrase("misma cantidad", fragment=2)
        self.play_cue(Write(formula), Write(same_change), run_time=0.75)
        self.play_cue(Indicate(final_labels, color=MINT), Indicate(same_change, color=AMBER), run_time=0.65)
        self.finish_voice(voice)


class PoblacionNoMonotona(Narrated):
    number = 8

    def construct(self):
        voice = self.start_voice()
        axes, labels = graph_frame("CASO 3 · ¿QUÉ DEJAN FUERA ESTAS SUMAS?", "tiempo (años)",
                                   "tasa neta", [0, 9, 2], [0, 45, 10], 6.7, 3.25)
        axes.shift(LEFT * 2.05 + DOWN * 0.15)
        shift_axis_labels(labels, LEFT * 2.05 + DOWN * 0.15)
        rate = lambda t: 30 * t * np.exp(-t / 2)
        graph = axes.plot(rate, x_range=[0, 8], color=CYAN, stroke_width=4)
        illustrative = txt("MODELO ILUSTRATIVO", 14, MUTED).to_edge(UP, buff=0.75)
        self.play_cue(FadeIn(labels), Create(axes), FadeIn(illustrative), run_time=0.85)
        self.wait_for_phrase("primero sube")
        self.play_cue(Create(graph), run_time=1.65)
        left = rects(axes, rate, 0, 8, 6, "left", AMBER, 0.4, 1.1)
        right = rects(axes, rate, 0, 8, 6, "right", RED, 0.18, 1.0)
        values = VGroup(MathTex(r"L_6\approx101.5", color=AMBER),
                        MathTex(r"R_6\approx107.4", color=RED),
                        MathTex(r"\text{Exacto}\approx109.0", color=MINT)).arrange(DOWN, buff=0.16).scale(0.68)
        values.move_to(RIGHT * 4.45 + UP * 1.13)
        partition_note = VGroup(txt("0–8 años · n=6", 14, MUTED),
                                MathTex(r"\Delta t=\frac{4}{3}\;\text{a\~nos}", color=MUTED).scale(0.5))
        partition_note.arrange(DOWN, buff=0.08).move_to(RIGHT * 4.15 + DOWN * 1.8)
        self.wait_for_phrase("6 intervalos", fragment=1)
        self.play_cue(FadeIn(partition_note), run_time=0.5)
        self.wait_for_phrase("sumas izquierda")
        self.play_cue(FadeIn(left, lag_ratio=0.12), run_time=0.8)
        self.wait_for_phrase("derecha")
        self.play_cue(FadeIn(right, lag_ratio=0.1), run_time=0.8)
        self.wait_for_phrase("102", fragment=1)
        self.play_cue(Write(values[0]), run_time=0.55)
        self.wait_for_phrase("107", fragment=1)
        self.play_cue(Write(values[1]), run_time=0.55)
        self.wait_for_phrase("109", fragment=1)
        self.play_cue(Write(values[2]), run_time=0.55)
        self.play_cue(Indicate(values[0], color=AMBER), Indicate(values[1], color=RED),
                      Indicate(values[2], color=MINT), run_time=0.55)
        axis = NumberLine(x_range=[95, 112, 1], length=4.25, color=MUTED, include_numbers=True,
                          numbers_to_include=[95, 100, 105], font_size=17, include_tip=True)
        axis.move_to(RIGHT * 4.15 + DOWN * 0.85)
        marks = VGroup(*[Dot(axis.n2p(x), color=c, radius=0.075) for x, c in [(101.5, AMBER), (107.4, RED), (109, WHITE)]])
        mark_labels = VGroup(MathTex(r"L_6", color=AMBER).scale(0.43).next_to(axis.n2p(101.5), UP, buff=0.08),
                             MathTex(r"R_6", color=RED).scale(0.43).next_to(axis.n2p(107.4), UP, buff=0.08),
                             MathTex(r"109", color=MINT).scale(0.5).next_to(axis.n2p(109), DOWN, buff=0.1))
        self.wait_for_phrase("ambas quedaron por debajo", fragment=1)
        self.play_cue(Create(axis), FadeIn(marks), FadeIn(mark_labels), run_time=0.7)
        self.wait_for_phrase("pico ocurrió", fragment=1)
        peak = Dot(axes.c2p(2, rate(2)), color=AMBER, radius=0.11)
        peak_note = txt("el máximo queda entre lecturas", 15, AMBER, weight=BOLD).move_to(LEFT * 2.3 + UP * 1.2)
        self.play_cue(FadeIn(peak), FadeIn(peak_note), run_time=0.55)
        self.play_cue(Indicate(left, color=AMBER), Indicate(right, color=RED), run_time=0.7)
        start = txt("0–8 años · n=6", 15, MUTED)
        endpoints = VGroup(txt("0", 16, WHITE), txt("8", 16, WHITE))
        endpoints[0].next_to(axes.c2p(0, 0), DOWN, buff=0.1)
        endpoints[1].next_to(axes.c2p(8, 0), DOWN, buff=0.1)
        self.play_cue(FadeIn(endpoints), run_time=0.3)
        initial = MathTex(r"N_0=250", color=AMBER).scale(0.58)
        final = MathTex(r"N(8)\approx359\;\mathrm{ind.}", color=MINT).scale(0.56)
        initial.move_to(RIGHT * 4.15 + DOWN * 1.72)
        final.move_to(RIGHT * 4.15 + DOWN * 2.42)
        self.wait_for_phrase("250 individuos", fragment=2)
        # The partition note has served its purpose; clear it before showing the initial value.
        self.play_cue(FadeOut(partition_note), run_time=0.25)
        self.play_cue(Write(initial), run_time=0.4)
        self.wait_for_phrase("terminamos cerca de 359", fragment=2)
        self.play_cue(Write(final), run_time=0.6)
        final_rule = MathTex(r"N(8)=N_0+\int_0^8r(t)\,dt", color=WHITE).scale(0.65)
        final_rule.to_edge(DOWN, buff=0.3)
        self.play_cue(Write(final_rule), run_time=0.6)
        self.play_cue(Indicate(final, color=MINT), Indicate(initial, color=AMBER), run_time=0.6)
        self.finish_voice(voice)


class CierreAplicacionesLaboratorio(Narrated):
    number = 9

    def construct(self):
        voice = self.start_voice()
        title = txt("TRES CASOS · UNA MISMA ESTRUCTURA", 23, MUTED, weight=SEMIBOLD).to_edge(UP, buff=0.35)
        self.play_cue(FadeIn(title), run_time=0.45)
        names = ["ELECTRICIDAD", "TANQUE", "POBLACIÓN"]
        rates = [r"P(t)\;[\mathrm{kW}]", r"q(t)\;[\mathrm{m^3/h}]", r"r(t)\;[\mathrm{ind/a\tilde{n}o}]"]
        totals = [r"E_0+\Delta E\;[\mathrm{kWh}]", r"V_0+\Delta V\;[\mathrm{m^3}]", r"N_0+\Delta N\;[\mathrm{ind}]"]
        colors = [CYAN, CYAN, CYAN]
        cards = VGroup()
        for i, (name, rate, total, color) in enumerate(zip(names, rates, totals, colors)):
            box = RoundedRectangle(width=3.25, height=2.35, corner_radius=0.14, color="#385970",
                                   fill_color=PANEL, fill_opacity=1)
            box.shift(LEFT * 3.65 + RIGHT * i * 3.65 + UP * 0.48)
            head = txt(name, 17, color, weight=SEMIBOLD).move_to(box.get_top() + DOWN * 0.32)
            rm = MathTex(rate, color=WHITE).scale(0.62).move_to(box.get_center() + UP * 0.18)
            arr = Arrow(box.get_left() + RIGHT * 0.55 + DOWN * 0.18,
                        box.get_right() + LEFT * 0.55 + DOWN * 0.18, color=color, stroke_width=2.3,
                        max_tip_length_to_length_ratio=0.16)
            tm = MathTex(total, color=color).scale(0.57).move_to(box.get_bottom() + UP * 0.32)
            cards.add(VGroup(box, head, rm, arr, tm))
        self.play_cue(LaggedStart(*[FadeIn(c, shift=0.12 * UP) for c in cards], lag_ratio=0.1), run_time=1.1)
        self.wait_for_phrase("Electricidad")
        self.play_cue(Indicate(cards[0][4], color=CYAN, scale_factor=1.05), run_time=0.28)
        self.wait_for_phrase("agua")
        self.play_cue(Indicate(cards[1][4], color=CYAN, scale_factor=1.05), run_time=0.28)
        self.wait_for_phrase("movimiento")
        self.play_cue(Indicate(cards[2][4], color=CYAN, scale_factor=1.05), run_time=0.28)
        integral = MathTex(r"Q(b)=Q(a)+", r"\int_a^b r(t)\,dt", color=WHITE).scale(0.9)
        integral.set_color_by_tex("Q(a)", MINT)
        integral.set_color_by_tex(r"\int", CYAN)
        integral.move_to(UP * 2.35)
        self.wait_for_phrase("La cantidad final")
        self.play_cue(Write(integral), run_time=0.7)
        self.wait_for_phrase("idea laboratorio")
        self.play_cue(FadeOut(VGroup(cards, title, integral)), run_time=0.45)
        lab = txt("LABORATORIO · f(x)=x²+1", 20, MUTED, weight=SEMIBOLD).to_edge(UP, buff=0.32)
        axes = Axes(x_range=[-1, 2.25, 0.5], y_range=[0, 6.5, 1], x_length=7.1, y_length=3.55,
                    axis_config={"color": "#58758D", "stroke_width": 2, "include_tip": True}, tips=True)
        axes.shift(DOWN * 0.45 + LEFT * 0.7)
        f = lambda x: x * x + 1
        graph = axes.plot(f, x_range=[-1, 2], color=CYAN, stroke_width=4)
        labels = VGroup(txt("x", 16, MUTED).next_to(axes.x_axis, DOWN, buff=0.1),
                        txt("f(x)", 16, MUTED).rotate(PI / 2).next_to(axes.y_axis, LEFT, buff=0.08))
        self.play_cue(FadeIn(lab), Create(axes), FadeIn(labels), Create(graph), run_time=1.2)
        left_rectangles = rects(axes, f, -1, 2, 6, "left", AMBER, 0.4, 1.0)
        self.wait_for_phrase("seis rectángulos", fragment=1)
        self.play_cue(FadeIn(left_rectangles, lag_ratio=0.08), run_time=0.8)
        dx = MathTex(r"\Delta x=\frac{2-(-1)}6=0.5", color=WHITE).scale(0.56).to_edge(DOWN, buff=0.62)
        left_sum = MathTex(r"L_6=5.375", color=AMBER).scale(0.65).to_edge(DOWN, buff=0.25)
        self.wait_for_phrase("ancho de medio", fragment=1)
        self.play_cue(Write(dx), run_time=0.55)
        right_rectangles = rects(axes, f, -1, 2, 6, "right", RED, 0.16, 0.9)
        exact = MathTex(r"\int_{-1}^{2}(x^2+1)\,dx=6", color=MINT).scale(0.62).move_to(RIGHT * 4.45 + UP * 1.6)
        right_sum = MathTex(r"R_6=6.875", color=RED).scale(0.62).move_to(RIGHT * 4.45 + UP * 0.75)
        midpoint_rectangles = rects(axes, f, -1, 2, 6, "mid", MINT, 0.32, 0.9)
        midpoint_sum = MathTex(r"M_6=5.9375", color=MINT).scale(0.62).move_to(RIGHT * 4.45 + DOWN * 0.08)
        midpoint_points = VGroup(*[
            Dot(axes.c2p(x, f(x)), radius=0.065, color=MINT, stroke_color=BG, stroke_width=1.5)
            for x in [-0.75, -0.25, 0.25, 0.75, 1.25, 1.75]
        ])
        midpoint_tag = txt("PUNTO MEDIO · MUESTRA EN CADA CENTRO", 13, MINT, weight=SEMIBOLD)
        midpoint_tag.move_to(UP * 2.08)
        self.wait_for_phrase("5.4", fragment=1)
        self.play_cue(Write(left_sum), run_time=0.5)
        self.wait_for_phrase("valor exacto", fragment=1)
        self.play_cue(Write(exact), run_time=0.6)
        self.wait_for_phrase("la derecha", fragment=1)
        self.play_cue(FadeIn(right_rectangles, lag_ratio=0.08), run_time=0.75)
        self.wait_for_phrase("6.9", fragment=1)
        self.play_cue(Write(right_sum), run_time=0.5)
        self.play_cue(Indicate(left_sum, color=AMBER), Indicate(exact, color=MINT),
                      Indicate(right_sum, color=RED), run_time=0.55)
        self.wait_for_phrase("centro de cada tramo", fragment=2)
        self.play_cue(FadeOut(right_rectangles), Transform(left_rectangles, midpoint_rectangles),
                      FadeIn(midpoint_sum), FadeIn(midpoint_points), FadeIn(midpoint_tag), run_time=0.75)
        prompt = VGroup(
            txt("Si duplicas n, ¿qué pasa con", 16, CYAN, weight=BOLD),
            MathTex(r"\Delta x\quad\text{y}\quad R_n-L_n?", color=CYAN).scale(0.56),
        ).arrange(DOWN, buff=0.08).move_to(RIGHT * 4.2 + DOWN * 1.0)
        self.wait_for_phrase("Si duplicas", fragment=3)
        self.play_cue(FadeIn(prompt), run_time=0.5)
        refined_left = rects(axes, f, -1, 2, 12, "left", AMBER, 0.22, 0.65)
        refine_note = VGroup(txt("n=12", 17, MINT, weight=BOLD),
                             MathTex(r"\Delta x=0.25", color=MINT).scale(0.58),
                             txt("Explóralo en el simulador", 15, WHITE)).arrange(DOWN, buff=0.1)
        refine_note.move_to(RIGHT * 4.2 + DOWN * 1.9)
        self.wait_for_phrase("simulador", fragment=4)
        self.play_cue(FadeOut(left_rectangles), FadeOut(midpoint_points), FadeOut(midpoint_tag),
                      FadeIn(refined_left, lag_ratio=0.02),
                      FadeIn(refine_note), run_time=0.6)
        # Leave the lower edge free: it shares space with the x-axis labels and
        # the previous left/right sums during the final transition.
        rail = txt("MEDIMOS  →  PARTIMOS  →  SUMAMOS  →  DECIDIMOS", 17, WHITE, weight=BOLD).move_to(UP * 2.35)
        self.wait_for_phrase("medimos", fragment=4)
        self.play_cue(FadeOut(VGroup(dx, left_sum, right_sum, midpoint_sum, exact, prompt)),
                      FadeIn(rail), run_time=0.55)
        self.finish_voice(voice)


SCENES = [ViajeConstante, MapaAplicaciones, PartirElTiempo, BrechaSeCierra,
          IntegralDefinida, DemandaElectrica, TanqueCondicionInicial,
          PoblacionNoMonotona, CierreAplicacionesLaboratorio]
