class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:

        # 2nd attempt: sliding window over largest grumpy sum (since rest included either way), it's marginal up

        l = r = 0
        temp = 0

        while r <= minutes - 1:
            temp += customers[r] * grumpy[r]
            r += 1

        maxw = temp
        maxl = l
        maxr = r - 1
        temp -= customers[l] * grumpy[l]
        l += 1

        while r < len(customers):
            temp += customers[r] * grumpy[r]
            if temp > maxw:
                maxw = temp
                maxl = l
                maxr = r

            temp -= customers[l] * grumpy[l]
            l += 1
            r += 1

        othersum = 0
        for i, (val, grump) in enumerate(zip(customers, grumpy)):
            othersum += val * (1-grump)
        return maxw + othersum
        

        '''
        # issue: original attempt was TOO greedy
        # my thinking is if take sliding window as the max possible, everything else is the same value

        l = r = 0
        temp = 0

        while r <= minutes - 1:
            temp += customers[r]
            r += 1

        maxw = temp
        maxl = l
        maxr = r - 1
        temp -= customers[l]
        l += 1

        while r < len(customers):
            temp += customers[r]
            if temp > maxw:
                maxw = temp
                maxl = l
                maxr = r

            temp -= customers[l]
            l += 1
            r += 1

        othersum = 0
        for i, (val, grump) in enumerate(zip(customers, grumpy)):
            if i < maxl or i > maxr:
                othersum += val * (1-grump)
        return maxw + othersum

        '''

        