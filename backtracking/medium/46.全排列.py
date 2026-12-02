#
# @lc app=leetcode.cn id=46 lang=python3
#
# [46] 全排列
#

# @lc code=start
class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        ans = []
        path = []
        used = [False] * n

        def backtrack() -> None:
            if len(path) == n:
                ans.append(path.copy())

            for i in range(n):
                if used[i]:
                    continue
                used[i] = not used[i]
                path.append(nums[i])
                backtrack()
                path.pop()
                used[i] = not used[i]

        backtrack()
        return ans


# @lc code=end
