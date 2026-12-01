class Solution:
    # Time: O(n log k) | Space: O(k) for the heap (excluding the output list)
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # Max-Heap storing (-squared_distance, x, y) tuples to keep the k closest points
        max_heap = []

        for x, y in points:
            # Omit the square root since x^2 + y^2 preserves the exact distance ranking
            dist = x**2 + y**2

            # Negate distance so the farthest point sits at max_heap[0]
            heapq.heappush(max_heap, (-dist, x, y))

            # Evict the farthest point whenever the heap exceeds size k
            if len(max_heap) > k:
                heapq.heappop(max_heap)

        # Unpack the remaining k winning tuples and collect just their [x, y] coordinates
        res = []
        for dist, x, y in max_heap:
            res.append([x, y])

        return res