import heapq

def heuristic(a, b):
    # Manhattan distance
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar_generator(grid, start, end):
    """
    A* Algorithm Generator
    grid: 2D numpy array (0: Empty, 1: Wall)
    start: (row, col)
    end: (row, col)
    Yields: (visited_set, frontier_set, path_list)
    """
    rows, cols = grid.shape
    
    # Priority Queue: (f_score, g_score, (r, c))
    # We include g_score to break ties if needed, or just the node
    open_set = []
    heapq.heappush(open_set, (0, 0, start))
    
    came_from = {start: None}
    g_score = {start: 0}
    
    # For visualization
    visited = set()
    frontier = {start}
    
    while open_set:
        _, current_g, current = heapq.heappop(open_set)
        
        if current in frontier:
            frontier.remove(current)
        
        visited.add(current)

        if current == end:
            path = []
            while current:
                path.append(current)
                current = came_from[current]
            yield visited, frontier, path[::-1]
            return

        neighbors = [
            (current[0] - 1, current[1]),
            (current[0] + 1, current[1]),
            (current[0], current[1] - 1),
            (current[0], current[1] + 1)
        ]

        for nr, nc in neighbors:
            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr, nc] == 1:
                    continue
                
                tentative_g_score = g_score[current] + 1
                
                if (nr, nc) not in g_score or tentative_g_score < g_score[(nr, nc)]:
                    came_from[(nr, nc)] = current
                    g_score[(nr, nc)] = tentative_g_score
                    f_score = tentative_g_score + heuristic((nr, nc), end)
                    heapq.heappush(open_set, (f_score, tentative_g_score, (nr, nc)))
                    frontier.add((nr, nc))
        
        yield visited, frontier, []

    yield visited, frontier, []
