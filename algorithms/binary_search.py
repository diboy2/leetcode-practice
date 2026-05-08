
# Worst Time Complexity: O(log n), n is the number of array values
# Space Complexity: O(1)
def binary_search(sorted_arr, target_value):
    l, r = 0, len(sorted_arr) - 1
    while l <= r:
        mid = (l + r) // 2
        if sorted_arr[mid] == target_value:
            return mid
        elif sorted_arr[mid] < target_value:
            l = mid+1
        else:
            r = mid -1
    return -1


if __name__ == "__main__":
    # Test 1: Target exists in middle
    arr1 = [1, 2, 3, 4, 5]
    result1 = binary_search(arr1, 3)
    print(f"Test 1: Search 3 in {arr1} -> Index {result1} (expected 2)")
    assert result1 == 2

    # Test 2: Target at beginning
    arr2 = [1, 2, 3, 4, 5]
    result2 = binary_search(arr2, 1)
    print(f"Test 2: Search 1 in {arr2} -> Index {result2} (expected 0)")
    assert result2 == 0

    # Test 3: Target at end
    arr3 = [1, 2, 3, 4, 5]
    result3 = binary_search(arr3, 5)
    print(f"Test 3: Search 5 in {arr3} -> Index {result3} (expected 4)")
    assert result3 == 4

    # Test 4: Target not found
    arr4 = [1, 2, 3, 4, 5]
    result4 = binary_search(arr4, 6)
    print(f"Test 4: Search 6 in {arr4} -> Index {result4} (expected -1)")
    assert result4 == -1

    # Test 5: Empty array
    arr5 = []
    result5 = binary_search(arr5, 1)
    print(f"Test 5: Search 1 in {arr5} -> Index {result5} (expected -1)")
    assert result5 == -1

    # Test 6: Single element
    arr6 = [42]
    result6 = binary_search(arr6, 42)
    print(f"Test 6: Search 42 in {arr6} -> Index {result6} (expected 0)")
    assert result6 == 0

    # Test 7: Large array
    arr7 = list(range(1000))
    result7 = binary_search(arr7, 777)
    print(f"Test 7: Search 777 in range(1000) -> Index {result7} (expected 777)")
    assert result7 == 777

    print("\nAll binary_search tests passed!")