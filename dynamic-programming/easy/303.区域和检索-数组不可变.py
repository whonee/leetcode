#
# @lc app=leetcode.cn id=303 lang=python3
#
# [303] 区域和检索 - 数组不可变
#


# @lc code=start


class NumArray:
    def __init__(self, nums: list[int]):
        self.nums = nums
        dp = [0] * (len(nums) + 1)
        for i, x in enumerate(nums):
            dp[i + 1] = dp[i] + x
        self.dp = dp

    def sumRange(self, left: int, right: int) -> int:
        return self.dp[right + 1] - self.dp[left]
        # ret = 0
        # for i in range(left, right + 1):
        #     ret += self.nums[i]
        # return ret


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)
# @lc code=end
