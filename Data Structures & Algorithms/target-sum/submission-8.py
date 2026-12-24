class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        if len(nums) == 0: return 0
        dp = {}
        dp[0] = 1
        for i in range(len(nums)):
            next = {}
            n = nums[i]
            # dont use array, or u dont know which was reachable.
            for total, cnt in dp.items():
                next[total+n] = next.get(total+n,0) + cnt
                next[total-n] = next.get(total-n,0) + cnt
            dp = next
        #maybe target not reachable
        return dp.get(target,0)


