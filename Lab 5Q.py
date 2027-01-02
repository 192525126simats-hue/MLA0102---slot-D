from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}

def BFS(start, goal):
    queue = deque([[start]])

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == goal:
            print("Shortest Path:", path)
            return

        for neighbour in graph[node]:
            queue.append(path + [neighbour])

BFS('A', 'F')
