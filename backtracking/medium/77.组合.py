#
# @lc app=leetcode.cn id=77 lang=python3
#
# [77] 组合
#

# @lc code=start
class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:

        def backtrack(
            n: int, ans: list[list[int]], path: list[int], start: int
        ) -> None:
            if len(path) == k:
                ans.append(path.copy())
                return

            for i in range(start, n + 1):
                path.append(i)
                backtrack(n, ans, path, i + 1)
                path.pop()

        ans = []
        path = []
        backtrack(n, ans, path, 1)
        return ans


# @lc code=end


if __name__ == "__main__":
    ans = Solution().combine(4, 2)
    print(ans)
