#
# @lc app=leetcode.cn id=53 lang=python3
#
# [53] 最大子数组和
#

# @lc code=start
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        # dp = [0] * len(nums)  # dp[i], [0~i] 区间 *以i结尾的区间*的最大和
        # dp[0] = nums[0]
        # for i in range(1, len(dp)):
        #     dp[i] = nums[i] if dp[i - 1] < 0 else dp[i - 1] + nums[i]

        # return max(dp)
        a, m = nums[0], nums[0]
        for i in range(1, len(nums)):
            a = max(nums[i], a + nums[i])
            m = max(m, a)

        return m


# @lc code=end
