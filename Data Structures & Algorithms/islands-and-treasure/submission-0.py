class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        treasure = collections.deque()
        
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if grid[row][col] == 0:
                    treasure.append((row,col))
        
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        while treasure:
            row, col = treasure.popleft()
            
            for dr, dc in directions:
                new_row, new_col = row + dr, col + dc

                if 0 <= new_row < len(grid) and 0 <= new_col < len(grid[0]) and grid[new_row][new_col] == 2147483647:
                    grid[new_row][new_col] = grid[row][col] + 1
                    treasure.append((new_row,new_col))
        
        print(grid)


            
        