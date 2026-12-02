#
# @lc app=leetcode.cn id=560 lang=python3
#
# [560] 和为 K 的子数组
#

from collections import defaultdict


# @lc code=start
class Solution:
    pre_sum = None

    def preSum(self, nums: list[int]) -> list[int]:
        pre_sum = [0] * (len(nums) + 1)
        for i, x in enumerate(nums):
            pre_sum[i + 1] = pre_sum[i] + x
        return pre_sum

    def subarraySum(self, nums: list[int], k: int) -> int:
        if not self.pre_sum:
            pre_sum = self.preSum(nums)
        cache = defaultdict(int)
        ret = 0
        for x in pre_sum:
            if cache[x - k] > 0:
                ret += cache[x - k]
            cache[x] += 1
        return ret


# @lc code=end
