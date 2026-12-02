#
# @lc app=leetcode.cn id=40 lang=python3
#
# [40] 组合总和 II
#

# @lc code=start
class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        ans = []
        path = []
        sum_ = 0
        n = len(candidates)

        def backtrack(start_idx: int):
            nonlocal sum_
            if sum_ == target:
                ans.append(path.copy())
                return

            for i in range(start_idx, n):
                if sum_ + candidates[i] > target:
                    break
                if i > start_idx and candidates[i] == candidates[i - 1]:
                    continue
                sum_ += candidates[i]
                path.append(candidates[i])
                backtrack(i + 1)
                sum_ -= path.pop()

        backtrack(0)
        return ans


# @lc code=end
