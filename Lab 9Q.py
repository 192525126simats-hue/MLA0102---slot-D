graph = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['E'],
    'D': [],
    'E': []
}

heuristic = {
    'A': 5,
    'B': 4,
    'C': 2,
    'D': 3,
    'E': 0
}

visited = []

def greedy(start, goal):
    queue = [start]

    while queue:
        node = min(queue, key=lambda x: heuristic[x])
        queue.remove(node)

        if node not in visited:
            print(node, end=" ")
            visited.append(node)

            if node == goal:
                print("\nGoal Found!")
                return

            for neighbour in graph[node]:
                if neighbour not in visited:
                    queue.append(neighbour)

greedy('A', 'E')
