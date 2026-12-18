class Solution:
    def maximumBeauty(self, items: List[List[int]], queries: List[int]) -> List[int]:


        # first find max budget and that bounds right
        # and then bin search among the beauty fields (greatest)
        # maybe sort first if not sorted to start

        # wait we need optimal beauty, not just greedy beauty
        # so should we binary search another one sorted by size of beauty?
        items.sort()
        outlist = []

        def query(q: int) -> int:
            l, r = 0, len(items) - 1
            if items[l][0] > q:
                outlist.append(0)
                return
            last = 0
            while l <= r:
                m = (l + r) // 2
                if items[m][0] <= q:
                    last = m
                    l = m + 1
                elif items[m][0] > q:
                    r = m - 1

            newitems = items[0:last + 1]
            srtscnd = sorted(newitems, key=lambda x : x[1])
            outlist.append(srtscnd[-1][1]) 

            
        for q in queries:
            query(q)
        return outlist
            

            # move left and right from m to get new range to search
            # or because sorted already just go to last valid one (end)
                



        
