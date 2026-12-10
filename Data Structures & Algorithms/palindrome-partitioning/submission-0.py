class Solution:
    def partition(self, s: str) -> List[List[str]]:
        subsets = []
        res = []

        def dfs(i):
            if i == len(s):
                res.append(subsets.copy())
                return

            for j in range(i, len(s)):
                slice_sub = s[i: j+1]

                left = i
                right = j
                is_pal = True
                while left < right:
                    if s[left] != s[right]:
                        is_pal = False
                    left += 1
                    right -= 1
                if is_pal == True:
                    subsets.append(slice_sub)
                    dfs(j+1)
                    subsets.pop()
        
        dfs(0)
        return res

                    
