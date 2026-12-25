class Solution:
    def countElements(self, arr: List[int]) -> int:

        hm = defaultdict(int)

        for e in arr:
            hm[e] += 1
        
        count = 0
        for i in hm.keys():
            if i + 1 in hm:
                count += hm[i]
        return count
        