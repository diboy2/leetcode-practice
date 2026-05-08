class LinkedListNode:
    def __init__(self, val, next_ptr=None):
        self.val = val
        self.next_ptr = next_ptr

# Time Complexity: O(n) where n is number of nodes (fast pointer traverses at most n/2 steps)
# Space Complexity: O(1) - only uses two pointers

def slow_fast_ptr(head:LinkedListNode):
    if head is None:
        return False
    fast, slow = head, head

    while fast and fast.next_ptr:
        slow = slow.next_ptrgtg
        fast = fast.next_ptr.next_ptr
        if fast == slow:
            print("There is a cycle")
            return True
    return False


if __name__ == "__main__":
    test_cases = []

    test_cases.append((None, False, "empty"))

    a = LinkedListNode("a")
    test_cases.append((a, False, "single_no_cycle"))

    b = LinkedListNode("b")
    b.next_ptr = b
    test_cases.append((b, True, "single_self_cycle"))

    c1 = LinkedListNode(1)
    c2 = LinkedListNode(2)
    c3 = LinkedListNode(3)
    c1.next_ptr = c2
    c2.next_ptr = c3
    test_cases.append((c1, False, "three_no_cycle"))

    d1 = LinkedListNode(1)
    d2 = LinkedListNode(2)
    d3 = LinkedListNode(3)
    d4 = LinkedListNode(4)
    d1.next_ptr = d2
    d2.next_ptr = d3
    d3.next_ptr = d4
    d4.next_ptr = d2
    test_cases.append((d1, True, "four_cycle_to_second"))

    passed = 0
    for head, expected, name in test_cases:
        got = slow_fast_ptr(head)
        ok = got == expected
        print(f"{name}: expected={expected} got={got} => {'PASS' if ok else 'FAIL'}")
        assert ok, f"{name}: expected={expected} got={got}"
        passed += 1

    print(f"Passed {passed}/{len(test_cases)} tests")