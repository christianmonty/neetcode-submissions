class Solution:
    def maximumSwap(self, num: int) -> int:
        # while left is less than right, right want max left want min and swap

        # how to start? get leftmost min. if left < right, keep left
        # how to get right? start at end, if right > left, keep right
        # then swap those

        # rebuild this to find max that's not already in descending sort from front...

        temp = list(str(num))        
        l = 0
        while l < len(temp) - 1 and int(temp[l]) >= int(temp[l+1]):
            l += 1

        r = l + 1
        maxn = 0
        maxi = -1
        while r < len(temp):
            if int(temp[r]) >= maxn:
                maxi = r
                maxn = int(temp[r])
            r += 1

        # scan left from 0...l and swap with first digit smaller than max
        for k in range(0, l+1):
            if int(temp[k]) < maxn:
                extra = temp[k]
                temp[k] = temp[maxi]
                temp[maxi] = extra
                break

        # then we swap, if equal that's fine
        # if maxi >= 0:
            

        resstring = "".join(temp)
        return int(resstring)
