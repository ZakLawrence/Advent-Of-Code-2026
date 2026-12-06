"""Advent of Code 2026 - Day 6 Solution"""
"https://adventofcode.com/2026/day/6"


def get_connections(data):
    connections = {}
    for line in data:
        line = line.strip()
        ids = line.replace("-", ",").split(",")
        ids = [int(i) for i in ids]
        for idx, i in enumerate(ids):
            if idx == 0:
                to_add = set(ids) - {i}
            else:
                to_add = {ids[0]}
            if i in connections.keys():
                connections[i] |= to_add
            else:
                connections[i] = to_add
    return connections


def graph_dimensions(connections):
    import math
    edges = {k: v for k, v in connections.items() if len(v) == 3}
    s = (len(edges) + 8) / 2
    discriminant = s**2 - 4 * len(connections)
    if discriminant < 0:
        return None
    w = int((s + math.sqrt(discriminant)) / 2)
    h = int((s - math.sqrt(discriminant)) / 2)
    return w, h


def BFS(graph, start_node):
    import math
    from collections import deque
    distance = {}
    visited = {}
    for node in graph.keys():
        distance[node] = math.inf
        visited[node] = False

    queue = deque()
    distance[start_node] = 0
    visited[start_node] = True
    queue.append(start_node)
    while queue:
        current_node = queue.popleft()
        for neighbor in graph[current_node]:
            if visited[neighbor] is False:
                visited[neighbor] = True
                distance[neighbor] = distance[current_node] + 1
                queue.append(neighbor)
    return distance


def reconstruct_grid(graph, A, B, C, width, height):
    dist_A = BFS(graph, A)
    dist_B = BFS(graph, B)
    dist_C = BFS(graph, C)

    coordinates = {}
    for node in graph.keys():
        x = int((dist_A[node] - dist_B[node] + width - 1) / 2)
        y = int((dist_A[node] - dist_C[node] + height - 1) / 2)
        coordinates[node] = (x, y)
    return coordinates


def order_corners(graph, corners):
    from itertools import combinations
    distances = {}
    for corner in corners:
        distances[corner] = BFS(graph, corner)
    pair_distance = []
    for pair in combinations(corners, 2):
        dist = distances[pair[0]][pair[1]]
        pair_distance.append((pair[0], pair[1], dist))
    pair_distance = sorted(pair_distance, key=lambda x: x[2], reverse=True)
    (A, _, d1) = pair_distance[0]
    (B, C, d2) = pair_distance[1]
    assert d1 == d2
    return A, B, C


def part1(data):
    connections = get_connections(data)
    corners = [k for k, v in connections.items() if len(v) == 2]
    width, height = graph_dimensions(connections)
    A, B, C = order_corners(connections, corners)
    coordinates = reconstruct_grid(connections, A, B, C, width, height)
    coordinates = {v: k for k, v in coordinates.items()}
    mid = (width // 2, height // 2)
    return coordinates[mid]


def rotate_grid(coordinates, centre):
    new_coords = {}
    for key, v in coordinates.items():
        x, y = v
        h, k = centre
        x = x - h
        y = y - k
        x, y = -y, x
        x = x + h
        y = y + k
        new_coords[key] = (x, y)
    return new_coords


def transform_grid(coordinates, height, width):
    transformations = []
    for reflect in [True, False]:
        for rotations in range(4):
            new_coords = {}

            for node, (x, y) in coordinates.items():
                if reflect:
                    x = width - 1 - x
                for _ in range(rotations):
                    x, y = -y, x

                new_coords[node] = (x, y)
            min_x = min(x for x, y in new_coords.values())
            min_y = min(y for x, y in new_coords.values())

            new_coords = {
                node: (x - min_x, y - min_y)
                for node, (x, y) in new_coords.items()
            }
            transformations.append(new_coords)
    return transformations


def part2(data):
    check_coords = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35)
    }
    p1 = check_coords[1]
    p2 = check_coords[2]
    p3 = check_coords[3]
    dp12 = (p1[0] - p2[0], p1[1] - p2[1])
    dp13 = (p1[0] - p3[0], p1[1] - p3[1])

    connections = get_connections(data)
    corners = [k for k, v in connections.items() if len(v) == 2]
    width, height = graph_dimensions(connections)
    A, B, C = order_corners(connections, corners)
    coordinates = reconstruct_grid(connections, A, B, C, width, height)
    orientations = transform_grid(coordinates, width, height)
    for transformation in orientations:
        t1 = transformation[1]
        t2 = transformation[2]
        t3 = transformation[3]
        dt12 = (t1[0] - t2[0], t1[1] - t2[1])
        dt13 = (t1[0] - t3[0], t1[1] - t3[1])
        if (dt12 == dp12) and (dt13 == dp13):
            tp = transformation[2026]
            return (p1[0] + tp[0] - t1[0], p1[1] + tp[1] - t1[1])


if __name__ == "__main__":
    pass
