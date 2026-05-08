# Time Complexity: O(1) for all operations
# Space Complexity: O(n) where n is number of elements in stack

import collections


st = collections.deque()

def stack_push(st, val):
    st.append(val)

def stack_pop(st):
    return st.pop()

# Monotonic Decreasing Stack - Classic pattern for Next Greater Element problems
# Time Complexity: O(n) - each element pushed/popped at most once
# Space Complexity: O(n) - stack storage
#
# Common LeetCode problems:
# - 496. Next Greater Element I
# - 503. Next Greater Element II
# - 739. Daily Temperatures
# - 42. Trapping Rain Water
# - 84. Largest Rectangle in Histogram
#
# Pattern: For each element, pop smaller elements from stack.
# The current element is the "next greater" for popped elements.
def decreasing_stack_nge(elements):
    """
    Returns array where result[i] is the next greater element to the right.
    If no greater element exists, stores -1 (or 0 for distance problems).
    """
    n = len(elements)
    result = [-1] * n  # -1 means no greater element found
    st = collections.deque()  # stores indices

    for i in range(n):
        # While current element is greater than stack top,
        # it is the "next greater" for the element at stack top
        while st and elements[st[-1]] < elements[i]:
            idx = st.pop()
            result[idx] = elements[i]  # or i - idx for distance
        st.append(i)

    return result

# Monotonic Increasing Stack - Classic pattern for Next Smaller Element problems
# Time Complexity: O(n) - each element pushed/popped at most once
# Space Complexity: O(n) - stack storage
#
# Common LeetCode problems:
# - 496. Next Smaller Element I (similar to NGE but for smaller)
# - 739. Daily Temperatures (can use either)
# - 84. Largest Rectangle in Histogram (uses increasing stack)
# - 907. Sum of Subarray Minimums
#
# Pattern: For each element, pop greater elements from stack.
# The current element is the "next smaller" for popped elements.
def increasing_stack_nse(elements):
    """
    Returns array where result[i] is the next smaller element to the right.
    If no smaller element exists, stores -1.
    """
    n = len(elements)
    result = [-1] * n  # -1 means no smaller element found
    st = collections.deque()  # stores indices

    for i in range(n):
        # While current element is smaller than stack top,
        # it is the "next smaller" for the element at stack top
        while st and elements[st[-1]] > elements[i]:
            idx = st.pop()
            result[idx] = elements[i]  # or i - idx for distance
        st.append(i)

    return result

def main():
    print("=== Basic Stack Tests ===")
    st = collections.deque()
    stack_push(st, 1)
    stack_push(st, 2)
    stack_push(st, 3)
    print(f"Pushed 1,2,3. Stack: {list(st)}")

    val = stack_pop(st)
    print(f"Popped: {val} (expected 3)")
    assert val == 3

    val = stack_pop(st)
    print(f"Popped: {val} (expected 2)")
    assert val == 2
    print("Basic stack tests passed!\n")

    print("=== Decreasing Stack (Next Greater Element) Tests ===")
    # Test 1: [4, 5, 2, 10] -> NGE: [5, 10, 10, -1]
    arr1 = [4, 5, 2, 10]
    result1 = decreasing_stack_nge(arr1)
    expected1 = [5, 10, 10, -1]
    print(f"Input: {arr1}")
    print(f"NGE: {result1} (expected {expected1})")
    assert result1 == expected1

    # Test 2: [1, 2, 3, 4] -> NGE: [2, 3, 4, -1] (strictly increasing)
    arr2 = [1, 2, 3, 4]
    result2 = decreasing_stack_nge(arr2)
    expected2 = [2, 3, 4, -1]
    print(f"Input: {arr2}")
    print(f"NGE: {result2} (expected {expected2})")
    assert result2 == expected2

    # Test 3: [4, 3, 2, 1] -> NGE: [-1, -1, -1, -1] (decreasing, no NGE)
    arr3 = [4, 3, 2, 1]
    result3 = decreasing_stack_nge(arr3)
    expected3 = [-1, -1, -1, -1]
    print(f"Input: {arr3}")
    print(f"NGE: {result3} (expected {expected3})")
    assert result3 == expected3
    print("Decreasing stack tests passed!\n")

    print("=== Increasing Stack (Next Smaller Element) Tests ===")
    # Test 1: [5, 4, 3, 2, 1] -> NSE: [-1, -1, -1, -1, -1] (no smaller)
    arr4 = [5, 4, 3, 2, 1]
    result4 = increasing_stack_nse(arr4)
    expected4 = [-1, -1, -1, -1, -1]
    print(f"Input: {arr4}")
    print(f"NSE: {result4} (expected {expected4})")
    assert result4 == expected4

    # Test 2: [1, 2, 3, 4] -> NSE: [-1, -1, -1, -1] (increasing, no NSE)
    arr5 = [1, 2, 3, 4]
    result5 = increasing_stack_nse(arr5)
    expected5 = [-1, -1, -1, -1]
    print(f"Input: {arr5}")
    print(f"NSE: {result5} (expected {expected5})")
    assert result5 == expected5

    # Test 3: [3, 1, 2, 4] -> NSE: [1, -1, -1, -1]
    arr6 = [3, 1, 2, 4]
    result6 = increasing_stack_nse(arr6)
    expected6 = [1, -1, -1, -1]
    print(f"Input: {arr6}")
    print(f"NSE: {result6} (expected {expected6})")
    assert result6 == expected6
    print("Increasing stack tests passed!\n")

    print("All tests passed!")

if __name__ == "__main__":
    main()
