# Time Complexity: O(E log E) where E is number of edges (sorting edges)
# Space Complexity: O(V + E) where V is vertices and E is edges (for union-find and edge storage)

import heapq

def kruskal(adj_list, num_nodes):
    root = [i for i in range(num_nodes)]
    rank = [1 for _ in range(num_nodes)]

    def get_root(u):
        if root[u]!= u:
            root[u] = get_root(root[u])
        return root[u]
    def union(u,v):
        u_root, v_root = get_root(u), get_root(v)
        u_root_rank, v_root_rank = rank[u_root], rank[v_root]
        if u_root_rank > v_root_rank:
            root[v_root] = u_root
        elif u_root_rank < v_root_rank:
            root[u_root] = v_root
        else:
            root[v_root] = u_root
            rank[u_root]+=1

    min_heap = []
    for u in adj_list:
        for weight, v in adj_list[u]:
            min_heap.append((weight, u, v))
    heapq.heapify(min_heap)

    # Popping is different based on directed vs undirected. Assume undirected
    min_span_tree = []
    while len(min_span_tree) < num_nodes - 1 and min_heap:
        weight, u, v = heapq.heappop(min_heap)
        if get_root(u) != get_root(v):
            union(u,v)
            min_span_tree.append((weight, u, v))
    if len(min_span_tree) < num_nodes - 1:
        return -1

    return min_span_tree


if __name__ == "__main__":
    # Test 1: Simple connected graph (triangle)
    print("Test 1: Triangle graph")
    print("Edges: 0-1 (1), 1-2 (2), 0-2 (3)")
    adj_1 = {
        0: [(1, 1), (3, 2)],
        1: [(1, 0), (2, 2)],
        2: [(2, 1), (3, 0)]
    }
    result_1 = kruskal(adj_1, 3)
    print(f"MST edges: {result_1}")
    if result_1 != -1:
        total_cost = sum(w for w, _, _ in result_1)
        print(f"Total MST cost: {total_cost}")
    print()

    # Test 2: Linear graph
    print("Test 2: Linear graph")
    print("Edges: 0-1 (5), 1-2 (3)")
    adj_2 = {
        0: [(5, 1)],
        1: [(5, 0), (3, 2)],
        2: [(3, 1)]
    }
    result_2 = kruskal(adj_2, 3)
    print(f"MST edges: {result_2}")
    if result_2 != -1:
        total_cost = sum(w for w, _, _ in result_2)
        print(f"Total MST cost: {total_cost}")
    print()

    # Test 3: Disconnected graph
    print("Test 3: Disconnected graph")
    print("Edges: 0-1 (1), isolated node 2")
    adj_3 = {
        0: [(1, 1)],
        1: [(1, 0)],
        2: []
    }
    result_3 = kruskal(adj_3, 3)
    print(f"Result: {result_3} (should be -1 for disconnected)")
    print()

    # Test 4: Larger graph with multiple possible MSTs
    print("Test 4: Graph with equal weight edges")
    adj_4 = {
        0: [(1, 1), (1, 2)],
        1: [(1, 0), (1, 2)],
        2: [(1, 0), (1, 1)]
    }
    result_4 = kruskal(adj_4, 3)
    print(f"MST edges: {result_4}")
    if result_4 != -1:
        total_cost = sum(w for w, _, _ in result_4)
        print(f"Total MST cost: {total_cost} (should be 2)")
    print()

    print("All tests completed!")
