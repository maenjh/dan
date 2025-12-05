import streamlit as st
import numpy as np
import time
import matplotlib.pyplot as plt
from matplotlib import colors
from algorithms.bfs import bfs_generator
from algorithms.dfs import dfs_generator
from algorithms.astar import astar_generator

# Page Config
st.set_page_config(page_title="탐색 알고리즘 시각화", layout="wide")

# Title
st.title("🔍 탐색 알고리즘 시각화 (BFS / DFS / A*)")

# Sidebar Settings
st.sidebar.header("설정")

# Algorithm Selection
algo_name = st.sidebar.selectbox("알고리즘 선택", ["BFS", "DFS", "A*"])

# Grid Size
grid_size = st.sidebar.selectbox("그리드 크기", [20, 30], index=0)

# Animation Speed
speed = st.sidebar.slider("애니메이션 속도 (초)", 0.01, 0.5, 0.05)

# Initialize Session State
if 'grid_size' not in st.session_state:
    st.session_state.grid_size = grid_size

if st.session_state.grid_size != grid_size:
    st.session_state.grid_size = grid_size
    st.session_state.grid = np.zeros((grid_size, grid_size), dtype=int)

if 'grid' not in st.session_state:
    st.session_state.grid = np.zeros((grid_size, grid_size), dtype=int)

# Start / End Positions
st.sidebar.subheader("시작점 & 도착점 설정")
col1, col2 = st.sidebar.columns(2)
with col1:
    start_x = st.number_input("Start X (Row)", 0, grid_size-1, 0)
    start_y = st.number_input("Start Y (Col)", 0, grid_size-1, 0)
with col2:
    end_x = st.number_input("End X (Row)", 0, grid_size-1, grid_size-1)
    end_y = st.number_input("End Y (Col)", 0, grid_size-1, grid_size-1)

start_pos = (start_x, start_y)
end_pos = (end_x, end_y)

# Random Obstacles
if st.sidebar.button("랜덤 장애물 생성"):
    st.session_state.grid = np.random.choice([0, 1], size=(grid_size, grid_size), p=[0.7, 0.3])
    # Ensure start and end are empty
    st.session_state.grid[start_pos] = 0
    st.session_state.grid[end_pos] = 0

# Clear Grid
if st.sidebar.button("그리드 초기화"):
    st.session_state.grid = np.zeros((grid_size, grid_size), dtype=int)

# Main Area - Grid Editor
st.subheader("맵 설정 (0: 빈 칸, 1: 벽)")
st.info("아래 표에서 값을 1로 변경하여 벽을 직접 그릴 수 있습니다.")

# Data Editor for Grid
# We use a copy to detect changes if needed, but st.data_editor updates automatically if we assign it back?
# Actually st.data_editor returns the edited data.
edited_grid = st.data_editor(
    st.session_state.grid, 
    key="grid_editor",
    use_container_width=True,
    height=400 if grid_size == 20 else 600
)
# Update session state with edited grid
st.session_state.grid = edited_grid

# Visualization Function
def draw_grid(grid, visited, frontier, path, start, end):
    # Create a color map matrix
    # 0: Empty (White)
    # 1: Wall (Black)
    # 2: Visited (Blue)
    # 3: Frontier (Orange)
    # 4: Path (Green)
    # 5: Start (Red)
    # 6: End (Purple)
    
    display_grid = np.zeros_like(grid, dtype=int)
    
    # Base grid (Walls)
    display_grid[grid == 1] = 1
    
    # Visited
    for r, c in visited:
        display_grid[r, c] = 2
        
    # Frontier
    for r, c in frontier:
        display_grid[r, c] = 3
        
    # Path
    for r, c in path:
        display_grid[r, c] = 4
        
    # Start & End (Override)
    display_grid[start] = 5
    display_grid[end] = 6
    
    # Custom Colormap
    cmap = colors.ListedColormap(['white', 'black', '#A0C8FF', '#FFDCA0', '#90EE90', '#FF6060', '#D0A0FF'])
    bounds = [0, 1, 2, 3, 4, 5, 6, 7]
    norm = colors.BoundaryNorm(bounds, cmap.N)
    
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.imshow(display_grid, cmap=cmap, norm=norm)
    ax.grid(which='major', axis='both', linestyle='-', color='lightgray', linewidth=0.5)
    ax.set_xticks(np.arange(-0.5, grid.shape[1], 1))
    ax.set_yticks(np.arange(-0.5, grid.shape[0], 1))
    ax.set_xticklabels([])
    ax.set_yticklabels([])
    ax.tick_params(axis='both', which='both', length=0)
    
    return fig

# Run Button
if st.button("탐색 시작", type="primary"):
    # Select Algorithm
    if algo_name == "BFS":
        algo_gen = bfs_generator(st.session_state.grid, start_pos, end_pos)
    elif algo_name == "DFS":
        algo_gen = dfs_generator(st.session_state.grid, start_pos, end_pos)
    else:
        algo_gen = astar_generator(st.session_state.grid, start_pos, end_pos)
        
    # Placeholder for animation
    plot_placeholder = st.empty()
    status_text = st.empty()
    
    step_count = 0
    found = False
    
    for visited, frontier, path in algo_gen:
        step_count += 1
        fig = draw_grid(st.session_state.grid, visited, frontier, path, start_pos, end_pos)
        plot_placeholder.pyplot(fig)
        plt.close(fig)
        
        status_text.text(f"Step: {step_count} | Visited: {len(visited)} | Frontier: {len(frontier)}")
        
        if path:
            found = True
            st.success(f"경로 탐색 성공! 길이: {len(path)}")
            break
            
        time.sleep(speed)
        
    if not found:
        st.warning("경로를 찾을 수 없습니다.")

st.markdown("---")
st.markdown("**범례:** ⬜ 빈 칸 | ⬛ 벽 | 🟦 방문함 | 🟧 탐색 중 | 🟩 최종 경로 | 🟥 시작 | 🟪 도착")
