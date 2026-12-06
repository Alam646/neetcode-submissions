class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        subset = []

        def mod_dfs(i,total):
            if total == target:
                res.append(subset.copy())
                return
            elif i == len(nums) or total > target:
                return
            
            subset.append(nums[i])
            mod_dfs(i, nums[i] + total)

            subset.pop()
            mod_dfs(i+1, total)
        
        mod_dfs(0,0)
        return res
            