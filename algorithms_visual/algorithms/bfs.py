from collections import deque

def bfs_generator(grid, start, end):
    """
    BFS Algorithm Generator
    grid: 2D numpy array (0: Empty, 1: Wall)
    start: (row, col)
    end: (row, col)
    Yields: (visited_set, frontier_set, path_list)
    """
    rows, cols = grid.shape
    queue = deque([start])
    visited = {start}
    parent = {start: None}
    
    # Frontier for visualization (items currently in queue)
    frontier = {start}

    while queue:
        current = queue.popleft()
        frontier.remove(current)
        
        if current == end:
            # Reconstruct path
            path = []
            while current:
                path.append(current)
                current = parent[current]
            yield visited, frontier, path[::-1] # Return reversed path
            return

        # Explore neighbors (Up, Down, Left, Right)
        neighbors = [
            (current[0] - 1, current[1]),
            (current[0] + 1, current[1]),
            (current[0], current[1] - 1),
            (current[0], current[1] + 1)
        ]

        for nr, nc in neighbors:
            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr, nc] != 1 and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    parent[(nr, nc)] = current
                    queue.append((nr, nc))
                    frontier.add((nr, nc))
        
        # Yield current state for animation
        yield visited, frontier, []

    # If no path found
    yield visited, frontier, []
