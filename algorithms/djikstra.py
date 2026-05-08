# Time Complexity: O((V + E) log V) where V is vertices and E is edges
# Space Complexity: O(V) for distance array and priority queue

import heapq
def dijkstra(adj_list, start, num_nodes):
    min_heap = [(0, start)]
    visited = set()

    min_paths = []
    while min_heap:
        u_dist, u = heapq.heappop(min_heap)
        if u in visited:
            continue
        visited.add(u)
        min_paths.append((u_dist, u))
        for v_dist, v in adj_list[u]:
            if v not in visited:
                heapq.heappush(min_heap, (u_dist + v_dist, v))
    return min_paths


if __name__ == "__main__":
    # Test 1: Simple linear graph
    # 0 --5--> 1 --3--> 2
    adj_1 = {
        0: [(5, 1)],
        1: [(3, 2)],
        2: []
    }
    result_1 = dijkstra(adj_1, 0, 3)
    expected_1 = [(0, 0), (5, 1), (8, 2)]
    assert result_1 == expected_1, f"Test 1 failed: {result_1} != {expected_1}"
    print(f"Test 1 passed: {result_1}")

    # Test 2: Graph with multiple paths
    # 0 --1--> 1 --2--> 2
    # |                 ^
    # +-------4---------+
    adj_2 = {
        0: [(1, 1), (4, 2)],
        1: [(2, 2)],
        2: []
    }
    result_2 = dijkstra(adj_2, 0, 3)
    expected_2 = [(0, 0), (1, 1), (3, 2)]
    assert result_2 == expected_2, f"Test 2 failed: {result_2} != {expected_2}"
    print(f"Test 2 passed: {result_2}")

    # Test 3: Disconnected graph
    adj_3 = {
        0: [(1, 1)],
        1: [],
        2: []
    }
    result_3 = dijkstra(adj_3, 0, 3)
    expected_3 = [(0, 0), (1, 1)]
    assert result_3 == expected_3, f"Test 3 failed: {result_3} != {expected_3}"
    print(f"Test 3 passed: {result_3}")

    print("\nAll tests passed!")
