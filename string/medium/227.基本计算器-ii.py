#
# @lc app=leetcode.cn id=227 lang=python3
#
# [227] 基本计算器 II
#

# @lc code=start


class Solution:
    def calculate(self, s: str) -> int:
        pre_op = "+"
        num = 0
        stack = []
        for ch in s + "+":
            if ch.isdigit():
                num = num * 10 + int(ch)
            if ch in "+-*/":
                if pre_op == "+":
                    stack.append(num)
                elif pre_op == "-":
                    stack.append(0 - num)
                elif pre_op == "*":
                    stack.append(stack.pop() * num)
                else:
                    stack.append(int(stack.pop() / num))

                num = 0
                pre_op = ch

        return sum(stack)


# @lc code=end


if __name__ == "__main__":
    s = "0-2147483647"
    print(Solution().calculate(s))
