graph = {
    'A': [('B', 2), ('C', 4)],
    'B': [('D', 3)],
    'C': [('D', 1)],
    'D': []
}

h = {'A': 4, 'B': 2, 'C': 1, 'D': 0}

def astar(start, goal):
    queue = [(h[start], 0, start)]

    while queue:
        f, cost, node = queue.pop(0)

        if node == goal:
            print("Minimum Cost:", cost)
            return

        for neighbour, weight in graph[node]:
            new_cost = cost + weight
            queue.append((new_cost + h[neighbour], new_cost, neighbour))

        queue.sort()

astar('A', 'D')
