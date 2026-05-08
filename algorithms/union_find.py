# Time Complexity: O(α(n)) ≈ O(1) per operation, where α is inverse Ackermann function (effectively constant)
# Space Complexity: O(n) for parent and rank arrays, where n is number of nodes

def union_find(num_nodes, adj_list):
    rank = [ 1 for _ in range(num_nodes)]
    root = [ i for i in range(num_nodes)]

    def get_root(u):
        if root[u] != u:
            return get_root(root[u])
        return root[u]
    def union(u,v):
        root_u = get_root(u)
        root_v = get_root(v)
        if root_u != root_v:
            if rank[root_u] > rank[root_v]:
                root[root_v] = root_u
            elif rank[root_u] < rank[root_v]:
                root[root_u] = root_v
            else:
                root[root_v] = root_u
                rank[root_u]+=1
    for u in adj_list:
        for v in adj_list[u]:
            union(v,u)
    root_set = {get_root(i) for i in range(num_nodes)}
    return len(root_set)


if __name__ == "__main__":
    # Each test graph is treated as undirected: include edges both ways in adj_list
    adj_1 = {
        0: [1],
        1: [0, 2],
        2: [1],
        3: []
    }
    assert union_find(4, adj_1) == 2

    adj_2 = {
        0: [1],
        1: [0],
        2: [3],
        3: [2],
        4: []
    }
    assert union_find(5, adj_2) == 3

    adj_3 = {
        0: [],
        1: [],
        2: [],
    }
    assert union_find(3, adj_3) == 3

    adj_4 = {
        0: [1, 2, 3],
        1: [0, 2, 3],
        2: [0, 1, 3],
        3: [0, 1, 2],
    }
    assert union_find(4, adj_4) == 1

    print("All tests passed")
