class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        # first we could make array size of words where val at each index is 1 if start and end or 0 if not
        # then we can do prefix and suffix sums to calculate # between them
        # wait don't need suffix sum can just do it with prefix sum. But since inclusive must include left

        count = [0] * len(words)
        vset = {"a", "e", "i", "o", "u"}
        for index, w in enumerate(words):
            if w[0] in vset and w[-1] in vset:
                count[index] = 1
        
        prefixS = [0] * len(words)
        for index, c in enumerate(count):
            if index > 0:
                prefixS[index] = prefixS[index-1]
            prefixS[index] += c

        outlist = []
        for l, r in queries:
            beg = 0
            if l > 0:
                beg = prefixS[l - 1]
            end = prefixS[r]
            outlist.append(end - beg)
        return outlist

        