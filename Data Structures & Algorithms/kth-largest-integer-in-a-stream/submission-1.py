class KthLargest:
    # Time: O(n log n) worst-case when trimming n - k items (O(n) to heapify) | Space: O(n) initially, O(k) after trimming
    def __init__(self, k: int, nums: List[int]):
        # Save target heap size k so add() can enforce the cap later
        self.count = k

        # Rearrange nums in-place into a valid Min-Heap (smallest item pinned at index 0)
        heapq.heapify(nums)
        self.min_heap = nums

        # Evict the smallest elements until only the k largest elements remain
        while len(self.min_heap) > k:
            heapq.heappop(self.min_heap)

    # Time: O(log k) | Space: O(1) extra space (heap stays capped at size k)
    def add(self, val: int) -> int:
        # Insert the new stream value and bubble it into heap position
        heapq.heappush(self.min_heap, val)

        # If the heap exceeded size k, pop the smallest of the top (k + 1) items
        if len(self.min_heap) > self.count:
            heapq.heappop(self.min_heap)

        # Root of the Min-Heap is the smallest of the k largest items = the Kth largest overall
        return self.min_heap[0]