#
# @lc app=leetcode.cn id=20 lang=python3
#
# [20] 有效的括号
#

# @lc code=start
class Solution:
    def isValid(self, s: str) -> bool:
        mapping = {")": "(", "]": "[", "}": "{"}
        stack = []
        for ch in s:
            if ch in "([{":
                stack.append(ch)
                continue
            if ch in ")]}" and not stack or stack.pop() != mapping[ch]:
                return False

        return not stack


# @lc code=end

if __name__ == "__main__":
    s = "([])"
    res = Solution().isValid(s)
    print(res)
