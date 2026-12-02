#
# @lc app=leetcode.cn id=1 lang=python3
#
# [1] 两数之和
#

# @lc code=start
from collections import defaultdict


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        dd = defaultdict(int)
        for i, x in enumerate(nums):
            if dd[target - x] > 0:
                return [i, dd[target - x] - 1]

            dd[x] = i + 1

        return []


# @lc code=end
