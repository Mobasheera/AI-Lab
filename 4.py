# 4. Program on informed search methods - A* Algorithm


import heapq
def a_star(graph, heuristic, start, goal):
    open_list = []
    heapq.heappush(open_list, (heuristic[start], start))
    came_from = {}
    g_cost = {start: 0}
    while open_list:
        current_f, current = heapq.heappop(open_list)
        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            path.reverse()
            return path, g_cost[goal]
        for neighbor, cost in graph[current]:
            tentative_g = g_cost[current] + cost
            if neighbor not in g_cost or tentative_g < g_cost[neighbor]:
                g_cost[neighbor] = tentative_g
                f_cost = tentative_g + heuristic[neighbor]
                heapq.heappush(open_list, (f_cost, neighbor))
                came_from[neighbor] = current
    return None, float('inf')
graph = {
    'S': [('A', 3), ('D', 4)],
    'A': [('S', 3), ('B', 4), ('D', 5)],
    'B': [('A', 4), ('C', 4), ('E', 5)],
    'C': [('B', 4)],
    'D': [('S', 4), ('A', 5), ('E', 2)],
    'E': [('D', 2), ('B', 5), ('F', 4)],
    'F': [('E', 4), ('G', 3)],
    'G': [('F', 3)]
}
heuristic = {
    'S': 10,
    'A': 10,
    'B': 6,
    'C': 4,
    'D': 8,
    'E': 6.5,
    'F': 3,
    'G': 0
}
start = 'S'
goal = 'G'
path, total_cost = a_star(graph, heuristic, start, goal)
print("Optimal Path:", path)
print("Total Cost:", total_cost)
