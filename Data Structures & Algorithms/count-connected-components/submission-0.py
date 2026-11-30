class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = {i:[] for i in range(n)}
        for a,b in edges:
            graph[a].append(b)
            graph[b].append(a)
        
        visited = [False]*n

        def dfs(node):
            if visited[node]:
                return
            visited[node] = True
            for ngbr in graph[node]:
                dfs(ngbr)
                
        components = 0
        for i in range(n):
            if not visited[i]:
                dfs(i)
                components += 1
        return components

        

        