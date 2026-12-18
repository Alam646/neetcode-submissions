class Solution:
    def solve(self, board: List[List[str]]) -> None:
        
        def dfs(row, col):
            if (row < 0 or col < 0 or row == len(board) or col == len(board[0]) or board[row][col] != "O"):
                return
            
            board[row][col] = "T"

            dfs(row - 1, col)
            dfs(row + 1, col)
            dfs(row, col + 1)
            dfs(row, col - 1)


    
        for row_item in range(len(board[0])):
            dfs(0, row_item)
            dfs(len(board) - 1, row_item)

       
        for col_item in range(len(board)):
            dfs(col_item, 0)
            dfs(col_item, len(board[0]) - 1)
        
        for row in range(len(board)):
            for col in range(len(board[0])):
                if board[row][col] == "T":
                    board[row][col] = "O"
                elif board[row][col] == "O":
                    board[row][col] = "X"