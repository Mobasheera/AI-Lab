# 3.A. Program on Uninformed Search Methods - BFS

from collections import deque

def bfs(graph, start, goal):
    queue = deque([start])
    visited = set([start])
    parent = {start: None}
    traversal = []

    while queue:
        node = queue.popleft()
        traversal.append(node)

        if node == goal:
            path = []
            while node is not None:
                path.append(node)
                node = parent[node]
            path.reverse()
            return traversal, path

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = node
                queue.append(neighbor)

    return traversal, None


graph = {
    'A': ['B', 'C', 'D'],
    'B': ['E', 'F'],
    'C': ['P', 'Q'],
    'D': ['R', 'S'],
    'Q': ['G', 'T'],
    'T': ['X', 'Y']
}

traversal, path = bfs(graph, 'A', 'G')

print("BFS Traversal:", " -> ".join(traversal))
print("Path:", " -> ".join(path))