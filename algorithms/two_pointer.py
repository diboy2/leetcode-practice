# Time Complexity: O(n log n) where n is array length (due to sort)
# Space Complexity: O(1) or O(n) depending on sort implementation

def two_pointer(arr, target_sum):
    arr.sort()
    i,j = 0, len(arr)-1

    while i < j:
        curr_sum = arr[i] + arr[j]
        if curr_sum < target_sum:
            i+=1
        elif curr_sum > target_sum:
            j-=1
        else:
            return  [i,j]

if __name__ == "__main__":
    tests = [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([1, 3, 5, 7, 9], 10, [0, 4]),
        ([1, 2, 3, 4, 5], 100, None),
        ([-3, -1, 0, 2, 4], 1, [0, 4]),
    ]
    for arr, target, expected in tests:
        result = two_pointer(arr[:], target)
        status = "PASS" if result == expected else "FAIL"
        print(f"  {status}: arr={arr}, target={target} -> {result} (expected {expected})")