# Time Complexity: O(V + E) where V is vertices and E is edges (Kahn's algorithm)
# Space Complexity: O(V + E) for in-degree array and adjacency list

import collections
def topological_sort(num_vertices, adj_list):
    in_degrees = [ 0 for _ in range(num_vertices)]
    for u in adj_list:
        for v in adj_list[u]:
            in_degrees[v]+=1

    queue = collections.deque()
    for u in range(num_vertices):
        if in_degrees[u] == 0:
            queue.append(u)
    out = []
    while queue:
        u = queue.popleft()
        out.append(u)
        for v in adj_list[u]:
            in_degrees[v]-=1
            if in_degrees[v] == 0:
                queue.append(v)
    return out if len(out) == num_vertices else -1


if __name__ == "__main__":
    def assert_valid_topo_order(order, num_vertices, edges):
        assert isinstance(order, list)
        assert len(order) == num_vertices
        assert set(order) == set(range(num_vertices))
        pos = {node: i for i, node in enumerate(order)}
        for u, v in edges:
            assert pos[u] < pos[v]

    def build_adj_list(num_vertices, edges):
        adj_list = collections.defaultdict(list)
        for u, v in edges:
            adj_list[u].append(v)
        for u in range(num_vertices):
            adj_list[u]
        return adj_list

    num_vertices_1 = 4
    edges_1 = [(0, 1), (1, 2), (2, 3)]
    adj_list_1 = build_adj_list(num_vertices_1, edges_1)
    order_1 = topological_sort(num_vertices_1, adj_list_1)
    assert_valid_topo_order(order_1, num_vertices_1, edges_1)

    num_vertices_2 = 4
    edges_2 = [(0, 1), (2, 3)]
    adj_list_2 = build_adj_list(num_vertices_2, edges_2)
    order_2 = topological_sort(num_vertices_2, adj_list_2)
    assert_valid_topo_order(order_2, num_vertices_2, edges_2)

    num_vertices_3 = 4
    edges_3 = [(0, 1), (0, 2), (1, 3), (2, 3)]
    adj_list_3 = build_adj_list(num_vertices_3, edges_3)
    order_3 = topological_sort(num_vertices_3, adj_list_3)
    assert_valid_topo_order(order_3, num_vertices_3, edges_3)

    num_vertices_4 = 3
    edges_4 = [(0, 1), (1, 2), (2, 0)]
    adj_list_4 = build_adj_list(num_vertices_4, edges_4)
    order_4 = topological_sort(num_vertices_4, adj_list_4)
    assert order_4 == -1

    print("All tests passed")

