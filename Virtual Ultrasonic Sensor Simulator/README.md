# 📡 Virtual Ultrasonic Sensor Simulator (가상 초음파 센서 시뮬레이터)

## 📖 프로젝트 개요 (Project Overview)
**Virtual Ultrasonic Sensor Simulator**는 물리적인 하드웨어 없이 IoT 환경에서의 초음파 센서 동작을 학습하고 실험할 수 있는 **Python 기반의 시뮬레이션 도구**입니다. 

Streamlit 프레임워크를 활용하여 웹 기반의 대시보드를 제공하며, 2D 그리드 맵 상에서 가상의 센서와 객체(플레이어) 간의 상호작용을 실시간으로 시각화합니다. 이 프로젝트는 임베디드 시스템이나 IoT 장비를 처음 접하는 학습자가 **거리 측정 원리**, **임계값(Threshold) 기반 제어**, **센서 데이터 처리** 로직을 직관적으로 이해할 수 있도록 돕습니다.

## 🚀 주요 기능 (Key Features)

*   **가상 시뮬레이션 환경**: 15x15 크기의 2D 그리드 맵을 제공하여 공간적인 개념을 시각화합니다.
*   **실시간 거리 연산**: 센서(고정점)와 플레이어(이동점) 사이의 유클리드 거리(Euclidean Distance)를 실시간으로 계산하여 표시합니다.
*   **시각적 피드백 시스템**:
    *   **거리 감지**: 설정된 감지 범위 내에 객체가 진입하면 시각적 알림을 제공합니다.
    *   **LED 상태 제어**: 거리에 따라 가상의 LED 색상(🔴 위험/🟢 안전)을 변경하여 하드웨어 제어 로직을 모사합니다.
*   **인터랙티브 조작**: 키보드 및 UI 버튼을 통해 객체를 자유롭게 이동시키며 센서의 반응을 테스트할 수 있습니다.

## 🛠 기술 스택 (Tech Stack)

*   **Language**: Python 3.x
*   **Framework**: Streamlit (Web UI 및 인터랙션 처리)
*   **Logic**: Python Math (거리 계산 알고리즘)

## ⚙️ 설치 및 실행 (Installation & Run)

### 1. 환경 설정
본 프로젝트는 Python 환경에서 실행됩니다. 필요한 의존성 패키지를 설치합니다.

```bash
pip install -r requirements.txt
```

### 2. 시뮬레이터 실행
Streamlit을 통해 애플리케이션을 실행합니다.

```bash
streamlit run ultrasonic_sim.py
```

## 🧩 동작 원리 (How It Works)

1.  **초기화**: 15x15 그리드 맵이 생성되고, `(0,0)` 좌표에 센서가 배치됩니다.
2.  **입력 처리**: 사용자의 키보드 입력 또는 버튼 클릭을 감지하여 플레이어의 좌표 `(x, y)`를 업데이트합니다.
3.  **거리 계산**: 센서 위치 `(sx, sy)`와 플레이어 위치 `(px, py)` 간의 거리를 계산합니다.
    $$ d = \sqrt{(px - sx)^2 + (py - sy)^2} $$
4.  **조건 판단**: 계산된 거리 $d$가 임계값(Threshold, 기본 5.0) 이하일 경우 '감지됨(Detected)' 상태로 전환하고 경고 LED를 활성화합니다.

## 📂 프로젝트 구조 (Project Structure)

```
Virtual Ultrasonic Sensor Simulator/
├── ultrasonic_sim.py   # 메인 애플리케이션 코드
├── requirements.txt    # 의존성 패키지 목록
└── README.md           # 프로젝트 문서
```

---