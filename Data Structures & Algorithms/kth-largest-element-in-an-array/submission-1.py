class Solution:
    """
    Problem:
        Given an unsorted integer array `nums` and an integer `k`, return the
        kth largest element in sorted order without fully sorting the array.

    Pattern:
        Fixed-Size Min-Heap ("Top-K Champions" / VIP Room of size `k`).

    Intuition:
        - Min-Heap (`min_heap`): Maintains only the `k` largest elements seen
          so far. Instead of sorting all `n` numbers, we let the heap track
          just the top `k` contenders.
        - Eviction (`len(min_heap) > k`): Whenever a new push grows the heap to
          `k + 1` elements, the smallest candidate is pinned at `min_heap[0]`
          and gets evicted via `heappop`.
        - Answer (`min_heap[0]`): After scanning `nums`, the `k` largest values
          remain in the heap, and the smallest of those `k` champions—which is
          by definition the kth largest overall—sits at index `0`.

    Complexity:
        - Time Complexity: O(n log k) — we process `n` elements, and every
          `heappush` and `heappop` operates on a heap of size at most `k + 1`.
        - Space Complexity: O(k) — the heap never holds more than `k + 1`
          elements in memory at any point.
    """
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # Min-Heap storing at most the k largest numbers seen so far
        min_heap = []

        for x in nums:
            # Push current number and bubble it into heap position in O(log k)
            heapq.heappush(min_heap, x)

            # Evict the smallest candidate whenever the heap exceeds size k
            if len(min_heap) > k:
                heapq.heappop(min_heap)

        # Root of the Min-Heap is the smallest of the top k elements = kth largest
        return min_heap[0]