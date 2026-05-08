# Backtracking Template
# Time Complexity: O(b^d) where b is branching factor, d is depth
# Space Complexity: O(d) for recursion stack

def backtrack(prev, v, adjList, target, out):
    """Generic backtracking for graph traversal"""
    if v == target:  # find_solution
        out.append(prev[:])  # Add copy of current path
        return
    for u in adjList.get(v, []):
        prev.append(u)
        backtrack(prev, u, adjList, target, out)
        prev.pop()  # Undo choice (backtrack)


# Example: Find all paths from source to target in a directed graph
def all_paths_source_target(graph, source=0):
    """
    LeetCode 797. All Paths From Source to Target
    Returns all paths from source to target (last node) in DAG
    """
    n = len(graph)
    target = n - 1
    out = []
    backtrack([source], source, graph, target, out)
    return out


if __name__ == "__main__":
    print("=== Backtracking: All Paths in Graph ===")

    # Test 1: Simple path 0 -> 1 -> 2
    # [[1], [2], []]
    graph1 = [[1], [2], []]
    result1 = all_paths_source_target(graph1, 0)
    expected1 = [[0, 1, 2]]
    assert result1 == expected1, f"Test 1: expected {expected1}, got {result1}"
    print(f"Test 1 passed: {result1}")

    # Test 2: Multiple paths
    # 0 -> 1,2
    # 1 -> 3
    # 2 -> 3
    # Paths: 0->1->3, 0->2->3
    graph2 = [[1, 2], [3], [3], []]
    result2 = all_paths_source_target(graph2, 0)
    expected2 = [[0, 1, 3], [0, 2, 3]]
    assert result2 == expected2, f"Test 2: expected {expected2}, got {result2}"
    print(f"Test 2 passed: {result2}")

    # Test 3: No path to target
    graph3 = [[1], [], [3], []]
    result3 = all_paths_source_target(graph3, 0)
    expected3 = []
    assert result3 == expected3, f"Test 3: expected {expected3}, got {result3}"
    print(f"Test 3 passed: {result3}")

    # Test 4: Multiple paths with branches
    # 0 -> 1, 2
    # 1 -> 3
    # 2 -> 3
    # 3 -> 4 (target)
    graph4 = [[1, 2], [3], [3], [4], []]
    result4 = all_paths_source_target(graph4, 0)
    expected4 = [[0, 1, 3, 4], [0, 2, 3, 4]]
    assert result4 == expected4, f"Test 4: expected {expected4}, got {result4}"
    print(f"Test 4 passed: {result4}")

    print("\nAll backtracking tests passed!")