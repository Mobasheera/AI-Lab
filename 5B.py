# 5.B. Program on game playing algorithms - Alpha Beta Pruning Algorithm

def alphabeta(node, depth, alpha, beta, is_max, tree):
    if node not in tree:
        return node, [node]
    if is_max:
        value = float('-inf')
        best_path = []
        for child in tree[node]:
            child_value, child_path = alphabeta(child, depth + 1, alpha, beta, False, tree)
            if child_value > value:
                value = child_value
                best_path = [node] + child_path
            alpha = max(alpha, value)
            if beta <= alpha:
                break
        return value, best_path
    else:
        value = float('inf')
        best_path = []
        for child in tree[node]:
            child_value, child_path = alphabeta(child, depth + 1, alpha, beta, True, tree)
            if child_value < value:
                value = child_value
                best_path = [node] + child_path
            beta = min(beta, value)
            if beta <= alpha:
                break
        return value, best_path
tree = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [2, 3],
    'E': [5, 9],
    'F': [0, 1],
    'G': [7, 5]
}
optimal_value, path = alphabeta('A', 0, float('-inf'), float('inf'), True, tree)
print("Optimal value at root (A):", optimal_value)
print("Path:", "->".join(map(str, path)))