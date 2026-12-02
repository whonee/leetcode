#
# @lc app=leetcode.cn id=1109 lang=python3
#
# [1109] 航班预订统计
#

# @lc code=start
class Solution:
    def preSum(self, nums: list[int]) -> list[int]:
        pre_sum = [0] * (len(nums) + 1)
        for i, x in enumerate(nums):
            pre_sum[i + 1] = pre_sum[i] + x
        return pre_sum

    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
        diff = [0] * (n + 1)
        for i, j, val in bookings:
            diff[i - 1] += val
            diff[j] -= val

        return self.preSum(diff[:-1])[1::]


# @lc code=end
