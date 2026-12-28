class Solution:
    def minimumCost(self, n: int, highways: List[List[int]], discounts: int) -> int:
        
        # general structure: Djkstra's priority queue and visited set for general path (visited set will be the index in highways)
        # adj list so we hash highway a and get all the highway b's with cost (direct) and index in highways
        # then we also add to pq the # of discounts left
        # so guess we add both next hgihway with discount to pq (if any left), and also without
        # which looks like max(0, lastdiscount - 1)
        # so pq holds (accum cost, nextnode, index, discountsleft)
        # wait it's the node # we want to put in visited, not the edge which we shouldn't care about since no negative cycles...

        # ok invariant is will take each edge twice - max(once for discont), once without
        # so we do need to add edge to visited, my instinct was correct
        # wait maybe we need a visited for each potentila path?

        pq = [] # for (accumcost, nextnode, discountsleft)
        visited = set() # for edge # -> TRICK IS MUST BE (node, discountsleft)....
        # since otherwise could add path.copy() but run into exponetial time
        # fundamental misunderstanding was sets passed in by reference, not by value
        adj = defaultdict(list) # for node a -> [nodeb, cost]

        for index, (a, b, cost) in enumerate(highways):
            # do both since can go backwards
            adj[a].append([b, cost])
            adj[b].append([a, cost])

        heapq.heappush(pq, [0, 0, discounts])

        mincost = float('inf')
        found = False

        while pq:
            accumcost, nextnode, discountsleft = heapq.heappop(pq)

            if (nextnode, discountsleft) in visited:
                continue
            visited.add((nextnode, discountsleft))

            if nextnode == n - 1:
                return accumcost

            for neighbor, cost in adj[nextnode]:
                if (neighbor, discountsleft) not in visited: # since we don't need a cycle
                    heapq.heappush(pq, [accumcost + cost, neighbor, discountsleft])
                if discountsleft > 0 and (neighbor, discountsleft - 1) not in visited:
                    heapq.heappush(pq, [accumcost + (cost // 2), neighbor, max(discountsleft - 1, 0)])
        
        return -1

                