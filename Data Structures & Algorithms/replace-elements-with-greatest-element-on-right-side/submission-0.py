class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:

        # ok what I'll do is create like a "suffix array" of greatest values to the right of index
        j = len(arr) - 1
        suffix = [-1] * len(arr)

        for i in range(j - 1, -1, -1):
            # walk backwards
            # first drag last to us
            suffix[i] = max(suffix[i+1], arr[i + 1])
        
        for i in range(len(arr)):
            arr[i] = suffix[i]
        return arr
        