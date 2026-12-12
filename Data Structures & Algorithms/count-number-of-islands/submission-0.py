class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROW, COL = len(grid), len(grid[0])
        DIR = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        ##change every island to a "0"
        def dfs(row, col):
            if row < 0 or row >= ROW or col < 0 or col >= COL:
                return 
            if grid[row][col] == "0":
                return
            else:
                grid[row][col] = "0"
                for dr, dc in DIR:
                    dfs(row + dr, col + dc)
                return

        count = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1":
                    count += 1
                    dfs(i, j)
        return count
        