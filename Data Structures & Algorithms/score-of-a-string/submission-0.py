class Solution:
    def scoreOfString(self, s: str) -> int:
        
        total = 0
        for index, c in enumerate(s):
            if index > 0:
                total += abs(ord(c) - ord(s[index-1]))

        return total