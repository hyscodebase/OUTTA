from pathlib import Path

import numpy as np
from manim import *
from pydub import AudioSegment


BG = "#07111F"
PANEL = "#0F2135"
PANEL_2 = "#132A42"
INK = "#F6FAFF"
MUTED = "#94A9C2"
GRID = "#1B3550"
TELEGRAM = "#2AABEE"
ARDUINO = "#00BFA5"
PURPLE = "#9B7BFF"
GREEN = "#48E89B"
YELLOW = "#FFD166"
ORANGE = "#FF9F5A"
RED = "#FF6B7A"
FONT = "Apple SD Gothic Neo"


def txt(content, size=34, color=INK, weight=NORMAL, **kwargs):
    return Text(
        content,
        font=FONT,
        font_size=size,
        color=color,
        weight=weight,
        line_spacing=0.9,
        **kwargs,
    )


def card(width, height, radius=0.22, fill=PANEL, stroke=GRID, stroke_width=1.5):
    return RoundedRectangle(
        width=width,
        height=height,
        corner_radius=radius,
        fill_color=fill,
        fill_opacity=1,
        stroke_color=stroke,
        stroke_width=stroke_width,
    )


def paper_plane(scale=1.0, color=TELEGRAM):
    plane = Polygon(
        [-0.55, -0.18, 0],
        [0.58, 0.34, 0],
        [0.18, -0.48, 0],
        [-0.02, -0.12, 0],
        color=color,
        fill_color=color,
        fill_opacity=1,
        stroke_width=0,
    )
    cut = Polygon(
        [-0.02, -0.12, 0],
        [0.58, 0.34, 0],
        [0.10, -0.02, 0],
        color=BG,
        fill_color=BG,
        fill_opacity=1,
        stroke_width=0,
    )
    return VGroup(plane, cut).scale(scale)


def person_shape(scale=1.0, color="#DDE8F5"):
    head = Circle(radius=0.22, fill_color=color, fill_opacity=1, stroke_width=0)
    torso = RoundedRectangle(
        width=0.62,
        height=0.98,
        corner_radius=0.25,
        fill_color=color,
        fill_opacity=1,
        stroke_width=0,
    ).next_to(head, DOWN, buff=0.10)
    left_leg = RoundedRectangle(
        width=0.22,
        height=0.72,
        corner_radius=0.1,
        fill_color=color,
        fill_opacity=1,
        stroke_width=0,
    ).next_to(torso, DOWN, buff=0.02).shift(LEFT * 0.17)
    right_leg = left_leg.copy().shift(RIGHT * 0.34)
    return VGroup(head, torso, left_leg, right_leg).scale(scale)


def photo_card(width=3.2, height=2.45, detected=False, label="사람 92% · 예시"):
    frame = card(width, height, radius=0.18, fill="#17304A", stroke="#244766")
    ground = Rectangle(
        width=width - 0.14,
        height=height * 0.34,
        fill_color="#244E58",
        fill_opacity=1,
        stroke_width=0,
    ).align_to(frame, DOWN).shift(UP * 0.07)
    sun = Circle(
        radius=0.18,
        fill_color=YELLOW,
        fill_opacity=0.9,
        stroke_width=0,
    ).move_to(frame.get_corner(UR) + LEFT * 0.48 + DOWN * 0.45)
    hill_a = Polygon(
        frame.get_corner(DL) + RIGHT * 0.07 + UP * 0.73,
        frame.get_bottom() + LEFT * 0.45 + UP * 1.28,
        frame.get_bottom() + RIGHT * 0.35 + UP * 0.73,
        fill_color="#286071",
        fill_opacity=1,
        stroke_width=0,
    )
    hill_b = Polygon(
        frame.get_bottom() + LEFT * 0.05 + UP * 0.73,
        frame.get_bottom() + RIGHT * 0.72 + UP * 1.08,
        frame.get_corner(DR) + LEFT * 0.07 + UP * 0.73,
        fill_color="#315F78",
        fill_opacity=1,
        stroke_width=0,
    )
    person = person_shape(scale=0.78, color="#E8F1FA").move_to(frame.get_center() + DOWN * 0.15)
    scene = VGroup(frame, ground, sun, hill_a, hill_b, person)

    if not detected:
        return scene

    bbox = RoundedRectangle(
        width=0.94,
        height=2.02,
        corner_radius=0.08,
        stroke_color=GREEN,
        stroke_width=4,
        fill_opacity=0,
    ).move_to(person.get_center() + UP * 0.03)
    tag_bg = RoundedRectangle(
        width=1.72,
        height=0.38,
        corner_radius=0.10,
        fill_color=GREEN,
        fill_opacity=1,
        stroke_width=0,
    ).next_to(bbox, UP, buff=-0.02).align_to(bbox, LEFT)
    tag = txt(label, size=18, color=BG, weight=BOLD).move_to(tag_bg)
    return VGroup(scene, bbox, tag_bg, tag)


def phone(detected=True, scale=1.0):
    shell = RoundedRectangle(
        width=3.28,
        height=5.72,
        corner_radius=0.42,
        fill_color="#091522",
        fill_opacity=1,
        stroke_color="#45617C",
        stroke_width=2,
    )
    screen = RoundedRectangle(
        width=2.98,
        height=5.40,
        corner_radius=0.32,
        fill_color="#10243A",
        fill_opacity=1,
        stroke_width=0,
    ).move_to(shell)
    header = RoundedRectangle(
        width=2.98,
        height=0.88,
        corner_radius=0.28,
        fill_color="#173653",
        fill_opacity=1,
        stroke_width=0,
    ).align_to(screen, UP)
    avatar = Circle(
        radius=0.23,
        fill_color=TELEGRAM,
        fill_opacity=1,
        stroke_width=0,
    ).move_to(header.get_left() + RIGHT * 0.42)
    mini_plane = paper_plane(scale=0.22, color=INK).move_to(avatar)
    bot_name = txt("사람 탐지 봇", size=22, weight=BOLD).next_to(avatar, RIGHT, buff=0.20)
    online = txt("Arduino Q 연결됨", size=14, color=GREEN).next_to(bot_name, DOWN, buff=0.03).align_to(bot_name, LEFT)
    photo = photo_card(width=2.46, height=2.0, detected=detected).move_to(screen.get_center() + UP * 0.25)
    bubble = RoundedRectangle(
        width=2.46,
        height=0.52,
        corner_radius=0.16,
        fill_color="#1A3854",
        fill_opacity=1,
        stroke_width=0,
    ).next_to(photo, DOWN, buff=0.16)
    bubble_text = txt("분석이 완료되었습니다", size=17, color="#DCEBFA").move_to(bubble)
    input_box = RoundedRectangle(
        width=2.52,
        height=0.48,
        corner_radius=0.18,
        fill_color="#0B1B2C",
        fill_opacity=1,
        stroke_color="#29445E",
        stroke_width=1,
    ).align_to(screen, DOWN).shift(UP * 0.18)
    input_text = txt("메시지", size=15, color=MUTED).move_to(input_box).align_to(input_box, LEFT).shift(RIGHT * 0.18)
    phone_group = VGroup(
        shell,
        screen,
        header,
        avatar,
        mini_plane,
        bot_name,
        online,
        photo,
        bubble,
        bubble_text,
        input_box,
        input_text,
    )
    return phone_group.scale(scale)


def arduino_board(scale=1.0):
    pcb = RoundedRectangle(
        width=4.2,
        height=2.65,
        corner_radius=0.25,
        fill_color="#073C3B",
        fill_opacity=1,
        stroke_color=ARDUINO,
        stroke_width=2.4,
    )
    chip = RoundedRectangle(
        width=1.28,
        height=1.18,
        corner_radius=0.14,
        fill_color="#0A1723",
        fill_opacity=1,
        stroke_color="#38706D",
        stroke_width=1.5,
    ).move_to(pcb.get_center() + RIGHT * 0.30)
    chip_label = txt("AI", size=34, color=ARDUINO, weight=BOLD).move_to(chip)
    port = RoundedRectangle(
        width=0.62,
        height=0.78,
        corner_radius=0.08,
        fill_color="#A8BBC8",
        fill_opacity=1,
        stroke_width=0,
    ).align_to(pcb, LEFT).shift(RIGHT * 0.22)
    pin_top = VGroup(*[
        Circle(radius=0.055, fill_color=YELLOW, fill_opacity=1, stroke_width=0)
        for _ in range(11)
    ]).arrange(RIGHT, buff=0.16).move_to(pcb.get_top() + DOWN * 0.17)
    pin_bottom = pin_top.copy().move_to(pcb.get_bottom() + UP * 0.17)
    traces = VGroup(
        Line(port.get_right(), chip.get_left(), color="#2B827B", stroke_width=2),
        Line(chip.get_right(), pcb.get_right() + LEFT * 0.32, color="#2B827B", stroke_width=2),
        Line(chip.get_top(), chip.get_top() + UP * 0.42, color="#2B827B", stroke_width=2),
        Line(chip.get_bottom(), chip.get_bottom() + DOWN * 0.42, color="#2B827B", stroke_width=2),
    )
    title = txt("Arduino Q", size=27, color=INK, weight=BOLD).move_to(pcb.get_left() + RIGHT * 1.25 + UP * 0.62)
    status = VGroup(
        Circle(radius=0.055, fill_color=GREEN, fill_opacity=1, stroke_width=0),
        txt("ONLINE", size=14, color=GREEN, weight=BOLD),
    ).arrange(RIGHT, buff=0.09).move_to(pcb.get_left() + RIGHT * 1.23 + DOWN * 0.67)
    return VGroup(pcb, traces, port, chip, chip_label, pin_top, pin_bottom, title, status).scale(scale)


def pipeline_node(title, subtitle, accent, symbol):
    base = card(2.15, 1.60, radius=0.22, fill=PANEL, stroke="#203D59")
    accent_bar = RoundedRectangle(
        width=0.08,
        height=1.08,
        corner_radius=0.04,
        fill_color=accent,
        fill_opacity=1,
        stroke_width=0,
    ).align_to(base, LEFT).shift(RIGHT * 0.18)
    badge = Circle(
        radius=0.25,
        fill_color=accent,
        fill_opacity=0.14,
        stroke_color=accent,
        stroke_width=1.4,
    ).move_to(base.get_top() + DOWN * 0.43 + LEFT * 0.50)
    icon = txt(symbol, size=23, color=accent, weight=BOLD).move_to(badge)
    heading = txt(title, size=23, weight=BOLD).next_to(badge, RIGHT, buff=0.12)
    sub = txt(subtitle, size=16, color=MUTED).next_to(heading, DOWN, buff=0.17).align_to(heading, LEFT)
    return VGroup(base, accent_bar, badge, icon, heading, sub)


class ArduinoQChatbotFlow(Scene):
    def setup(self):
        self.camera.background_color = BG

    def begin_voice(self, filename):
        path = Path(__file__).parent / "narration" / filename
        if not path.exists():
            return self.time, 0
        self.add_sound(str(path))
        duration = len(AudioSegment.from_file(path)) / 1000
        return self.time, duration

    def finish_voice(self, token, padding=0.25):
        started, duration = token
        remaining = duration + padding - (self.time - started)
        if remaining > 0:
            self.wait(remaining)

    def clear_scene(self, run_time=0.42):
        if self.mobjects:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def caption(self, content):
        lines = content.count("\n") + 1
        height = 0.70 if lines == 1 else 1.02
        panel = RoundedRectangle(
            width=13.05,
            height=height,
            corner_radius=0.20,
            fill_color="#081827",
            fill_opacity=0.96,
            stroke_color="#29445E",
            stroke_width=1.1,
        ).to_edge(DOWN, buff=0.20)
        text = txt(content, size=27 if lines == 1 else 24, color="#E8F1FA").move_to(panel)
        return VGroup(panel, text).set_z_index(50)

    def progress(self, active):
        labels = [("1", "전송"), ("2", "준비"), ("3", "탐지"), ("4", "응답")]
        items = VGroup()
        for index, (num, label) in enumerate(labels, start=1):
            on = index == active
            circle = Circle(
                radius=0.19,
                fill_color=TELEGRAM if on else PANEL_2,
                fill_opacity=1,
                stroke_color=TELEGRAM if on else "#31506C",
                stroke_width=1.5,
            )
            number = txt(num, size=16, color=INK if on else MUTED, weight=BOLD).move_to(circle)
            name = txt(label, size=18, color=INK if on else MUTED, weight=BOLD if on else NORMAL).next_to(circle, RIGHT, buff=0.09)
            items.add(VGroup(circle, number, name))
        items.arrange(RIGHT, buff=0.46).to_edge(UP, buff=0.22)
        return items

    def construct(self):
        self.intro()
        self.overview()
        self.send_image()
        self.prepare_image()
        self.detect_person()
        self.build_result()
        self.return_result()

    def intro(self):
        voice = self.begin_voice("01_intro.aiff")
        eyebrow = txt("ARDUINO Q  ×  TELEGRAM  ×  VISION AI", size=20, color=TELEGRAM, weight=BOLD)
        eyebrow.to_edge(UP, buff=0.52).to_edge(LEFT, buff=0.72)
        title = txt(
            "사진 한 장이\nAI 분석 결과로 돌아오기까지",
            size=52,
            weight=BOLD,
            t2c={"사진": TELEGRAM, "AI 분석 결과": GREEN},
        )
        title.to_edge(LEFT, buff=0.72).shift(UP * 0.58)
        sub = txt("사람의 위치와 신뢰도를 한눈에", size=26, color=MUTED)
        sub.next_to(title, DOWN, buff=0.38).align_to(title, LEFT)
        pills = VGroup(
            self.small_pill("이미지 전송", TELEGRAM),
            self.small_pill("사람 탐지", PURPLE),
            self.small_pill("결과 회신", GREEN),
        ).arrange(RIGHT, buff=0.16).next_to(sub, DOWN, buff=0.42).align_to(sub, LEFT)
        device = phone(detected=True, scale=0.86).to_edge(RIGHT, buff=0.82).shift(UP * 0.04)
        glow = Circle(radius=2.4, fill_color=TELEGRAM, fill_opacity=0.06, stroke_width=0).move_to(device)
        cap = self.caption("사진을 보내면 → 사람의 위치와 확률이 표시됩니다")

        self.play(FadeIn(glow, scale=0.8), FadeIn(eyebrow, shift=DOWN * 0.15), run_time=0.6)
        self.play(Write(title), FadeIn(sub, shift=UP * 0.12), run_time=1.15)
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.1) for p in pills], lag_ratio=0.18), run_time=0.7)
        self.play(FadeIn(device, shift=LEFT * 0.35), FadeIn(cap, shift=UP * 0.12), run_time=0.9)
        bbox = device[7][1]
        self.play(ShowPassingFlash(bbox.copy().set_stroke(width=8), time_width=0.45), run_time=0.8)
        self.finish_voice(voice)

    def small_pill(self, label, color):
        base = RoundedRectangle(
            width=1.55,
            height=0.42,
            corner_radius=0.17,
            fill_color=color,
            fill_opacity=0.12,
            stroke_color=color,
            stroke_width=1,
        )
        text = txt(label, size=17, color=color, weight=BOLD).move_to(base)
        return VGroup(base, text)

    def overview(self):
        self.clear_scene()
        voice = self.begin_voice("02_overview.aiff")
        heading = txt("한 장의 이미지가 지나가는 길", size=40, weight=BOLD).to_edge(UP, buff=0.55)
        nodes = VGroup(
            pipeline_node("사용자", "사진 선택", TELEGRAM, "1"),
            pipeline_node("Telegram", "Bot 수신", TELEGRAM, "2"),
            pipeline_node("Arduino Q", "입력 준비", ARDUINO, "3"),
            pipeline_node("AI 모델", "사람 탐지", PURPLE, "4"),
            pipeline_node("결과", "박스 + 확률", GREEN, "✓"),
        ).arrange(RIGHT, buff=0.34).scale(0.92).move_to(UP * 0.28)
        arrows = VGroup(*[
            Arrow(
                nodes[i].get_right(),
                nodes[i + 1].get_left(),
                buff=0.07,
                color="#41617E",
                stroke_width=3,
                max_tip_length_to_length_ratio=0.22,
            )
            for i in range(4)
        ])
        cap = self.caption("전송 → 수신·준비 → AI 탐지 → 결과 이미지 반환")
        self.play(FadeIn(heading, shift=DOWN * 0.15), run_time=0.55)
        self.play(
            LaggedStart(*[FadeIn(node, shift=UP * 0.18) for node in nodes], lag_ratio=0.14),
            run_time=1.15,
        )
        self.play(LaggedStart(*[GrowArrow(arrow) for arrow in arrows], lag_ratio=0.14), FadeIn(cap), run_time=0.9)
        dot = Dot(radius=0.09, color=YELLOW).move_to(nodes[0].get_center())
        self.add(dot)
        route = VMobject().set_points_as_corners([node.get_center() for node in nodes])
        self.play(MoveAlongPath(dot, route), run_time=2.2, rate_func=linear)
        self.play(Flash(nodes[-1].get_center(), color=GREEN, line_length=0.25, num_lines=12), run_time=0.6)
        self.finish_voice(voice)

    def send_image(self):
        self.clear_scene()
        voice = self.begin_voice("03_send.aiff")
        progress = self.progress(1)
        title = txt("01  이미지 전송", size=38, weight=BOLD).to_edge(LEFT, buff=0.66).shift(UP * 2.48)
        phone_shell = card(3.05, 4.25, radius=0.38, fill="#0A1725", stroke="#3C5872").move_to(LEFT * 4.25 + DOWN * 0.10)
        phone_header = VGroup(
            Circle(radius=0.24, fill_color=TELEGRAM, fill_opacity=1, stroke_width=0),
            txt("Telegram", size=25, weight=BOLD),
        ).arrange(RIGHT, buff=0.16).move_to(phone_shell.get_top() + DOWN * 0.48)
        image = photo_card(width=2.50, height=1.92, detected=False).move_to(phone_shell.get_center() + UP * 0.22)
        send_button = VGroup(
            Circle(radius=0.32, fill_color=TELEGRAM, fill_opacity=1, stroke_width=0),
            paper_plane(scale=0.28, color=INK),
        ).move_to(phone_shell.get_bottom() + UP * 0.48 + RIGHT * 0.93)

        telegram_cloud = Circle(
            radius=1.12,
            fill_color=TELEGRAM,
            fill_opacity=0.12,
            stroke_color=TELEGRAM,
            stroke_width=2.2,
        ).move_to(RIGHT * 0.08 + UP * 0.10)
        plane = paper_plane(scale=1.05).move_to(telegram_cloud)
        bot_api = txt("TELEGRAM BOT", size=20, color=TELEGRAM, weight=BOLD).next_to(telegram_cloud, DOWN, buff=0.28)

        board = arduino_board(scale=0.74).move_to(RIGHT * 4.15 + DOWN * 0.02)
        receive = self.small_pill("이미지 수신", ARDUINO).next_to(board, DOWN, buff=0.26)
        path1 = CurvedArrow(send_button.get_right(), telegram_cloud.get_left(), angle=-TAU / 12, color=TELEGRAM)
        path2 = CurvedArrow(telegram_cloud.get_right(), board.get_left(), angle=-TAU / 12, color=ARDUINO)
        cap = self.caption("1단계  |  사용자가 텔레그램 봇에게 분석할 사진을 보냅니다")

        self.play(FadeIn(progress), FadeIn(title, shift=RIGHT * 0.2), run_time=0.55)
        self.play(FadeIn(phone_shell), FadeIn(phone_header), FadeIn(image), GrowFromCenter(send_button), run_time=0.85)
        self.play(FadeIn(telegram_cloud, scale=0.8), DrawBorderThenFill(plane), FadeIn(bot_api), run_time=0.75)
        self.play(FadeIn(board, shift=LEFT * 0.25), FadeIn(cap), run_time=0.8)
        moving = image.copy().scale(0.34).set_z_index(20)
        self.add(moving)
        self.play(Create(path1), MoveAlongPath(moving, path1.copy()), run_time=1.0)
        self.play(Create(path2), MoveAlongPath(moving, path2.copy()), run_time=1.1)
        self.play(FadeOut(moving, scale=0.5), FadeIn(receive, shift=UP * 0.1), Flash(board.get_center(), color=ARDUINO), run_time=0.7)
        self.finish_voice(voice)

    def prepare_image(self):
        self.clear_scene()
        voice = self.begin_voice("04_prepare.aiff")
        progress = self.progress(2)
        title = txt("02  모델 입력 준비", size=38, weight=BOLD).to_edge(LEFT, buff=0.66).shift(UP * 2.48)
        incoming = photo_card(width=2.65, height=2.02, detected=False).move_to(LEFT * 4.55 + DOWN * 0.05)
        label_in = txt("수신 이미지", size=20, color=MUTED).next_to(incoming, DOWN, buff=0.22)
        board = arduino_board(scale=0.98).move_to(LEFT * 0.55 + DOWN * 0.03)
        arrow_in = Arrow(incoming.get_right(), board.get_left(), buff=0.18, color=ARDUINO, stroke_width=4)
        tasks = VGroup()
        for name in ["이미지 수신", "크기 변환", "모델 입력 준비"]:
            box = card(3.00, 0.72, radius=0.16, fill=PANEL, stroke="#284762")
            check_ring = Circle(radius=0.14, stroke_color="#45627B", stroke_width=2).move_to(box.get_left() + RIGHT * 0.34)
            label = txt(name, size=23, color="#DDE9F5").next_to(check_ring, RIGHT, buff=0.18)
            tasks.add(VGroup(box, check_ring, label))
        tasks.arrange(DOWN, buff=0.18).move_to(RIGHT * 4.52 + DOWN * 0.04)
        cap = self.caption("2단계  |  Arduino Q가 이미지를 모델 입력 형태로 준비합니다")

        self.play(FadeIn(progress), FadeIn(title), run_time=0.55)
        self.play(FadeIn(incoming, shift=RIGHT * 0.2), FadeIn(label_in), FadeIn(board), GrowArrow(arrow_in), run_time=0.9)
        self.play(LaggedStart(*[FadeIn(task, shift=LEFT * 0.16) for task in tasks], lag_ratio=0.15), FadeIn(cap), run_time=0.9)
        data_dot = Dot(radius=0.10, color=YELLOW).move_to(incoming.get_right())
        self.play(MoveAlongPath(data_dot, arrow_in.copy()), run_time=0.85)
        self.play(FadeOut(data_dot), Flash(board.get_center(), color=ARDUINO, num_lines=14), run_time=0.55)
        for task in tasks:
            check = txt("✓", size=24, color=GREEN, weight=BOLD).move_to(task[1])
            self.play(Transform(task[1], check), task[0].animate.set_stroke(GREEN, width=1.5), run_time=0.48)
        ready = self.small_pill("READY FOR AI", GREEN).next_to(board, DOWN, buff=0.30)
        self.play(FadeIn(ready, shift=UP * 0.1), run_time=0.5)
        self.finish_voice(voice)

    def detect_person(self):
        self.clear_scene()
        voice = self.begin_voice("05_detect.aiff")
        progress = self.progress(3)
        title = txt("03  사람 탐지", size=38, weight=BOLD).to_edge(LEFT, buff=0.66).shift(UP * 2.48)
        photo = photo_card(width=6.00, height=4.15, detected=False).move_to(LEFT * 2.65 + DOWN * 0.05)
        model = card(4.18, 4.15, radius=0.22, fill=PANEL, stroke="#2D4561").move_to(RIGHT * 3.85 + DOWN * 0.05)
        model_title = VGroup(
            Circle(radius=0.22, fill_color=PURPLE, fill_opacity=0.16, stroke_color=PURPLE, stroke_width=1.5),
            txt("PERSON DETECTOR", size=22, color=PURPLE, weight=BOLD),
        ).arrange(RIGHT, buff=0.15).move_to(model.get_top() + DOWN * 0.45)
        scan_label = txt("이미지 영역 분석 중", size=22, color=MUTED).move_to(model.get_center() + UP * 0.80)
        bars = VGroup(*[
            RoundedRectangle(
                width=2.95,
                height=0.20,
                corner_radius=0.08,
                fill_color="#1B334B",
                fill_opacity=1,
                stroke_width=0,
            )
            for _ in range(5)
        ]).arrange(DOWN, buff=0.20).move_to(model.get_center() + DOWN * 0.22)
        fills = VGroup()
        fill_widths = [1.8, 2.4, 1.3, 2.72, 1.96]
        colors = [TELEGRAM, PURPLE, ORANGE, GREEN, TELEGRAM]
        for bar, width, color in zip(bars, fill_widths, colors):
            fill = RoundedRectangle(
                width=width,
                height=0.20,
                corner_radius=0.08,
                fill_color=color,
                fill_opacity=0.80,
                stroke_width=0,
            ).align_to(bar, LEFT)
            fills.add(fill)
        cap = self.caption("3단계  |  모델이 여러 영역을 비교해 사람일 가능성이 높은 곳을 찾습니다")

        self.play(FadeIn(progress), FadeIn(title), run_time=0.55)
        self.play(FadeIn(photo, shift=RIGHT * 0.15), FadeIn(model), FadeIn(model_title), FadeIn(cap), run_time=0.95)
        scan = Line(photo.get_left() + RIGHT * 0.12, photo.get_right() + LEFT * 0.12, color=TELEGRAM, stroke_width=4)
        scan.move_to(photo.get_top() + DOWN * 0.12)
        glow = scan.copy().set_stroke(width=13, opacity=0.20)
        self.play(FadeIn(scan_label), FadeIn(bars), FadeIn(scan), FadeIn(glow), run_time=0.6)
        self.play(scan.animate.move_to(photo.get_bottom() + UP * 0.12), glow.animate.move_to(photo.get_bottom() + UP * 0.12), run_time=1.55, rate_func=linear)
        self.play(FadeOut(scan), FadeOut(glow), LaggedStart(*[GrowFromEdge(fill, LEFT) for fill in fills], lag_ratio=0.10), run_time=0.95)

        person = photo[-1]
        candidate_a = RoundedRectangle(width=1.13, height=2.47, corner_radius=0.06, stroke_color=ORANGE, stroke_width=3).move_to(person.get_center())
        candidate_b = RoundedRectangle(width=1.58, height=1.32, corner_radius=0.06, stroke_color=RED, stroke_width=3).move_to(photo.get_center() + LEFT * 1.75 + UP * 0.50)
        candidate_c = RoundedRectangle(width=1.28, height=1.60, corner_radius=0.06, stroke_color=YELLOW, stroke_width=3).move_to(photo.get_center() + RIGHT * 1.76 + DOWN * 0.55)
        candidates = VGroup(candidate_a, candidate_b, candidate_c)
        self.play(LaggedStart(*[Create(box) for box in candidates], lag_ratio=0.16), run_time=0.85)
        self.play(candidate_b.animate.set_stroke(opacity=0.15), candidate_c.animate.set_stroke(opacity=0.15), run_time=0.55)
        final_box = candidate_a.copy().set_stroke(GREEN, width=4)
        status = self.small_pill("기준 통과", GREEN).move_to(model.get_bottom() + UP * 0.45)
        self.play(Transform(candidate_a, final_box), FadeOut(candidate_b), FadeOut(candidate_c), Transform(scan_label, txt("사람 후보 선택", size=22, color=GREEN, weight=BOLD).move_to(scan_label)), FadeIn(status), run_time=0.75)
        self.finish_voice(voice)

    def build_result(self):
        self.clear_scene()
        voice = self.begin_voice("06_result.aiff")
        progress = self.progress(3)
        title = txt("바운딩 박스 + 신뢰도", size=38, weight=BOLD).to_edge(LEFT, buff=0.66).shift(UP * 2.48)
        photo = photo_card(width=6.10, height=4.18, detected=False).move_to(LEFT * 2.65 + DOWN * 0.04)
        person = photo[-1]
        bbox = RoundedRectangle(
            width=1.18,
            height=2.50,
            corner_radius=0.07,
            stroke_color=GREEN,
            stroke_width=5,
        ).move_to(person.get_center())
        tag_bg = RoundedRectangle(
            width=2.24,
            height=0.46,
            corner_radius=0.11,
            fill_color=GREEN,
            fill_opacity=1,
            stroke_width=0,
        ).next_to(bbox, UP, buff=-0.02).align_to(bbox, LEFT)
        tag = txt("사람 92% · 예시", size=21, color=BG, weight=BOLD).move_to(tag_bg)

        panel = card(4.24, 4.18, radius=0.22, fill=PANEL, stroke="#2D4561").move_to(RIGHT * 3.86 + DOWN * 0.04)
        panel_title = txt("신뢰도", size=24, color=MUTED, weight=BOLD).move_to(panel.get_top() + DOWN * 0.48)
        track = RoundedRectangle(
            width=3.28,
            height=0.34,
            corner_radius=0.15,
            fill_color="#1B334B",
            fill_opacity=1,
            stroke_width=0,
        ).move_to(panel.get_center() + UP * 0.44)
        tracker = ValueTracker(0)
        fill = always_redraw(lambda: RoundedRectangle(
            width=max(0.01, 3.28 * tracker.get_value()),
            height=0.34,
            corner_radius=0.15,
            fill_color=GREEN,
            fill_opacity=1,
            stroke_width=0,
        ).align_to(track, LEFT).move_to(track.get_left() + RIGHT * (3.28 * tracker.get_value() / 2)))
        number_position = track.get_center() + DOWN * 0.76
        number = txt("0%", size=54, color=GREEN, weight=BOLD).move_to(number_position)
        number.add_updater(
            lambda mob: mob.become(
                txt(
                    f"{int(round(tracker.get_value() * 100))}%",
                    size=54,
                    color=GREEN,
                    weight=BOLD,
                ).move_to(number_position)
            )
        )
        explanation = VGroup(
            self.small_pill("위치", GREEN),
            self.small_pill("사람일 확률", YELLOW),
        ).arrange(RIGHT, buff=0.16).move_to(panel.get_bottom() + UP * 0.55)
        note = txt("※ 92%는 연출용 예시", size=18, color=MUTED).next_to(panel, DOWN, buff=0.16)
        cap = self.caption("박스는 위치를, 신뢰도는 모델 판단의 확실성을 보여줍니다")

        self.play(FadeIn(progress), FadeIn(title), run_time=0.5)
        self.play(FadeIn(photo), FadeIn(panel), FadeIn(panel_title), FadeIn(track), FadeIn(cap), run_time=0.85)
        self.play(Create(bbox), run_time=0.75)
        self.play(FadeIn(tag_bg, shift=DOWN * 0.08), FadeIn(tag), run_time=0.55)
        self.add(fill, number)
        self.play(tracker.animate.set_value(0.92), run_time=1.65, rate_func=smooth)
        self.play(LaggedStart(*[FadeIn(item, shift=UP * 0.1) for item in explanation], lag_ratio=0.18), FadeIn(note), run_time=0.75)
        self.finish_voice(voice)
        number.clear_updaters()
        self.clear_scene()

    def return_result(self):
        voice = self.begin_voice("07_return.aiff")
        progress = self.progress(4)
        title = txt("04  결과 이미지 회신", size=38, weight=BOLD).to_edge(LEFT, buff=0.66).shift(UP * 2.48)
        original = photo_card(width=3.32, height=2.44, detected=False).move_to(LEFT * 4.42 + UP * 0.14)
        result = photo_card(width=3.32, height=2.44, detected=True).move_to(LEFT * 0.58 + UP * 0.14)
        label_before = txt("원본 이미지", size=20, color=MUTED).next_to(original, UP, buff=0.18)
        label_after = txt("분석 결과", size=20, color=GREEN, weight=BOLD).next_to(result, UP, buff=0.18)
        convert = Arrow(original.get_right(), result.get_left(), buff=0.18, color=GREEN, stroke_width=4)
        device = phone(detected=True, scale=0.66).move_to(RIGHT * 4.55 + DOWN * 0.08)
        return_arrow = CurvedArrow(result.get_right(), device.get_left(), angle=-TAU / 14, color=TELEGRAM, stroke_width=4)
        cap = self.caption("4단계  |  완성된 결과 이미지를 텔레그램 채팅으로 다시 보냅니다")

        self.play(FadeIn(progress), FadeIn(title), run_time=0.5)
        self.play(FadeIn(original), FadeIn(label_before), run_time=0.65)
        self.play(GrowArrow(convert), FadeIn(result, shift=RIGHT * 0.18), FadeIn(label_after), run_time=0.9)
        self.play(FadeIn(device, shift=LEFT * 0.22), Create(return_arrow), FadeIn(cap), run_time=0.9)
        packet = result.copy().scale(0.28).set_z_index(20)
        self.add(packet)
        self.play(MoveAlongPath(packet, return_arrow.copy()), run_time=1.25)
        self.play(FadeOut(packet, scale=0.4), Flash(device.get_center(), color=TELEGRAM, num_lines=14), run_time=0.7)
        self.finish_voice(voice)

        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
        final_title = txt("사진 전송  →  AI 분석  →  결과 응답", size=46, weight=BOLD).move_to(UP * 0.86)
        final_title.set_color_by_gradient(TELEGRAM, PURPLE, GREEN)
        final_sub = txt("Arduino Q와 Telegram으로 완성한 사람 탐지 챗봇", size=27, color="#C9D7E5").next_to(final_title, DOWN, buff=0.32)
        final_pills = VGroup(
            self.small_pill("자동 처리", TELEGRAM),
            self.small_pill("위치 표시", GREEN),
            self.small_pill("신뢰도 확인", YELLOW),
        ).arrange(RIGHT, buff=0.20).next_to(final_sub, DOWN, buff=0.45)
        disclaimer = txt("※ 표시되는 확률은 입력 이미지와 모델에 따라 달라집니다", size=19, color=MUTED).to_edge(DOWN, buff=0.48)
        self.play(Write(final_title), run_time=1.0)
        self.play(FadeIn(final_sub, shift=UP * 0.15), LaggedStart(*[FadeIn(p, shift=UP * 0.1) for p in final_pills], lag_ratio=0.16), run_time=0.85)
        self.play(FadeIn(disclaimer), run_time=0.45)
        self.wait(1.7)
