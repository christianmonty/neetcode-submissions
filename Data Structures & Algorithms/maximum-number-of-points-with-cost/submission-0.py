class Solution:
    def maxPoints(self, points: List[List[int]]) -> int:

        # here's a brute force way O(n * (m*n)) for upward search for each best position
        m = len(points)
        n = len(points[0])

        dp = [[0 for _ in range(n)] for _ in range(m)]

        for i in range(m):
            for j in range(n):
                if i == 0:
                    dp[i][j] = points[i][j]
                else:
                    tempmax = 0
                    cur = points[i][j]
                    for k in range(n):
                        tempmax = max(tempmax, dp[i-1][k] - abs(k-j))
                    dp[i][j] = cur + tempmax
        
        res = 0
        for j in range(n):
            res = max(res, dp[m-1][j])
        return res