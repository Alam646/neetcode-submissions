class Solution:
    # Time: O(n log n) | Space: O(n) for the negated list
    def lastStoneWeight(self, stones: List[int]) -> int:
        # Negate all weights to simulate a Max-Heap using Python's Min-Heap heapq
        stones = [-x for x in stones]

        # Rearrange the negated weights in-place into a valid heap in O(n) time
        heapq.heapify(stones)

        # Keep smashing the two heaviest stones while at least two remain
        while len(stones) > 1:
            # Pop the two most negative values and flip back to positive weights
            first = -heapq.heappop(stones)
            second = -heapq.heappop(stones)

            # If they aren't equal, push the negated leftover weight back into the heap
            if first > second:
                val = first - second
                heapq.heappush(stones, -val)

        # Handle the case where the last two stones had equal weight and destroyed each other
        if len(stones) == 0:
            return 0

        # Flip the single remaining stone back to positive
        return -stones[0]