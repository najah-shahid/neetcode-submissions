from collections import defaultdict
class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        graph = {c: set() for w in words for c in w}
        n = len(words)
        for i in range(1,n):
            prev = words[i-1]
            cur = words[i]
            for j in range(len(prev)):
                if j >= len(cur): # for "abc","ab" case
                    return ""
                if prev[j] == cur[j]:
                    continue
                graph[prev[j]].add(cur[j])
                break
        
        visited = {}
        res = []
        def dfs(node):
            if node in visited:
                return not visited[node]

            visited[node] = True
            for ngbr in graph[node]:
                if not dfs(ngbr):
                    return False
            visited[node] = False
            res.append(node)
            return True
        
        for node in list(graph):
            if node not in visited:
                if not dfs(node):
                    return ""
        return "".join(res[::-1])

            
                

        