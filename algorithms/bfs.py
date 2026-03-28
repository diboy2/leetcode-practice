import collections

# Time Complexity: O(v + e) where v is number of nodes, e is number of edges.
# Space Complexity: O(v + e) where v is number of nodes, e is number of edges. Space is the adjacency list
def bfs_iterative(start, adj_list):
    que = collections.deque([start])
    visited = set([start])
    while que:
        u = que.popleft()
        print(f"u: {u}")
        for v in adj_list[u]:
            if v not in visited:
                visited.add(v)
                que.append(v)

def bfs_recursive(start, adj_list):
    que = collections.deque([start])
    visited = set([start])
    def bfs(que):
        nonlocal visited, adj_list
        if que:
            u = que.popleft()
            print(f"u: {u}")
            for v in adj_list[u]:
                if v not in visited:
                    visited.add(v)
                    que.append(v)
            bfs(que)
    bfs(que)

# Test the function
if __name__ == "__main__":
    # Simple graph: 0 -- 1 -- 2
    #                \
    #                 3
    adj_list = {
        0: [1, 3],
        1: [0, 2],
        2: [1],
        3: [0]
    }
    print("BFS starting from node 0:")
    bfs_iterative(0, adj_list)
    bfs_recursive(0, adj_list)