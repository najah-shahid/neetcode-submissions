class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegrees = [0] * numCourses
        graph = {i:[] for i in range(numCourses)}
        for course, prereq in prerequisites:
            indegrees[prereq] += 1
            graph[course].append(prereq)

        q = deque()
        for i in range(numCourses):
            if indegrees[i] == 0:
                q.append(i)
        res = [] 
        while q:
            course = q.popleft()
            res.append(course)
            for prereq in graph[course]:
                indegrees[prereq] -= 1
                if indegrees[prereq] == 0:
                    q.append(prereq)
        if len(res) == numCourses:
            return res[::-1]
        else:
            return []



        