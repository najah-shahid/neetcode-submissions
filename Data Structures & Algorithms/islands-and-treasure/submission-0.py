class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows = len(grid)
        cols = len(grid[0])
        q = deque()
        visited = set()
        
        def addCell(i,j):
            if i<0 or i>=rows or j<0 or j>=cols or grid[i][j] == -1 or (i,j) in visited:
                return
            visited.add((i,j))
            q.append((i,j))

        # Add all treasure cells to queue and mark visited
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0:
                    visited.add((i,j))
                    q.append((i,j))
        dist = 0
        while q:
            qLen = len(q)
            for i in range(qLen):
                i, j = q.popleft()
                grid[i][j] = dist
                addCell(i+1, j)
                addCell(i-1, j)
                addCell(i, j+1)
                addCell(i, j-1)
            dist += 1
        