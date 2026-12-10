class Solution:
    def findChampion(self, n: int, edges: List[List[int]]) -> int:

        # this is top sort, there must be only one node w/indegree zero, or else return -1
        # do we know if all nodes are connected?
        indeg = [0] * n

        for strong, weak in edges:
            indeg[weak] += 1
        
        countzero = 0
        zeroindex = -1
        for index, val in enumerate(indeg):
            if val == 0:
                countzero += 1
                zeroindex = index
        
        return zeroindex if countzero < 2 else -1
        