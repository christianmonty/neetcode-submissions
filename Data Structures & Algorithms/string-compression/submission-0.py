class Solution:
    def compress(self, chars: List[str]) -> int:

        # 2 pointers, we know left ptr places, right ptr collects
        # right pointer increment until new character. Store character, count
        # right ptr increment until done with chars OR at last letter
        # left pointer increment after have letter placed then if count > 1, count string placed

        l = 0
        r = 0
        count = 0
        let = ""
        while r < len(chars):
            if chars[r] == let:
                count += 1
            else:
                # bingo
                if let != "":
                    chars[l] = let
                    l += 1
                    
                    if count > 1:
                        digits = deque()
                        temp = count
                        while temp > 0:
                            digits.appendleft(temp % 10)
                            temp //= 10
                        countstring = 1 # num to str chars
                        for index, c in enumerate(digits):
                            chars[l] = c
                            l += 1

                let = chars[r]
                count = 1
            r += 1
        
        # now we're at end of the line
        chars[l] = let
        l += 1

        if count > 1:
            digits = deque()
            temp = count
            while temp > 0:
                digits.appendleft(temp % 10)
                temp //= 10
            countstring = 1 # num to str chars
            for index, c in enumerate(digits):
                chars[l] = c
                l += 1


        return l
        