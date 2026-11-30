class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:



        stones = [-x for x in stones]

        heapq.heapify(stones)

        while len(stones) > 1:
            first = -heapq.heappop(stones)
            second = -heapq.heappop(stones)    
            if first > second:
                val = first - second
                heapq.heappush(stones, -val)
        
        if len(stones) == 0:
            return 0
            
        return -stones[0]