class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        cache = {}
        def dfs(i, total):
            if i == len(nums) and total == target: 
                cache[(i,total)] = 1
                return 1
            if i == len(nums) and total != target: 
                cache[(i,total)] = 0
                return 0
            if (i,total) in cache: return cache[(i,total)]

            res= dfs(i+1,total - nums[i]) + dfs(i+1, total + nums[i])
            cache[(i,total)] = res
            return cache[(i,total)]
        return dfs(0, 0)