class Solution:
    def minCost(self, costs: List[List[int]]) -> int:
        
        for index, colors in enumerate(costs):
            if index > 0:
                colors[0] += min(costs[index-1][1], costs[index-1][2])
                colors[1] += min(costs[index-1][0], costs[index-1][2])
                colors[2] += min(costs[index-1][0], costs[index-1][1])
        
        return min(costs[len(costs)-1])