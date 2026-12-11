from collections import deque

#Using Breath first search to find a path through a maze
def bfs(maze, start, end):
    queue = deque([start])
    visited = set()
    visited.add(start)
    
    while queue:
        current = queue.popleft()
        
        if current == end:
            return True
        
        for neighbor in get_neighbors(maze, current):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    
    return False