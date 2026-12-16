class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rotten = collections.deque()
        fresh = 0

        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if grid[row][col] == 2:
                    rotten.append((row, col))
                if grid[row][col] == 1:
                    fresh += 1

        if fresh == 0:
            return 0
        
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        minutes = 0

        while rotten and fresh > 0:
            rotten_amt = len(rotten)

            for x in range(rotten_amt):
                row, col = rotten.popleft()

                for dr, dc in directions:
                    new_row, new_col = row + dr, col + dc

                    if (
                        0 <= new_row < len(grid)
                        and 0 <= new_col < len(grid[0])
                        and grid[new_row][new_col] == 1
                    ):
                        grid[new_row][new_col] = 2
                        fresh -= 1 
                        rotten.append((new_row, new_col))
            minutes += 1
        if fresh > 0:
            return -1
        return minutes
            
            
