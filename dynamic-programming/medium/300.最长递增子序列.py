#
# @lc app=leetcode.cn id=300 lang=python3
#
# [300] 最长递增子序列
#

# @lc code=start
class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        dp = [1] * len(nums)  # [0~i]范围内 *以i结尾* 最长严格递增子序列的长度
        for i in range(1, len(dp)):
            for j in range(i - 1, -1, -1):
                if nums[i] > nums[j]:
                    dp[i] = max(dp[j] + 1, dp[i])

        return max(dp)


# @lc code=end

if __name__ == "__main__":
    nums = [10, 9, 2, 5, 3, 7, 101, 18]
    Solution().lengthOfLIS(nums)
