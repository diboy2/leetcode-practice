# Time Complexity: O(V * E) where V is vertices and E is edges
# Space Complexity: O(V) for distance array

def bellman_ford(num_nodes, edges, source):
    # Initially distance from source to all other vertices
    # is not known(Infinite) e.g. 1e8.
    min_dist = [float("inf") for _ in range(num_nodes)]
    min_dist[source] = 0

    # Relaxation of all the edges V times, not (V - 1) as we
    # need one additional relaxation to detect negative cycle
    for i in range(num_nodes):
        for edge in edges:
            u, v, wt = edge
            if min_dist[u] != float("inf") and min_dist[u] + wt < min_dist[v]:
                # If this is the Vth relaxation, then there
                # is a negative cycle
                if i == num_nodes - 1:
                    return -1
                # Update shortest distance to node v
                min_dist[v] = min_dist[u] + wt
    return min_dist


if __name__ == "__main__":
    # Test 1: Simple graph without negative cycle
    # 0 --1--> 1 --2--> 2
    edges_1 = [(0, 1, 1), (1, 2, 2)]
    result_1 = bellman_ford(3, edges_1, 0)
    expected_1 = [0, 1, 3]
    assert result_1 == expected_1, f"Test 1 failed: {result_1} != {expected_1}"
    print(f"Test 1 passed: {result_1}")

    # Test 2: Graph with negative cycle
    # 0 --1--> 1 --(-2)--> 2 --1--> 1
    edges_2 = [(0, 1, 1), (1, 2, -2), (2, 1, 1)]
    result_2 = bellman_ford(3, edges_2, 0)
    expected_2 = -1
    assert result_2 == expected_2, f"Test 2 failed: {result_2} != {expected_2}"
    print(f"Test 2 passed: Negative cycle detected")

    # Test 3: Graph with negative edge but no cycle
    # 0 --(-1)--> 1 --2--> 2
    edges_3 = [(0, 1, -1), (1, 2, 2)]
    result_3 = bellman_ford(3, edges_3, 0)
    expected_3 = [0, -1, 1]
    assert result_3 == expected_3, f"Test 3 failed: {result_3} != {expected_3}"
    print(f"Test 3 passed: {result_3}")

    # Test 4: Disconnected graph
    # 0 --1--> 1, 2 isolated
    edges_4 = [(0, 1, 1)]
    result_4 = bellman_ford(3, edges_4, 0)
    expected_4 = [0, 1, float("inf")]
    assert result_4 == expected_4, f"Test 4 failed: {result_4} != {expected_4}"
    print(f"Test 4 passed: {result_4}")

    print("\nAll tests passed!")