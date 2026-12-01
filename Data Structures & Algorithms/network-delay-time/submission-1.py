from collections import defaultdict
import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        for u,v,t in times:
            graph[u].append((v,t))
        
        minHeap = [(0,k)]
        visited = set()
        res = 0
        while minHeap:
            dist, node = heapq.heappop(minHeap)
            if node in visited:
                continue
            visited.add(node)
            res = dist
            for ngbr,t in graph[node]:
                if ngbr not in visited:
                    heapq.heappush(minHeap,(dist+t, ngbr))
        if len(visited) == n:
            return res
        else:
            return -1

            
        