#
# @lc app=leetcode.cn id=131 lang=python3
#
# [131] 分割回文串
#

# @lc code=start
class Solution:
    def partition(self, s: str) -> list[list[str]]:
        def valid(sub: str):
            l, r = 0, len(sub) - 1
            while l < r:
                if sub[l] != sub[r]:
                    return False
                l += 1
                r -= 1

            return True

        ans = []
        path = []
        n = len(s)

        def backtrack(start_idx: int):
            if start_idx == n:
                ans.append(path.copy())
                return
            for i in range(start_idx, n):
                if valid(s[start_idx : i + 1]):
                    path.append(s[start_idx : i + 1])
                    backtrack(i + 1)
                    path.pop()

        backtrack(0)
        return ans


# @lc code=end


if __name__ == "__main__":
    print(Solution().partition("aaba"))
