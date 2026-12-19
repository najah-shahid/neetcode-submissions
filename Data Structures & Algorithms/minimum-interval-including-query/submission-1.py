import heapq
class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        res = [-1] * len(queries)
        intervals.sort()
        sorted_queries = []
        for i in range(len(queries)):
            sorted_queries.append((queries[i], i))
        sorted_queries.sort()

        i = 0
        minHeap = []
        for q, q_i in sorted_queries:
            
            while i < len(intervals):
                if intervals[i][0] > q:
                    break
                dur = intervals[i][1] - intervals[i][0] + 1
                heapq.heappush(minHeap, (dur, intervals[i][1]))
                i+=1
            while minHeap and minHeap[0][1] < q:
                heapq.heappop(minHeap)
            if minHeap:
                res[q_i] = minHeap[0][0]
        
        return res
