class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        res = []
        pac = set()
        atl = set()

        def dfs(row, col, visit, prev_h):
            if ((row, col) in visit or row < 0 or col < 0 or row == len(heights) or col == len(heights[0]) or heights[row][col] < prev_h):
                return
            visit.add((row,col))

            dfs(row - 1, col, visit, heights[row][col])
            dfs(row + 1, col, visit, heights[row][col])
            dfs(row, col + 1, visit, heights[row][col])
            dfs(row, col - 1, visit, heights[row][col])




        for row_item in range(len(heights[0])):
            dfs(0, row_item, pac, heights[0][row_item])
            dfs(len(heights) - 1, row_item, atl, heights[len(heights) - 1][row_item])
        
        for col_item in range(len(heights)):
            dfs(col_item, 0, pac, heights[col_item][0])
            dfs(col_item, len(heights[0]) - 1, atl, heights[col_item][len(heights[0]) - 1])

        for row in range(len(heights)):
            for col in range(len(heights[0])):
                if (row,col) in pac and (row,col) in atl:
                    res.append([row,col])
        return res
        
            