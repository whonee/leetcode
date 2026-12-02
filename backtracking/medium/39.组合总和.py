#
# @lc app=leetcode.cn id=39 lang=python3
#
# [39] 组合总和
#

# @lc code=start
class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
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
            # if sum_ > target:
            #     return
            for i in range(start_idx, n):
                if sum_ + candidates[i] > target:
                    break
                path.append(candidates[i])
                sum_ += candidates[i]
                backtrack(i)
                sum_ -= path.pop()

        backtrack(0)
        return ans


# @lc code=end
