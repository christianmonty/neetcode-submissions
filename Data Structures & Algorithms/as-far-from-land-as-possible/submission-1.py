class Solution:
    def maxDistance(self, grid: List[List[int]]) -> int:

        # attempt at DP solution
        # TRICKY THING HERE IS NEED TWO PASSES, from top left down and bottom right up
        INF = 10**6

        # here's I'm just implemented DP by rewriting values in specific grid


        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    continue
                grid[i][j] = INF
                if i > 0:
                    grid[i][j] = min(grid[i][j], grid[i-1][j] + 1)
                if j > 0:
                    grid[i][j] = min(grid[i][j], grid[i][j-1] + 1)

        res = 0 # for final result of distance, could be all 1's
        for i in range(len(grid)-1, -1, -1):
            for j in range(len(grid[0]) -1, -1, -1):
                if grid[i][j] == 1:
                    continue
                if i < len(grid) - 1:
                    grid[i][j] = min(grid[i][j], grid[i+1][j] + 1)
                if j < len(grid[0]) - 1:
                    grid[i][j] = min(grid[i][j], grid[i][j+1] + 1)
                res = max(res, grid[i][j]) # since done updating grid[i][j]
        return res - 1 if res < INF else -1 # return res-1 since land values start with 1

        '''
        # WAIT DON"T NEED TO ITERATE DIAGONALLY
        # 2nd attempt here...

        # start at top left, if there's above or left, add 1 to that distance
        # if cell is 1 itself, it's distance is 0
        # so it's 1 + min(above and to left) if cell is 0
        # then we do another pass and it's min of prior, and 1 + min of below and to right
        # now tricky thing is how to iterate diagonally!
        # what do 1, 0 and 0, 1 have in common? Or 2, 0, and 1, 1, and 0, 2?
        # for diagonal in range(0, len(grid)):
        # from i in range(diagonal. -1, -1) -> rows
        # from j in range(0, i)
        # wait then that gets us to middle but how about rest??


        # is this O(n^3) or O(n^2)?

        dp = [[float("inf") for _ in range(len(grid[0]))] for _ in range(len(grid))]

        for diagonal in range(0, len(grid)):
            for i in range(diagonal, -1, -1):
                for j in range(0, i):
                    if grid[i][j] == 1:
                        dp[i][j] = 0
                    else:
                        up = left = float("inf")
                        if i > 0:
                            up = dp[i-1][j]
                        if j > 0:
                            left = dp[i][j-1]
                        dp[i][j] = min(up, left) + 1
        '''




        '''
        # initially tried DFS here but this DOESN'T WORK...bounces back and forth. Need DP!
        # ok for every cell, we can recurse and if land return index of row/col
        # if water, we check each direction for nearest land cell. Then we return the min not -1 of each direction
        # so if out of bounds return -1, -1? Or max...
        # then we return max over entire grid
        # so if water, we check four directions. 
        # if sum of everything is 0 or n, return -1

        def recurse(i: int, j: int) -> (int, int):
            if i < 0 or i > len(grid) - 1 or j < 0 or j > len(grid[0]) - 1:
                return float("inf"), float("inf")
            if grid[i][j] == 1:
                return i, j
            up = recurse(i - 1, j)
            down = recurse(i + 1, j)
            left = recurse(i, j - 1)
            right = recurse(i, j + 1)
            return min(up, down, left, right)
        
        total = sum([sum(grid[j]) for j in range(len(grid))])
        # total = sum(sum(grid[j]) for j in range(len(grid)))
        # total = sum(sum(row) for row in grid)
        n = len(grid) * len(grid[0])
        if total == 0 or total == n:
            return -1
        maxnearest = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                neari, nearj = recurse(i, j)
                dist = abs(i - neari) + abs(j - nearj)
                maxnearest = max(maxnearest, dist)
        return maxnearest
        '''
