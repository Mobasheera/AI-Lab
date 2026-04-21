# 3.B. Program on Uninformed Search Methods - DFS

def dfs(graph, start, goal):
    stack = [start]
    visited = set()
    parent = {start: None}
    traversal = []

    while stack:
        node = stack.pop()

        if node not in visited:
            visited.add(node)
            traversal.append(node)

            if node == goal:
                path = []
                while node is not None:
                    path.append(node)
                    node = parent[node]
                path.reverse()
                return traversal, path

            for neighbor in reversed(graph.get(node, [])):
                if neighbor not in visited:
                    parent[neighbor] = node
                    stack.append(neighbor)

    return traversal, None


graph = {
    'A': ['B', 'C', 'D'],
    'B': ['E', 'F'],
    'C': ['P', 'Q'],
    'D': ['R', 'S'],
    'Q': ['G', 'T'],
    'T': ['X', 'Y']
}

traversal, path = dfs(graph, 'A', 'G')

print("DFS Traversal:", " -> ".join(traversal))
print("Path:", " -> ".join(path))