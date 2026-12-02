#
# @lc app=leetcode.cn id=41 lang=python3
#
# [41] 缺失的第一个正数
#

# @lc code=start
class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        n = len(nums)
        i = 0
        while i < n:
            num = nums[i]
            if num == i + 1:
                i += 1
            else:
                if 0 < num < n + 1 and num != nums[num - 1]:
                    nums[i], nums[num - 1] = nums[num - 1], nums[i]
                else:
                    i += 1

        for i, x in enumerate(nums):
            if x != i + 1:
                return i + 1

        return n + 1


# @lc code=end

if __name__ == "__main__":
    nums = [3, 4, -1, 1]
    print(Solution().firstMissingPositive(nums))
