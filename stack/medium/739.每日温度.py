#
# @lc app=leetcode.cn id=739 lang=python3
#
# [739] 每日温度
#

# @lc code=start
class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        ans = [0] * len(temperatures)
        stack = []
        for i, t in enumerate(temperatures):
            if not stack:
                stack.append(i)
            while stack and t > temperatures[stack[-1]]:
                ti = stack.pop()
                ans[ti] = i - ti
            stack.append(i)
        return ans


# @lc code=end

if __name__ == "__main__":
    t = [73, 74, 75, 71, 69, 72, 76, 73]
    Solution().dailyTemperatures(t)
