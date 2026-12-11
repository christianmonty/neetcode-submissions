class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:

        # kind of like djkstra's but instead of shortest path on pq, we want HIGHEST probability
        # keep trying highest probability path, try next edge invariant is will be highest prob path to that edge
        # if we finish all the edges and there's no path, return 0
        # build adjacency list so that we can add all 
        adj = defaultdict(list)
        for index, (i, j) in enumerate(edges):
            adj[i].append([succProb[index], j]) 
            adj[j].append([succProb[index], i])
        # for each edge1 we should store: 1. (edge2, prob) it can reach
        # start by putting - * 1, startNode to the pq so sorted on max
        # then while pq, we pop node from q, add to visited (processed) then we add its neighbors as:
        # - (ourcost * neighboredge cost from adj) and nextnode
        # when we're popping, if our node is end_node then we're done, return prob
        # else if we finish pq and don't find end node, return 0

        pq = []
        heapq.heappush(pq, (-1, start_node))
        visited = set()

        while pq:
            negval, node = heapq.heappop(pq)
            prob = -negval

            if node == end_node:
                return prob

            visited.add(node)

            for neighborprob, neighbor in adj[node]:
                if neighbor not in visited:
                    heapq.heappush(pq, (-prob * neighborprob, neighbor))

        return 0 # no path found