def dfs_generator(grid, start, end):
    """
    DFS Algorithm Generator
    grid: 2D numpy array (0: Empty, 1: Wall)
    start: (row, col)
    end: (row, col)
    Yields: (visited_set, frontier_set, path_list)
    """
    rows, cols = grid.shape
    stack = [start]
    visited = {start}
    parent = {start: None}
    frontier = {start}

    while stack:
        current = stack.pop()
        frontier.remove(current)

        if current == end:
            path = []
            while current:
                path.append(current)
                current = parent[current]
            yield visited, frontier, path[::-1]
            return

        neighbors = [
            (current[0] - 1, current[1]),
            (current[0] + 1, current[1]),
            (current[0], current[1] - 1),
            (current[0], current[1] + 1)
        ]

        # For DFS, we might want to shuffle neighbors or keep order. 
        # Standard order is fine.
        for nr, nc in neighbors:
            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr, nc] != 1 and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    parent[(nr, nc)] = current
                    stack.append((nr, nc))
                    frontier.add((nr, nc))
        
        yield visited, frontier, []

    yield visited, frontier, []
