class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        subset = []

        candidates.sort()

        def mod_dfs(i, total):
            if total == target:
                res.append(subset.copy())
                return

            elif i == len(candidates) or total > target:
                return
            
            subset.append(candidates[i])
            mod_dfs(i+1, candidates[i] + total)


            while i+1 < len(candidates):
                if candidates[i] == candidates[i+1]:
                    i += 1 
                else:
                    break
            
            subset.pop()
            mod_dfs(i+1, total)
            
        mod_dfs(0,0)
        return res