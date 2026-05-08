from typing import List


class Solution:
    def findMedianSortedArrays(
        self, nums1: List[int], nums2: List[int]
    ) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        m, n = len(nums1), len(nums2)
        l, r = 0, m

        while l <= r:
            # partition_a: number of elements from nums1 in the left half
            # partition_b: number of elements from nums2 in the left half
            # Left half must contain (m+n+1)//2 elements total (ceil of half)
            # Left half contains the median if odd
            # +1 ensures left gets extra element when total is odd
            partition_a = (l + r) // 2
            partition_b = (m + n + 1) // 2 - partition_a  # remaining from nums2

            max_left_a = float("-inf") if partition_a - 1 < 0 else nums1[partition_a - 1]
            min_right_a = float("inf") if partition_a == m else nums1[partition_a]
            max_left_b = float("-inf") if partition_b - 1 < 0 else nums2[partition_b - 1]
            min_right_b = float("inf") if partition_b == n else nums2[partition_b]

            if max_left_a <= min_right_b and max_left_b <= min_right_a:
                if (m + n) % 2 == 0:
                    return (max(max_left_a, max_left_b) + min(min_right_a, min_right_b)) / 2
                else:
                    return max(max_left_a, max_left_b)

            elif max_left_a > min_right_b:
                r = partition_a -1
            elif max_left_b > min_right_a:
                l = partition_a + 1
        return -1


if __name__ == "__main__":
    sol = Solution()

    # Test 1: Basic case - even total length
    # nums1 = [1, 3], nums2 = [2] -> merged [1, 2, 3], median = 2
    result1 = sol.findMedianSortedArrays([1, 3], [2])
    expected1 = 2.0
    assert result1 == expected1, f"Test 1: expected {expected1}, got {result1}"
    print(f"Test 1 passed: {result1}")

    # Test 2: Basic case - even total length
    # nums1 = [1, 2], nums2 = [3, 4] -> merged [1, 2, 3, 4], median = (2+3)/2 = 2.5
    result2 = sol.findMedianSortedArrays([1, 2], [3, 4])
    expected2 = 2.5
    assert result2 == expected2, f"Test 2: expected {expected2}, got {result2}"
    print(f"Test 2 passed: {result2}")

    # Test 3: One empty array
    # nums1 = [], nums2 = [1] -> merged [1], median = 1
    result3 = sol.findMedianSortedArrays([], [1])
    expected3 = 1.0
    assert result3 == expected3, f"Test 3: expected {expected3}, got {result3}"
    print(f"Test 3 passed: {result3}")

    # Test 4: Both arrays with single element
    # nums1 = [1], nums2 = [2] -> merged [1, 2], median = (1+2)/2 = 1.5
    result4 = sol.findMedianSortedArrays([1], [2])
    expected4 = 1.5
    assert result4 == expected4, f"Test 4: expected {expected4}, got {result4}"
    print(f"Test 4 passed: {result4}")

    # Test 5: Overlapping ranges
    # nums1 = [1, 5, 9], nums2 = [2, 3, 4, 6, 7, 8] -> merged [1, 2, 3, 4, 5, 6, 7, 8, 9], median = 5
    result5 = sol.findMedianSortedArrays([1, 5, 9], [2, 3, 4, 6, 7, 8])
    expected5 = 5.0
    assert result5 == expected5, f"Test 5: expected {expected5}, got {result5}"
    print(f"Test 5 passed: {result5}")

    # Test 6: nums1 all smaller than nums2
    # nums1 = [1, 2], nums2 = [3, 4, 5] -> merged [1, 2, 3, 4, 5], median = 3
    result6 = sol.findMedianSortedArrays([1, 2], [3, 4, 5])
    expected6 = 3.0
    assert result6 == expected6, f"Test 6: expected {expected6}, got {result6}"
    print(f"Test 6 passed: {result6}")

    print("\nAll tests passed!")
