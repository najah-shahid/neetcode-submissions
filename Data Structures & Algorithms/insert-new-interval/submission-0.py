class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        new_s = newInterval[0]
        new_e = newInterval[1]
        n = len(intervals)
        res = []
        i = 0
        while i < n and intervals[i][1] < new_s:
            res.append(intervals[i])
            i+=1
        
        while i < n and new_e >= intervals[i][0]:
            new_s = min(new_s, intervals[i][0])
            new_e = max(new_e, intervals[i][1])
            i+=1
        res.append([new_s, new_e])

        while i < n and intervals[i][0] > new_e:
            res.append(intervals[i])
            i+=1
        
        return res
            
            
            
            

        