class Solution:
    def cherryPickup(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        one = (0,0) #up left
        two = (0, n - 1) #up right

        memo = {}
        def dfs(one, two):
            if one[0] < 0 or one[0] >= m or one[1] < 0 or one[1] >= n:
                return 0
            if two[0] < 0 or two[0] >= m or two[1] < 0 or two[1] >= n:
                return 0
            if (one, two) in memo:
                return memo[(one, two)]
            toadd = 0
            if one == two:
                toadd = grid[one[0]][one[1]]
            else:
                toadd = grid[one[0]][one[1]] + grid[two[0]][two[1]]
            
            ma = max(
                #dfs( (one[0] + 1, one[1] +- 1)  (two[0] + 1, two[1] +- 1) )
                dfs( (one[0] + 1, one[1] + 1),  (two[0] + 1, two[1] + 1) ),
                dfs( (one[0] + 1, one[1] - 1),  (two[0] + 1, two[1] - 1) ),
                dfs( (one[0] + 1, one[1] + 1),  (two[0] + 1, two[1] - 1) ),
                dfs( (one[0] + 1, one[1] - 1),  (two[0] + 1, two[1] + 1) ),
                dfs( (one[0] + 1, one[1]),  (two[0] + 1, two[1]) ),
                dfs( (one[0] + 1, one[1]),  (two[0] + 1, two[1] + 1) ),
                dfs( (one[0] + 1, one[1]),  (two[0] + 1, two[1] - 1) ),
                dfs( (one[0] + 1, one[1] + 1),  (two[0] + 1, two[1]) ),
                dfs( (one[0] + 1, one[1] - 1),  (two[0] + 1, two[1]) )
            )

            memo[(one,two)] = toadd + ma
            return memo[(one,two)]
    
        return dfs(one,two)



