class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = {i: [] for i in range(n)}

        for n1, n2 in edges:
            adj[n1].append(n2)
            adj[n2].append(n1)

        visited = []

        def dfs(curr, prev):
            if curr in visited:
                return False

            visited.append(curr)

            for x in adj[curr]:
                if x == prev:
                    continue
                if dfs(x, curr) == False:
                    return False
            
            return True
        
        if dfs(0,-1) == True and len(visited) == n:
            return True
        else:
            return False