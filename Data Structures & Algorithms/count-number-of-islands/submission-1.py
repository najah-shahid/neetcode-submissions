class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0
        rows = len(grid)
        cols = len(grid[0])

        def numIslandFinder(i,j):
            if i<0 or i>=rows or j<0 or j>=cols or grid[i][j] == "-1" or grid[i][j] == "0":
                return
            grid[i][j] = "-1"
            numIslandFinder(i+1,j)
            numIslandFinder(i-1,j)
            numIslandFinder(i,j+1)
            numIslandFinder(i,j-1)
            

        for i in range(0,rows):
            for j in range(0,cols):
                print(i,j, grid[i][j])
                if grid[i][j] == "1":
                    
                    numIslandFinder(i,j)
                    count += 1
        return count
            

        