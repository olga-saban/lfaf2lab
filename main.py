from collections import deque

def bfs(graph, start):
    visited = set([start])
    queue = deque([start])
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


def bfs_levels(graph, start):
    visited = set([start])
    queue = deque([(start, 0)])
    levels = {}

    while queue:
        node, level = queue.popleft()
        levels.setdefault(level, []).append(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, level + 1))

    return levels


def bfs_shortest_path(graph, start, goal):
    if start == goal:
        return [start]

    visited = set([start])
    queue = deque([[start]])   # queue of paths

    while queue:
        path = queue.popleft()
        node = path[-1]

        for neighbor in graph[node]:
            if neighbor not in visited:
                new_path = path + [neighbor]
                if neighbor == goal:
                    return new_path
                visited.add(neighbor)
                queue.append(new_path)

    return None


if __name__ == "__main__":
    graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F', 'G'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E'],
        'G': ['C'],
    }

    print("BFS order:     ", bfs(graph, 'A'))
    print("BFS levels:    ", bfs_levels(graph, 'A'))
    print("Shortest path A → F:", bfs_shortest_path(graph, 'A', 'F'))