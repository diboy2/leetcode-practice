# Linked List Operations
# Time Complexity: insert/pop at head - O(1), search - O(n)
# Space Complexity: O(n) where n is number of nodes

class ListNode:
    def __init__(self, val=None, next_ptr=None, prev_ptr=None):
        self.val = val
        self.next_ptr = next_ptr
        self.prev_ptr = prev_ptr

class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def insert(self, val):
        node = ListNode(val, self.head)
        self.head = node
        self.size+=1

    def pop(self):
        if self.head is not None:
            val = self.head.val
            self.head = self.head.next_ptr
            self.size-=1
            return val
        return None

    def __str__(self):
        vals = []
        curr = self.head
        while curr:
            vals.append(str(curr.val))
            curr = curr.next_ptr
        return " -> ".join(vals)
# Rereview
class DoubleLinkedList:
    def __init__(self):
        self.head = ListNode()
        self.tail = ListNode()
        # sentinels to avoid edge cases: removing at the end of the node.
        self.head.next_ptr = self.tail
        self.tail.prev_ptr = self.head

    def pop_left(self):
        if self.head.next_ptr != self.tail:
            node = self.head.next_ptr
            # Move pointer to next node
            self.head.next_ptr = node.next_ptr
            # Detach next node from previous node
            node.next_ptr.prev_ptr= self.head
            # Detach popped node
            node.next_ptr = None
            node.prev_ptr = None
            return node.val
        return None

    def pop_right(self):
        if self.tail.prev_ptr != self.head:
            node = self.tail.prev_ptr
            self.tail.prev_ptr = node.prev_ptr
            node.prev_ptr.next_ptr = self.tail
            node.next_ptr = None
            node.prev_ptr = None
            return node.val
        return None

    def insert_left(self, val):
        node = ListNode(val,self.head.next_ptr, self.head)
        self.head.next_ptr.prev_ptr = node
        self.head.next_ptr = node

    def insert_right(self, val):
        node = ListNode(val, self.tail, self.tail.prev_ptr)
        self.tail.prev_ptr.next_ptr = node
        self.tail.prev_ptr = node

    def __str__(self):
        vals = []
        curr = self.head.next_ptr
        while curr != self.tail:
            vals.append(str(curr.val))
            curr = curr.next_ptr
        return " <-> ".join(vals)


if __name__ == "__main__":
    ll = LinkedList()
    ll.insert(3)
    ll.insert(2)
    ll.insert(1)
    print(f"After inserting 3, 2, 1: {ll}")
    print(f"Size: {ll.size}")

    val = ll.pop()
    print(f"Popped: {val}")
    print(f"After pop: {ll}")
    print(f"Size: {ll.size}")

    val = ll.pop()
    print(f"Popped: {val}")
    print(f"After pop: {ll}")
    print(f"Size: {ll.size}")

    val = ll.pop()
    print(f"Popped: {val}")
    print(f"After pop: {ll}")
    print(f"Size: {ll.size}")

    val = ll.pop()
    print(f"Pop from empty list: {val}")