import heapq

# Time Complexity: Insert => O(n log(n)) if doing n times, n is the number of values, Pop => O(log(n)), u have to rebalance
# Heapify is O(n)
# Space Complexity: O(n), n is the number of values

def min_heap_push(min_heap, val, cntr,  obj):
    item = (val, cntr, obj)
    heapq.heappush(min_heap, item)

def min_heap_pop(min_heap):
    item = heapq.heappop(min_heap)
    val, cntr, obj = item
    return obj

def max_heap_push(max_heap, val, cntr, obj):
    item = (-val, cntr, obj)
    heapq.heappush(max_heap, item)

def max_heap_pop(max_heap):
    item = heapq.heappop(max_heap)
    val, cntr, obj = item
    return obj

if __name__ == "__main__":
    # Test min heap
    heap = []
    cntr = 0

    min_heap_push(heap, 5, cntr, "task_c")
    cntr += 1
    min_heap_push(heap, 1, cntr, "task_a")
    cntr += 1
    min_heap_push(heap, 3, cntr, "task_b")
    cntr += 1

    print("Min heap (ascending):")
    while heap:
        obj = min_heap_pop(heap)
        print(f"  {obj}")

    # Test max heap
    heap = []
    cntr = 0

    max_heap_push(heap, 5, cntr, "task_c")
    cntr += 1
    max_heap_push(heap, 1, cntr, "task_a")
    cntr += 1
    max_heap_push(heap, 3, cntr, "task_b")
    cntr += 1

    print("Max heap (descending):")
    while heap:
        obj = max_heap_pop(heap)
        print(f"  {obj}")
