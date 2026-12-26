# Arduino Q × Telegram 사람 탐지 설명 영상

텔레그램으로 보낸 이미지를 Arduino Q 기반 챗봇이 받아 사람을 탐지하고,
바운딩 박스와 신뢰도를 그린 결과 이미지를 다시 회신하는 흐름을 설명하는
약 1분 길이의 한국어 Manim 영상입니다.

[**완성 영상 보기 · 1080p MP4**](output/arduino_q_telegram_person_detection_1080p.mp4)

[![Arduino Q와 텔레그램을 이용한 사람 탐지 설명 영상 미리보기](output/thumbnail.png)](output/arduino_q_telegram_person_detection_1080p.mp4)

## 구성

- `arduino_q_flow.py`: 전체 애니메이션 소스
- `narration/*.txt`: 장면별 한국어 내레이션 원고
- `narration/*.aiff`: macOS `say`로 생성한 장면별 음성
- `manim.cfg`: 1920×1080, 30fps 기본 렌더 설정

영상의 `92%`는 연출용 예시이며 실제 추론 결과를 뜻하지 않습니다.

## 실행

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt

# 빠른 미리보기
.venv/bin/python -m manim -ql arduino_q_flow.py ArduinoQChatbotFlow

# 1080p 최종 렌더
.venv/bin/python -m manim -qh arduino_q_flow.py ArduinoQChatbotFlow
```

내레이션 파일을 다시 만들려면 macOS에서 다음을 실행합니다.

```bash
for file in narration/*.txt; do
  say -v Yuna -r 185 -f "$file" -o "${file%.txt}.aiff"
done
```
