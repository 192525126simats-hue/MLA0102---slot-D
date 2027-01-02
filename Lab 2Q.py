from collections import deque

def water_jug():
    jug1 = 4
    jug2 = 3
    target = 2

    queue = deque([(0, 0)])
    visited = set()

    while queue:
        a, b = queue.popleft()

        if (a, b) in visited:
            continue

        visited.add((a, b))
        print(a, b)

        if a == target or b == target:
            print("Target achieved!")
            return

        states = [
            (jug1, b),
            (a, jug2),
            (0, b),
            (a, 0),
            (max(0, a - (jug2 - b)), min(jug2, a + b)),
            (min(jug1, a + b), max(0, b - (jug1 - a)))
        ]

        for state in states:
            if state not in visited:
                queue.append(state)

water_jug()
