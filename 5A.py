# 5.A. Program on game playing algorithms - Min Max Algorithm

def minimax(node, is_max, tree):
    if isinstance(node, int):
        return node, [node]
    if is_max:
        best = float('-inf')
        best_path = []
        for child in tree[node]:
            value, path = minimax(child, False, tree)
            if value > best:
                best = value
                best_path = [node] + path
        return best, best_path
    else:
        best = float('inf')
        best_path = []
        for child in tree[node]:
            value, path = minimax(child, True, tree)
            if value < best:
                best = value
                best_path = [node] + path
        return best, best_path
tree = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [2, 3],
    'E': [5, 9],
    'F': [0, 1],
    'G': [7, 6]
}
optimal_value, path = minimax('A', True, tree)
print("Optimal value at root node A:", optimal_value)
print("Path:", "->".join(map(str, path)))
