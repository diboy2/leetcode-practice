# Time Complexity: O(E log V) where V is vertices and E is edges (using min-heap)
# Space Complexity: O(V + E) for visited set and adjacency list

import heapq
import collections

def prim(num_nodes, adj_list):
    start = 0
    min_heap = [(0,0)]
    min_span_tree = collections.defaultdict(int)
    while min_heap:
        u_cost, u = heapq.heappop(min_heap)
        if u not in min_span_tree:
            min_span_tree[u] = u_cost
            for v_cost, v in adj_list[u]:
                if v not in min_span_tree:
                    heapq.heappush(min_heap,(v_cost, v))
    return sum(min_span_tree.values()) if num_nodes == len(min_span_tree.keys()) else -1


if __name__ == "__main__":
    # Test 1: Simple triangle graph
    # 0 --1-- 1
    # |       |
    # 3       2
    # |       |
    # +---2---+
    # MST: edges (0-1: 1) and (1-2: 2) = total 3
    adj_1 = {
        0: [(1, 1), (3, 2)],
        1: [(1, 0), (2, 2)],
        2: [(2, 1), (3, 0)]
    }
    result_1 = prim(3, adj_1)
    assert result_1 == 3, f"Test 1 failed: {result_1} != 3"
    print(f"Test 1 passed: MST cost = {result_1}")

    # Test 2: Linear graph
    # 0 --5-- 1 --3-- 2
    # MST: all edges (5 + 3 = 8)
    adj_2 = {
        0: [(5, 1)],
        1: [(5, 0), (3, 2)],
        2: [(3, 1)]
    }
    result_2 = prim(3, adj_2)
    assert result_2 == 8, f"Test 2 failed: {result_2} != 8"
    print(f"Test 2 passed: MST cost = {result_2}")

    # Test 3: Complete graph with 4 nodes
    # Choose minimum edges to span all nodes
    adj_3 = {
        0: [(1, 1), (2, 2), (3, 3)],
        1: [(1, 0), (4, 2), (5, 3)],
        2: [(2, 0), (4, 1), (6, 3)],
        3: [(3, 0), (5, 1), (6, 2)]
    }
    result_3 = prim(4, adj_3)
    # MST: 0-1 (1), 0-2 (2), 0-3 (3) = 6
    assert result_3 == 6, f"Test 3 failed: {result_3} != 6"
    print(f"Test 3 passed: MST cost = {result_3}")

    # Test 4: Disconnected graph
    # 0 --1-- 1    2 (isolated)
    adj_4 = {
        0: [(1, 1)],
        1: [(1, 0)],
        2: []
    }
    result_4 = prim(3, adj_4)
    assert result_4 == -1, f"Test 4 failed: {result_4} != -1"
    print(f"Test 4 passed: Disconnected graph returned {result_4}")

    print("\nAll tests passed!")
