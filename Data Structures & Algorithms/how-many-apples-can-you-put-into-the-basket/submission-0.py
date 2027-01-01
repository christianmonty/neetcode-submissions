class Solution:
    def maxNumberOfApples(self, weight: List[int]) -> int:
        
        # is this as simple as sort, and then start taking from smallest, until exceed 5,000

        weight.sort()
        count = 0
        subtotal = 0

        for w in weight:
            subtotal += w
            if subtotal <= 5000:
                count += 1
            else:
                break
        return count