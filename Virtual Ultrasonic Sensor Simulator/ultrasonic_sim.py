import streamlit as st
import streamlit.components.v1 as components
import math

# ==========================================
# 1. 설정 및 초기화
# ==========================================
GRID_SIZE = 15  # 15x15 격자
SENSOR_POS = (0, 0)  # 센서 위치 (좌상단)
THRESHOLD_DIST = 5.0  # LED가 켜지는 거리 (칸 단위)

# 페이지 설정
st.set_page_config(page_title="IoT 센서 게임", page_icon="🕹️", layout="wide")

# CSS 스타일링 (게임 보드 및 LED)
st.markdown("""
<style>
    .game-board {
        display: grid;
        grid-template-columns: repeat(15, 1fr);
        gap: 2px;
        background-color: #333;
        padding: 5px;
        border-radius: 10px;
        width: 100%;
        max-width: 600px;
        margin: 0 auto;
    }
    .cell {
        aspect-ratio: 1;
        background-color: #444;
        border-radius: 2px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.2rem;
    }
    .sensor {
        background-color: #3498db;
        border: 2px solid #2980b9;
    }
    .player {
        background-color: #e67e22;
        border: 2px solid #d35400;
        animation: pulse 1s infinite;
    }
    .range-area {
        background-color: rgba(52, 152, 219, 0.2);
    }
    @keyframes pulse {
        0% { transform: scale(0.95); }
        50% { transform: scale(1.05); }
        100% { transform: scale(0.95); }
    }
    .led-box {
        text-align: center;
        padding: 20px;
        border-radius: 15px;
        margin-bottom: 20px;
        transition: all 0.3s ease;
    }
    .led-on {
        background-color: #ffebee;
        border: 3px solid #ff5252;
        box-shadow: 0 0 20px rgba(255, 82, 82, 0.5);
    }
    .led-off {
        background-color: #e8f5e9;
        border: 3px solid #4caf50;
        box-shadow: none;
    }
    /* 버튼 스타일링 */
    .stButton button {
        width: 100%;
        height: 50px;
        font-size: 20px;
    }
</style>
""", unsafe_allow_html=True)

# 세션 상태 초기화 (플레이어 위치)
if 'px' not in st.session_state:
    st.session_state.px = 10  # 초기 X 위치
if 'py' not in st.session_state:
    st.session_state.py = 10  # 초기 Y 위치

# ==========================================
# 2. 로직 함수
# ==========================================
def move_player(dx, dy):
    """플레이어 이동 로직"""
    new_x = st.session_state.px + dx
    new_y = st.session_state.py + dy
    
    # 맵 밖으로 나가지 못하게 제한
    if 0 <= new_x < GRID_SIZE and 0 <= new_y < GRID_SIZE:
        st.session_state.px = new_x
        st.session_state.py = new_y

def calculate_distance():
    """센서와 플레이어 간의 유클리드 거리 계산"""
    sx, sy = SENSOR_POS
    px, py = st.session_state.px, st.session_state.py
    return math.sqrt((px - sx)**2 + (py - sy)**2)

# ==========================================
# 3. UI 렌더링
# ==========================================
st.title("🕹️ IoT 센서 시뮬레이션 게임")
st.caption("방향키 버튼을 눌러 캐릭터(🏃)를 움직여보세요. 센서(📡)에 가까워지면 LED가 켜집니다!")

# 거리 계산
current_dist = calculate_distance()
is_detected = current_dist <= THRESHOLD_DIST

# --- 상단: LED 상태 표시 ---
led_class = "led-on" if is_detected else "led-off"
led_icon = "🔴 ON" if is_detected else "🟢 OFF"
led_msg = "감지됨! (Detected)" if is_detected else "안전 (Safe)"

st.markdown(f"""
<div class="led-box {led_class}">
    <div style="font-size: 50px; margin-bottom: 10px;">{led_icon.split()[0]}</div>
    <h2 style="margin:0;">LED {led_icon.split()[1]}</h2>
    <p style="margin:5px 0 0 0; font-weight:bold;">{led_msg}</p>
    <p style="color: #666;">현재 거리: {current_dist:.2f} (임계값: {THRESHOLD_DIST})</p>
</div>
""", unsafe_allow_html=True)

# --- 중단: 게임 맵 & 컨트롤러 (컬럼 분리) ---
col_map, col_ctrl = st.columns([1, 1])

with col_map:
    # HTML 그리드 생성
    grid_html = '<div class="game-board">'
    for y in range(GRID_SIZE):
        for x in range(GRID_SIZE):
            cell_content = ""
            cell_class = "cell"
            
            # 센서 위치
            if (x, y) == SENSOR_POS:
                cell_content = "📡"
                cell_class += " sensor"
            # 플레이어 위치
            elif (x, y) == (st.session_state.px, st.session_state.py):
                cell_content = "🏃"
                cell_class += " player"
            # 감지 범위 시각화 (선택 사항)
            elif math.sqrt((x - SENSOR_POS[0])**2 + (y - SENSOR_POS[1])**2) <= THRESHOLD_DIST:
                cell_class += " range-area"
                
            grid_html += f'<div class="{cell_class}">{cell_content}</div>'
    grid_html += '</div>'
    
    st.markdown(grid_html, unsafe_allow_html=True)

with col_ctrl:
    st.write("### 컨트롤러")
    st.write("") # 간격
    
    # 방향키 레이아웃 (3x3 그리드)
    c1, c2, c3 = st.columns(3)
    with c2:
        st.button("⬆️", on_click=move_player, args=(0, -1), key="up")
    
    c4, c5, c6 = st.columns(3)
    with c4:
        st.button("⬅️", on_click=move_player, args=(-1, 0), key="left")
    with c5:
        st.button("⬇️", on_click=move_player, args=(0, 1), key="down")
    with c6:
        st.button("➡️", on_click=move_player, args=(1, 0), key="right")

    st.markdown("---")
    st.info(f"""
    **좌표 정보**
    - 센서: {SENSOR_POS}
    - 나: ({st.session_state.px}, {st.session_state.py})
    """)
    
    if st.button("🔄 초기화"):
        st.session_state.px = 10
        st.session_state.py = 10
        st.rerun()

# ==========================================
# 4. 키보드 입력 처리 (JavaScript)
# ==========================================
# JavaScript를 주입하여 키보드 이벤트를 감지하고, 해당하는 버튼을 클릭하도록 함
components.html("""
<script>
    // 부모 창(Streamlit 앱)의 document 객체 가져오기
    const doc = window.parent.document;
    
    // 이벤트 리스너 함수 정의
    const handleKeyDown = (e) => {
        // 버튼 요소들을 모두 찾음
        const buttons = Array.from(doc.querySelectorAll('button'));
        
        let targetText = null;
        
        // 키 입력에 따른 타겟 버튼 텍스트 매핑
        switch(e.key) {
            case 'ArrowUp': targetText = '⬆️'; break;
            case 'ArrowDown': targetText = '⬇️'; break;
            case 'ArrowLeft': targetText = '⬅️'; break;
            case 'ArrowRight': targetText = '➡️'; break;
        }
        
        if (targetText) {
            // 텍스트가 일치하는 버튼 찾기
            const targetBtn = buttons.find(btn => btn.innerText.includes(targetText));
            
            if (targetBtn) {
                targetBtn.click(); // 버튼 클릭 트리거
                e.preventDefault(); // 기본 스크롤 동작 방지
            }
        }
    };

    // 기존에 등록된 리스너가 있다면 제거 (중복 방지)
    // (익명 함수라 완벽히 제거되진 않지만, 플래그를 사용하여 제어)
    if (!window.parent._isKeyDownListenerAttached) {
        doc.addEventListener('keydown', handleKeyDown);
        window.parent._isKeyDownListenerAttached = true;
    }
</script>
""", height=0)
