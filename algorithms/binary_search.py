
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