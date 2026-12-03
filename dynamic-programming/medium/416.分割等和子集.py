#
# @lc app=leetcode.cn id=416 lang=python3
#
# [416] 分割等和子集
#

# @lc code=start
class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        if sum(nums) % 2:
            return False

        target = sum(nums) // 2
        # dp = [
        #     [False] * (target + 1) for _ in range(len(nums) + 1)
        # ]  # 前i个数，和为rest_target
        # for i in range(len(nums) + 1):
        #     dp[i][0] = True
        # for i in range(1, len(nums) + 1):
        #     for rest_target in range(1, target + 1):
        #         if rest_target - nums[i - 1] >= 0:
        #             dp[i][rest_target] = (
        #                 dp[i - 1][rest_target] or dp[i - 1][rest_target - nums[i - 1]]
        #             )
        #         else:
        #             dp[i][rest_target] = dp[i - 1][rest_target]

        # return dp[-1][-1]

        dp = [False] * (target + 1)  # 前i个数，和为rest_target
        dp[0] = True
        for i in range(1, len(nums) + 1):
            for rest_target in range(target, 0, -1):
                if rest_target - nums[i - 1] >= 0:
                    dp[rest_target] = dp[rest_target] or dp[rest_target - nums[i - 1]]
        return dp[-1]


# @lc code=end
