from collections import defaultdict

class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        
        hm = defaultdict(list)

        for index, c in enumerate(t):
            hm[c].append(index)
        
        first = -1
        for c in s:
            slist = hm[c]
            found = False
            for index in slist:
                if index > first:
                    first = index
                    found = True
                    break
            if not found:
                return False

        return True
