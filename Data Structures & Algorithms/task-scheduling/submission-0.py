class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        hash = {}

        for x in tasks:
            if x in hash:
                hash[x] += 1
            else:
                hash[x] = 1
        
        maxheap = []

        for x in hash:
            heapq.heappush(maxheap, -(hash[x]))

        timer = 0
        q = collections.deque()

        while maxheap or q:
            timer += 1
            if maxheap:
                count = heapq.heappop(maxheap)
                count += 1
                if count != 0:
                    q.append((count, timer + n))
            if q and q[0][1] == timer:
                val, timer = q.popleft()
                heapq.heappush(maxheap, val)
        
        return timer