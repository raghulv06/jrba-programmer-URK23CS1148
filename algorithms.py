"""Core searching, sorting, duplicate detection, and routing algorithms for VPS."""

import heapq


def binary_search(sorted_items, target):
    """Return the index of target in sorted_items using binary search, or -1 if missing."""
    low = 0
    high = len(sorted_items) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_items[mid] == target:
            return mid
        if sorted_items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


# AI-assisted (Antigravity), checked by me.
def merge_sort(items, key=None):
    """Return a new list sorted ascending by key(item) while preserving stability."""
    if len(items) <= 1:
        return list(items)

    mid = len(items) // 2
    left = merge_sort(items[:mid], key=key)
    right = merge_sort(items[mid:], key=key)

    merged = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        left_key = key(left[i]) if key is not None else left[i]
        right_key = key(right[j]) if key is not None else right[j]
        if left_key <= right_key:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def find_duplicates(ids):
    """Return sorted unique IDs that appear more than once in O(n) detection time."""
    seen = set()
    duplicates = set()
    for item_id in ids:
        if item_id in seen:
            duplicates.add(item_id)
        else:
            seen.add(item_id)
    return merge_sort(list(duplicates))


def top_k_heaviest(parcels, k):
    """Return the k heaviest parcel IDs, breaking weight ties by smaller parcel ID."""
    if k <= 0:
        return []
    ranked = merge_sort(parcels, key=lambda p: (-p[1], p[0]))
    return [parcel_id for parcel_id, _ in ranked[:k]]


def build_graph(rows):
    """Build an undirected weighted graph dict from (town_a, town_b, km) rows."""
    graph = {}
    for town_a, town_b, km in rows:
        graph.setdefault(town_a, {})[town_b] = km
        graph.setdefault(town_b, {})[town_a] = km
    return graph


# AI-assisted (Antigravity), checked by me.
def shortest_route(graph, start, end):
    """Find the shortest route and total km between start and end using Dijkstra's algorithm."""
    if start not in graph:
        raise ValueError(f"Unknown town: {start}")
    if end not in graph:
        raise ValueError(f"Unknown town: {end}")
    if start == end:
        return (0, [start])

    heap = [(0, start)]
    distances = {start: 0}
    previous = {}

    while heap:
        current_dist, town = heapq.heappop(heap)
        if current_dist > distances.get(town, float("inf")):
            continue
        if town == end:
            break
        for neighbour, weight in graph[town].items():
            new_dist = current_dist + weight
            if new_dist < distances.get(neighbour, float("inf")):
                distances[neighbour] = new_dist
                previous[neighbour] = town
                heapq.heappush(heap, (new_dist, neighbour))

    if end not in distances:
        return (None, [])

    route = []
    node = end
    while node is not None:
        route.append(node)
        node = previous.get(node)
    route.reverse()
    return (distances[end], route)
