class Solution:
    def successfulPairs(self, spells: List[int], potions: List[int], success: int) -> List[int]:
        potions.sort() # if not already sorted

        # for each spells must be iterative...
        # then we binary search on potions (assumes sorted)
        # if mid > success, we must move right to mid - 1
        # if mid == success, we still may need to go right
        # if mid < success, we must move left to mid + 1
        # once left crosses over right, right is the final # count so we add to output list

        outlist = []

        for s in spells:
            l, r = 0, len(potions) - 1

            while l <= r:
                mid = (l + r) // 2
                if potions[mid] * s >= success:
                    r = mid - 1
                else:
                    l = mid + 1
            outlist.append(max(0, len(potions) - 1 - r))

        return outlist