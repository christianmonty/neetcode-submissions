class Solution:
    def removeOnes(self, grid: List[List[int]]) -> int:
        # one idea is we iterate over every cell in the grid to start
        # then we find 1, change it and its row/col and call recursive
        # then after we get min returned we put the 1 back and keep going

        # ok so we can pick a 1, change it, copy array and recursive call returns # moves from there
        # OR we put 1's back and keep going to the next 1
        # we only return 0 when all the rows and cols are 0 (which should be if equal 0)
        

        def recurse(newgrid: List[List[int]]) -> int:
            if sum([sum(row) for row in newgrid]) == 0:
                return 0

            minseen = 250
            # else find the 1, and try from there
            for i in range(len(newgrid)):
                for j in range(len(newgrid[0])):

                    if newgrid[i][j] == 1:
                        # found one
                        copygrid = [row[:] for row in newgrid]
                        for k in range(len(newgrid)):
                            copygrid[k][j] = 0
                        for k in range(len(newgrid[0])):
                            copygrid[i][k] = 0

                        checksum = 1 + recurse(copygrid)
                        minseen = min(minseen, checksum)
            
            return minseen

        return recurse(grid)
