# Search Agent in a Partially Observable Environment

environment = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['E'],
    'D': [],
    'E': []
}

visited = []

def search_agent(location):
    if location not in visited:
        print("Searching:", location)
        visited.append(location)

        if location == 'E':
            print("Goal Found!")
            return True

        for next_location in environment[location]:
            if search_agent(next_location):
                return True

    return False

search_agent('A')
