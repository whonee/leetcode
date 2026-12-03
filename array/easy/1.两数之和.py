#
# @lc app=leetcode.cn id=1 lang=python3
#
# [1] 两数之和
#

# @lc code=start
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int] | None:
        dct = {}
        for idx, val in enumerate(nums):
            if dct.get(target - val) is not None:
                return [dct[target - val], idx]
            dct[val] = idx


# @lc code=end


if __name__ == "__main__":
    nums = [2, 7, 11, 15]
    print(Solution().twoSum(nums, 9))
