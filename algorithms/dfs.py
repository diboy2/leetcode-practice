import collections
# Time Complexity: O(v+ e) where v is number of nodes, e is number of edges.
# Space Complexity: O(v + e) where v is number of nodes, e is number of edges. Space is the adjacency list
def dfs_iterative(start, adj_list):
    st = collections.deque([start])
    visited = set([start])
    while st:
        u = st.pop()
        print(f"u: {u}")
        for v in adj_list[u]:
            if v not in visited:
                visited.add(v)
                st.append(v)

def dfs_recursive(start, adj_list):
    visited = set([start])
    def dfs(u):
        nonlocal visited, adj_list
        print(f"u: {u}")
        #Reversed to follow the same as recurse
        for v in reversed(adj_list[u]):
            if v not in visited:
                visited.add(v)
                dfs(v)
    dfs(start)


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
    print("DFS starting from node 0:")
    dfs_iterative(0, adj_list)
    dfs_recursive(0, adj_list)