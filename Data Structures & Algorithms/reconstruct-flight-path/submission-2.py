from collections import defaultdict
class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        graph = defaultdict(list)
        tickets.sort()
        for fr,to in tickets[::-1]:
            graph[fr].append(to)

        res = []
        def dfs(node):
            while graph[node]:
                ngbr = graph[node].pop()
                dfs(ngbr)
            res.append(node)
        
        dfs('JFK')
        return res[::-1]

            
