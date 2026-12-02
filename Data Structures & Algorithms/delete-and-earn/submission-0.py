from collections import defaultdict

class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        # first sort nums
        # put value -> sum of identical values in hm
        # then iterate over items in nums, either choose it or choose next one & block out earlier

        # pop out keys, sort those and choose which ones to take
        hm = defaultdict(int)

        for n in nums:
            hm[n] += n
        
        indices = []
        for key in hm.keys():
            indices.append(key)
        indices.sort()

        dp = [0] * len(indices)
        dp[0] = hm[indices[0]]

        for i in range(1, len(indices)):
            if i == 1:
                if indices[i-1] == indices[i] - 1:
                    dp[1] = max(dp[0], hm[indices[1]])
                else:
                    dp[1] = dp[0] + hm[indices[1]]
            else:
                if indices[i-1] == indices[i] - 1:
                    dp[i] = max(dp[i - 2] + hm[indices[i]], dp[i - 1])
                else:
                    dp[i] = dp[i-1] + hm[indices[i]]
        return dp[len(indices) - 1]

        # key modiciation is it's not just prior dp, it's if last index is 1 less than us, must skip, else include


        
