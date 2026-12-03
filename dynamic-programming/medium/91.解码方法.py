#
# @lc app=leetcode.cn id=91 lang=python3
#
# [91] 解码方法
#

# @lc code=start
class Solution:
    def numDecodings(self, s: str) -> int:
        if s[0] == "0":
            return 0

        dp = [0] * (len(s) + 1)
        dp[0] = 1
        dp[-1] = 1
        for i in range(1, len(s)):
            if s[i] == "0":
                if s[i - 1] == "0" or s[i - 1] > "2":
                    return 0
                else:
                    dp[i] = dp[i - 2]
            else:
                if s[i - 1] == "0" or s[i - 1 : i + 1] > "26":
                    dp[i] = dp[i - 1]
                else:
                    dp[i] = dp[i - 2] + dp[i - 1]

        return dp[-2]


# @lc code=end
