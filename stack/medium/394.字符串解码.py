#
# @lc app=leetcode.cn id=394 lang=python3
#
# [394] 字符串解码
#

# @lc code=start


class Solution:
    def decodeString(self, s: str) -> str:
        num = 0
        stack = []
        for ch in s:
            if ch.isdigit():
                num = num * 10 + int(ch)
            if ch == "[":
                stack.extend((num, ch))
                num = 0
            if ch.isalpha():
                stack.append(ch)
            if ch == "]":
                tmp = ""
                while stack[-1] != "[":
                    tmp += stack.pop()
                stack.pop()
                stack.append(tmp * stack.pop())

        return "".join(ss[::-1] for ss in stack)


# @lc code=end
