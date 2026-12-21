class Solution:
    def getFinalState(self, nums: List[int], k: int, multiplier: int) -> List[int]:
        
        pq = []

        round = 0

        for index, val in enumerate(nums):
            heapq.heappush(pq, (val, index))

        while round < k:
            # pop priority queue. replace with value * multiplier
            val, index = heapq.heappop(pq)
            heapq.heappush(pq, (val * multiplier, index))
            round += 1

        # then replace values in array at index with popped values
        while pq:
            val, index = heapq.heappop(pq)
            nums[index] = val
        return nums