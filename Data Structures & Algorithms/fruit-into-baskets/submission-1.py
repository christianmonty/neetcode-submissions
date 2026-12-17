from collections import defaultdict

class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        
        # we want the longest consecutive chain (sliding window) of 2 types of fruit, and return that length
        # maybe we have hashset or something or something even easier like 2 variables
        # when we want to move forward we drop the fruit on the left
        # we could also have size and counts of a hashmap

        # start at begining, add first fruit. Move pointer forward, if there's space add that fruit
        # if the new fruit on right is one of two types we have (already in hash) OR len(hash) < 2, can add
        # otherwise we mark type of first, and keep moving left forward until get rid of all from first

        hm = defaultdict(int)

        l = 0
        r = 1
        total = 1
        hm[fruits[0]] = 1

        while r < len(fruits):    
            if fruits[r] not in hm and len(hm.keys()) >= 2:
                # must pop whatever from left
                while len(hm.keys()) > 1:
                    hm[fruits[l]] -= 1
                    if hm[fruits[l]] <= 0:
                        del hm[fruits[l]]
                    l += 1
            hm[fruits[r]] += 1
            total = max(total, r - l + 1) # move
            
            r += 1

        return total
