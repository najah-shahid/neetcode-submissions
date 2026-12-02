import heapq
class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        visited = set()
        max_elevations = [[n*n for _ in range(n)] for _ in range(n)]
        max_elevations[0][0] = grid[0][0]
        minHeap = [(grid[0][0],0,0)] # (dist, i, j)
        while minHeap:
            dist, i, j = heapq.heappop(minHeap)
            e = max_elevations[i][j]
            visited.add(grid[i][j])
            if i+1 <= n - 1 and grid[i+1][j] not in visited:
                e1 = max(e,grid[i+1][j])
                max_elevations[i+1][j] = e1
                heapq.heappush(minHeap, (grid[i+1][j], i+1, j))
            if j+1 <= n - 1 and grid[i][j+1] not in visited:
                e2 = max(e,grid[i][j+1])
                max_elevations[i][j+1] = e2
                heapq.heappush(minHeap, (grid[i][j+1], i, j+1))
            if j-1 >= 0 and grid[i][j-1] not in visited:
                e3 = max(e,grid[i][j-1])
                max_elevations[i][j-1] = e3
                heapq.heappush(minHeap, (grid[i][j-1], i, j-1))

            if i-1 >= 0 and grid[i-1][j] not in visited:
                e4 = max(e,grid[i-1][j])
                max_elevations[i-1][j] = e4
                heapq.heappush(minHeap, (grid[i-1][j], i-1, j))
        return max_elevations[n-1][n-1]
        
        