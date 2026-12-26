class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = {i: [] for i in range(n)}
        for x, y in edges:
            adj[x].append(y)
            adj[y].append(x)

        visited = set()
        count = 0
        
        def dfs(curr):
            if curr in visited:
                return

            visited.add(curr)

            for x in adj[curr]:
                dfs(x)
            
            return
        
        for x in range(n):
            if x not in visited:
                print(visited)
                dfs(x)
                count +=1


        return count