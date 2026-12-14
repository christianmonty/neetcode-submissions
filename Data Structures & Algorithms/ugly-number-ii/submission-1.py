class Solution:
    def nthUglyNumber(self, n: int) -> int:
        # ok so we need to figure out nth value in list
        # we know that only prime factors can be 2, 3 and 5.
        # so we can times last by 2, then by 3, then by 5
        # brute force way is go from 1 -> we've found nth, increment 1 each time and check if divisible by 2, 3 or 5. If not, continue. Stop when get to nth
        # say we try 9, obv divisble by 3 if we check. But what we want is 9 // 3 == 3 is in our dp
        # otherwise 14 divisble by 2 is 7, but we don't want to keep recursive checking we just ask is 7 in set

        # another way of doing this is say we use a heapq for the actual values, and a set for what exists
        # then we need to pop n times
        # so we pop (min so far) then add *2, *3 and *5 if not already in set
        # keep popping until count == n

        pq = []
        hs = set()
        count = 0

        heapq.heappush(pq, 1)
        # hs.add(1)

        while pq and count < n:
            nextsum = heapq.heappop(pq)
            if nextsum in hs:
                continue
            hs.add(nextsum)
            count += 1

            if count == n:
                return nextsum
            
            heapq.heappush(pq, nextsum * 2)
            heapq.heappush(pq, nextsum * 3)
            heapq.heappush(pq, nextsum * 5)


        return 1

        '''
        # this attempt didn't work for highest numbers. Maybe we need a heapq or something to create new # ourselves
        hs = set()

        k = 1
        count = 1
        hs.add(1)

        while count <= n:
            if (k % 2 == 0 and k // 2 in hs) or (k % 3 == 0 and k // 3 in hs) or (k % 5 == 0 and k // 5 in hs):
                hs.add(k)
                count += 1
                if count == n:
                    return k
            k += 1

        return 1
        '''
