class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        subset = []
        res = []

        def mod_dfs():
            if len(subset) == len(nums):
                res.append(subset.copy())
                return
            
            for x in nums:
                if x not in subset:
                    subset.append(x)
                    mod_dfs()
                    subset.pop()


        mod_dfs()
        return res
            


