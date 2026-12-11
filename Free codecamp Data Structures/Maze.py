from collections import deque

#Using Breath first search to find a path through a maze
def bfs(maze, start, end):
    queue = deque([start])
    visited = set()
    visited.add(start)
    
    while queue:
        (r,c), dist = queue.popleft()
        
        if (r,c) == end:
            return dist
        
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if inside(nr, nc) and maze[nr][nc] != '#' and (nr, nc) not in visited:
                visited.add((nr, nc))
                queue.append(((nr, nc), dist + 1))
            

    
    return False