class Solution:
    def validateBinaryTreeNodes(self, n: int, leftChild: List[int], rightChild: List[int]) -> bool:
        # one root, no parent. Top order w/one node indegree 0
        # every node has exactly one parent -> check via hash parent(x)
        # no cycle, reach every node -> hash for every node, check cycle via top sort?
        # perhaps first we find root (linear scan) for n that's missing, only 1

        roots = []
        parent = defaultdict(int)
        
        # parent is node x -> parent hm
        # every node should have a parent, except single root

        # then once have root, can traverse each node in queue check cycle for duplicate visited
        for index, value in enumerate(leftChild):
            if value != -1:
                if value in parent:
                    return False
                parent[value] = index
        
        for index, value in enumerate(rightChild):
            if value != -1:
                if value in parent:
                    return False
                parent[value] = index

        for num in range(n):
            if num not in parent:
                roots.append(num)
        if len(roots) != 1: # check if == 0 could be valid
            return False

        root = roots[0]
        q = deque()
        q.append(root)

        visited = set()

        while q:
            node = q.popleft()
            if node in visited:
                return False
            visited.add(node)
            if leftChild[node] != -1:
                q.append(leftChild[node])
            if rightChild[node] != -1:
                q.append(rightChild[node])
        
        if len(visited) != n:
            return False # must visit every node
        return True
        
