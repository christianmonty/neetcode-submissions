class Solution:
    def closedIsland(self, grid: List[List[int]]) -> int:
        # this is like count islands, but if any land cell (0) touches out of bounds, must return false or otherwise negate the island (return 0)
        # two ways to count islands, dfs (easier) and bfs
        # need some sort of visited set for each index, or fill in island when done? But may screw up other calculations

        # bfs we use a queue
        q = deque()
        # we can iterate over every 0, add to queue. Then if neighbors not out of bounds and are also island, we add them to queue as well and change value to 1
        # if any of cells in island is on boundary, we break and return 0

        count = 0
        neighbors = [[0, 1], [1, 0], [0, -1], [-1, 0]]

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0:
                    q.append([i, j])
                    grid[i][j] = 1
                else:
                    continue
                closed = True
                while q:
                    ni, nj = q.popleft()
                    for o, p in neighbors:
                        newi = ni + o
                        newj = nj + p

                        # we don't break since we want to check all neighbors
                        # if neighbor is out of bounds, we must not be closed island
                        if newi < 0 or newi > len(grid) - 1 or newj < 0 or newj > len(grid[0]) - 1:
                            closed = False
                        elif newi == 0 or newi == len(grid) - 1 or newj == 0 or newj == len(grid[0]) - 1:
                            if grid[newi][newj] == 0:
                                grid[newi][newj] = 1
                                closed = False
                                q.append([newi, newj])
                        else:
                            if grid[newi][newj] == 0:
                                grid[newi][newj] = 1
                                q.append([newi, newj])
                if closed:
                    count += 1
        return count
                

