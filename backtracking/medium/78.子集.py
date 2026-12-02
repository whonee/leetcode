#
# @lc app=leetcode.cn id=78 lang=python3
#
# [78] 子集
#

# @lc code=start


class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        ans = []
        path = []

        def backtrack(idx: int):
            if idx == n:
                ans.append(path.copy())
                return

            path.append(nums[idx])
            backtrack(idx + 1)
            path.pop()

            backtrack(idx + 1)

        backtrack(0)
        return ans


# @lc code=end

if __name__ == "__main__":
    Solution().subsets([1, 2, 3])
