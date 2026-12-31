class Solution:
    def getMaximumGold(self, grid: List[List[int]]) -> int:    
        seen = set()

        def dfs(i, j):
            if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[i]) or (i, j) in seen or grid[i][j] == 0:
                return 0
            seen.add((i, j))
            m = grid[i][j] + max(dfs(i + 1, j), dfs(i - 1, j), dfs(i, j - 1), dfs(i, j + 1))
            seen.remove((i,j))
            return m

        res = 0
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                res = max(res, dfs(i, j))
        return res
            

