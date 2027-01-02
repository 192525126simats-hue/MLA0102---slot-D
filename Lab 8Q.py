import heapq

graph = {
    'A': [('B', 2), ('C', 4)],
    'B': [('D', 3)],
    'C': [('D', 1)],
    'D': []
}

def UCS(start, goal):
    queue = [(0, start)]

    while queue:
        cost, city = heapq.heappop(queue)

        if city == goal:
            print("Minimum Cost:", cost)
            return

        for next_city, weight in graph[city]:
            heapq.heappush(queue, (cost + weight, next_city))

UCS('A', 'D')
